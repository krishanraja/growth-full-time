"""Offline checks at the Product/Growth boundary. No player, people or network."""
import copy
import datetime as dt
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from engine import actions, activation, attribution, control_center, engine_state, gates, measurements, pack, policy
from engine import reporting, runner
from engine.records import History, instant
from tests.test_pack import DAY, EXPIRES, RUN, ad, allowlist, errors, state, take, week

CASES = json.loads((Path(__file__).parent / 'fixtures' / 'share-readiness.json').read_text(encoding='utf-8'))
CLOCK = CASES['clock']
MONDAY = instant(CLOCK['monday_review'])
STAR = 'attributed_new_completers'
ONE = CASES['synthetic_exports']['one']


def readings(rows, day=MONDAY.date(), moment=MONDAY):
    with patch.object(reporting, 'utc_now', return_value=moment):
        return reporting.objectives(day, rows)[0], attribution.objectives(rows, day)[0]


class ShareTotals(unittest.TestCase):
    def test_product_acceptance_examples_reconcile_to_the_growth_fixture(self):
        # J and R are upstream test vectors. Only their expected totals cross this boundary.
        contract = CASES['journey_contract']
        examples = {code: totals for code, _, *totals in contract['cases']}
        batch = contract['mixed_batch']
        rows = measurements.validate_export(CASES['synthetic_exports'][batch['expect_export']])
        received = {r['metric']: r['value'] for r in rows}
        self.assertEqual(examples['J01'], [1, 0, 0])
        self.assertEqual(examples['J02'], examples['J01'])
        self.assertEqual([sum(examples[k][i] for k in batch['members']) for i in range(3)],
                         [received[k] for k in contract['order'][2:]])
        self.assertEqual(received[STAR], 1)
        self.assertEqual(received['shares_created'], 1)
        self.assertEqual(examples['J18'][0], 2)  # One link may reach two different listeners.
        returns = {code: (new, repeat) for code, _, new, repeat in CASES['return_contract']['cases']}
        self.assertEqual(returns['R02'], (1, 1))
        self.assertEqual(returns['R04'], (0, 1))
        self.assertTrue(set(received).isdisjoint({'returners_7d', 'signed_in_returners'}))

    def test_public_report_and_analyst_agree_on_every_usable_reading(self):
        inputs = CASES['synthetic_exports']
        expected = {key: (status, value) for key, _, status, value in CASES['reading_contract']['cases']}
        first = ONE['observations'][0]
        traffic = dict(first, metric='ga4_landing_sessions', source='GA4', value=97)
        edge = instant(first['observed_at']) + dt.timedelta(hours=48)
        tuesday = instant(CLOCK['tuesday_review'])
        daily = [dict(first, window_start=day, window_end=day) for day in ('2026-12-19', '2026-12-20')]
        for key, rows, moment in [
            ('E01', ONE['observations'], MONDAY), ('E02', inputs['zero']['observations'], MONDAY),
            ('E03', [], MONDAY), ('E04', measurements.validate_export(inputs['no_rows']), MONDAY),
            ('E05', [ONE['observations'][1], traffic], MONDAY),
            ('E06', [dict(first, status='missing', value=None)], MONDAY),
            ('E08', [dict(first, status='stale')], MONDAY),
            ('E09', [first], edge), ('E10', [first], edge + dt.timedelta(seconds=1)),
            ('E11', [first], tuesday), ('E12', daily, MONDAY),
            ('E22', inputs['zero']['observations'] + [traffic], MONDAY),
        ]:
            with self.subTest(case=key):
                day = tuesday.date() if key == 'E11' else MONDAY.date()
                status, value = expected[key]
                for reading in readings(measurements.validate_export(dict(ONE, observations=rows)), day, moment):
                    if status == 'window_mismatch':
                        self.assertIn('window mismatch', reading['reason'].lower())
                    self.assertEqual(reading['availability'], 'missing' if status == 'window_mismatch' else status)
                    self.assertEqual(reading['value'], value)
                self.assertEqual(first['value'], 1)  # No conversion of the source snapshot to null.

    def test_import_fails_closed_before_any_payload_can_reach_history(self):
        first = ONE['observations'][0]
        def changed(**fields):
            return dict(ONE, observations=[dict(first, **fields)])

        for export in [
            dict(ONE, observations=[first, first]), changed(observed_at='2026-12-20T23:59:59Z'),
            changed(source='GA-4'), changed(query_ref='Google Analytics'),
            changed(person_id='fictional'), changed(note={'recipient': 'fictional'}),
            changed(note='https://example.invalid/?s=synthetic'), changed(source='mail@example.invalid'),
            changed(creative_id='YT_CLASH_SHORT_C01_H01_V1_20261019'), changed(metric=[]),
            changed(observed_at='2026-12-21T07:30:00'),
            changed(observed_at=(dt.datetime.now(dt.timezone.utc) + dt.timedelta(hours=1)).isoformat()),
            changed(value=0.5), changed(value=-1), changed(value=True), changed(value=10 ** 400),
            changed(status='missing'), changed(cohort_start={'private': 'fictional'}),
            None, [], dict(ONE, product='other'), dict(ONE, observations=[None]), dict(ONE, schema_version=True)
        ]:
            with self.subTest(export=export), self.assertRaises(ValueError):
                measurements.validate_export(export)

    def test_only_the_fan_total_resolves_the_measurement_constraint(self):
        total = ONE['observations'][0]
        for row, blocked in [(dict(total, metric='unique_completers'), True), (dict(total, status='stale'), True),
                             (dict(total, value=0), False), (total, False)]:
            card = measurements.scorecard([row], CLOCK['week_start'], CLOCK['week_end_inclusive'], MONDAY)
            todo = dict(runner.constraints({'open': True}, card, {}))
            self.assertEqual('measurement' in todo, blocked)
            if blocked:
                proposal = reporting.action_proposal({'platform': 'other', 'why': 'measurement',
                                                      'text': todo['measurement']})
                self.assertEqual(proposal['close_condition']['reference'], STAR)

    def test_priority_distinguishes_a_rolling_reading_from_a_stale_one(self):
        day = instant(CLOCK['tuesday_review']).date()
        def priority(availability, value):
            objective = {'key': STAR, 'availability': availability, 'value': value}
            return engine_state.priorities(day, [objective], [])[0]['line']

        self.assertIn('seven days to 21 December', priority('measured', 0))
        self.assertIn('stale', priority('stale', None))
        self.assertNotIn('last week', priority('measured', 1))

    def test_outage_replay_conflict_recovery_and_second_clean_week(self):
        with tempfile.TemporaryDirectory() as root:
            history = History(Path(root) / 'ledger')
            path = Path(root) / 'aggregate.json'

            def deliver(payload):
                path.write_text(json.dumps(payload), encoding='utf-8')
                runner.import_observations(history, path)

            deliver(ONE)  # C1
            saved = history.path.read_bytes()
            path.unlink()  # C2. One attempt, no fabricated replacement value.
            with self.assertRaises(FileNotFoundError):
                runner.import_observations(history, path)
            path.write_text('{', encoding='utf-8')
            with self.assertRaises(ValueError):
                runner.import_observations(history, path)
            with self.assertRaisesRegex(ValueError, 'no observations'):
                deliver(CASES['synthetic_exports']['no_rows'])
            repeated = json.dumps(ONE).replace('"value": 1', '"value": 0, "value": 1')
            path.write_text(repeated, encoding='utf-8')
            with self.assertRaisesRegex(ValueError, 'duplicate JSON field'):
                runner.import_observations(history, path)
            conflict = copy.deepcopy(ONE)
            conflict['observations'][0].update(value=2, observed_at='2026-12-21T08:30:00+01:00')
            with self.assertRaises(ValueError):
                deliver(conflict)
            self.assertEqual(history.path.read_bytes(), saved)
            refreshed = dict(ONE, observations=[dict(row, observed_at='2026-12-21T07:45:00Z')
                                                 for row in ONE['observations']])
            deliver(refreshed)  # C3
            current = history.path.read_bytes()
            deliver(refreshed)  # C4
            deliver(dict(ONE, observations=[dict(row, observed_at='2026-12-21T08:45:00+01:00')
                                            for row in ONE['observations']]))
            deliver(ONE)        # C5
            self.assertEqual(history.path.read_bytes(), current)
            rows = history.read()['observations']
            self.assertEqual(len(rows), 8)
            self.assertEqual(measurements.scorecard(rows, '2026-12-14', '2026-12-20', MONDAY)[STAR]
                             ['observed_at'], '2026-12-21T07:45:00Z')
            self.assertEqual(readings(rows)[0]['value'], 1)

            class NextMonday(dt.datetime):
                @classmethod
                def now(cls, tz=None):
                    return cls(2026, 12, 28, 8, tzinfo=dt.timezone.utc).astimezone(tz)

            with patch.object(dt, 'datetime', NextMonday):
                moment = NextMonday.now(dt.timezone.utc)
                second = dict(ONE, observations=[dict(row, window_start='2026-12-21', window_end='2026-12-27',
                                                     observed_at='2026-12-28T07:30:00Z')
                                                for row in CASES['synthetic_exports']['zero']['observations']])
                deliver(second)  # C6
                later = history.read()['observations']
                self.assertEqual(later[:len(rows)], rows)
                self.assertEqual(len(later), 12)
                for reading in readings(later, moment.date(), moment):
                    self.assertEqual((reading['availability'], reading['value']), ('measured', 0))


class CurrentShow(unittest.TestCase):
    def setUp(self):
        self.now = MONDAY.isoformat()
        self.show = dict(state()['rail'][0], date='2026-12-20')
        self.product = {
            'synced_at': self.now, 'sha': 'a' * 40, 'rules_ok': True, 'rail': [self.show],
            'push': {'open': True}, 'rulings': {r: {'in_force': True} for r in ('D1', 'D7', 'ORGANIC')},
            'brand_identities': {'brand': {'verified': True, 'verified_at': self.now, 'account_scope': 'brand',
                                           'platform': 'youtube', 'source_url': 'https://www.youtube.com/'}},
        }
        self.post = {'platform': 'youtube', 'whole_match': False, 'pundits': ['zen'], 'drop_id': self.show['drop'],
                     'identity_ref': 'brand', 'account_scope': 'brand', 'text': 'Synthetic take.',
                     'creative_id': 'YT_CLASH_SHORT_C01_H01_V1_20261221'}
        self.email = {'platform': 'email', 'item_id': 'inbox', 'text': 'Synthetic update.',
                      'sender': 'krish@fulltime.fm', 'contact_basis': 'explicit_opt_in', 'consent_ref': 'synthetic'}
        self.objectives = list(readings(ONE['observations'])[:1])

    def build(self, items, **changes):
        report = reporting.build('fulltime:2026-12-21:daily', 'synthetic', self.now, dict(self.product, **changes),
                                 items, {}, self.objectives, ['Positive web traffic.'], identity_known=True)
        self.assertEqual(reporting.schema_errors(report), [])
        return report

    def test_no_stale_or_undated_distribution_even_with_traffic_and_a_measured_count(self):
        for rail in (None, [], [dict(self.show, date=None)], [dict(self.show, date='2026-10-19')],
                     [dict(self.show, date='2026-12-21')], [dict(self.show, pundits=[])]):
            with self.subTest(rail=rail):
                advice = [{'platform': 'other', 'item_id': f'local-{i}', 'text': 'Local diagnosis.'} for i in range(3)]
                report = self.build([self.post, self.email] + advice, rail=rail)
                self.assertEqual([p['wall'] for p in report['proposals'] if p['wall'] != 'strategy'], ['none'] * 3)
                self.assertIn('RAIL', {h['reason'] for h in report['holds']})
                self.assertNotIn('Synthetic take.', json.dumps(report))
        self.assertNotIn('holds', self.post)

    def test_current_show_cannot_validate_a_different_link_or_expired_proof(self):
        stale = dict(self.show, date='2026-10-19')
        for changes in ({'rail': [dict(self.show, drop='new'), stale]}, {'rules_ok': False},
                        {'synced_at': '2026-12-20T05:59:59Z'}, {'synced_at': '2026-12-21T08:05:01Z'},
                        {'rail': [dict(self.show, pundits=['stats'])]}, {'brand_identities': {}},
                        {'rulings': {'ORGANIC': {'in_force': True}}}):
            with self.subTest(changes=changes):
                report = self.build([self.post], **changes)
                self.assertNotIn('post', [p['wall'] for p in report['proposals']])
        self.assertNotIn('send', [p['wall'] for p in self.build([dict(self.email, consent_ref=None)])['proposals']])

    def test_human_skip_and_publication_survive_a_ready_replay(self):
        for status in ('published', 'skipped'):
            entry = {'status': status, 'latest_version_status': 'ready', 'versions': [{'item': self.post}]}
            self.assertEqual(reporting.ready_creatives({self.post['creative_id']: entry}), [])

    def test_current_per_take_whole_match_and_sync_boundary(self):
        thin = [dict(self.show, pundits=['zen'], fill=1)]
        report = self.build([self.post, self.email], rail=thin, synced_at='2026-12-20T06:00:00Z')
        self.assertEqual([p['wall'] for p in report['proposals']][:2], ['post', 'send'])
        report = self.build([dict(self.post, whole_match=True)], rail=thin)
        self.assertNotIn('post', [p['wall'] for p in report['proposals']])
        report = self.build([dict(self.post, whole_match=True)])
        self.assertIn('post', [p['wall'] for p in report['proposals']])

    def test_london_calendar_yesterday_even_when_utc_has_a_different_date(self):
        for moment, date in [('2026-03-29T23:30:00Z', '2026-03-29'), ('2026-10-25T23:30:00Z', '2026-10-24')]:
            day = reporting.london_today(instant(moment))
            rail = [dict(self.show, date=date)]
            self.assertEqual(policy.current_rail(rail, day), rail)

    def test_held_diagnostics_and_kill_switch_keep_every_proposal_out(self):
        table = CASES['suppression_contract']
        product = dict(self.product, rail=[dict(self.show, date='2026-10-19')])
        with tempfile.TemporaryDirectory() as root:
            local = Path(root) / 'activation.json'
            for key, overrides, expected in table['cases']:
                if expected != 'held':
                    continue
                gates = dict(table['defaults'], **overrides)
                local.write_text(json.dumps({'state': gates['repository']}), encoding='utf-8')
                directive = {'directive': {'activation': gates['control_center']}}
                with self.subTest(case=key):
                    self.assertTrue(activation.held(directive, path=local)[0])
                    report = reporting.held_build('fulltime:2026-12-21:daily', 'synthetic', self.now, product,
                                                  self.objectives, ['Positive traffic.'], identity_known=True)
                    self.assertEqual(reporting.schema_errors(report), [])
                    self.assertEqual(report['proposals'], table['held_shape']['proposals'])
                    self.assertEqual([h['reason'] for h in report['holds']], table['held_shape']['hold_reasons'])
                    self.assertIn('2026-12-20', report['holds'][0]['detail'])
                    self.assertIn('2026-10-19', report['holds'][0]['detail'])

    def test_experiment_stop_table_is_conservative_even_with_traffic(self):
        # Paper acceptance only. None of these counterfactuals can queue a live decision.
        table = CASES['suppression_contract']
        outcomes = []
        for key, overrides, expected in table['cases']:
            case = dict(table['defaults'], **overrides)
            directive = {'directive': {'activation': case['control_center']}}
            if case['repository'] != 'released' or not activation.explicitly_active(directive):
                result = 'held'
            elif (case['stop'] or case['show'] != 'current_verified' or case['sync'] != 'fresh'
                  or case['export'] not in ('measured_one', 'measured_zero')
                  or case['approval'] != 'verified' or case['consent'] != 'verified'
                  or case['suppression'] != 'clear' or case['other_gates'] != 'verified'):
                result = 'suppress'
            else:
                result = 'review_only'
            self.assertEqual(result, expected, key)
            outcomes.append(result)
        self.assertCountEqual(outcomes, ['held'] * 6 + ['suppress'] * 16 + ['review_only'] * 2)

    def test_a_live_pack_requires_current_coverage_but_a_proof_can_use_the_archive(self):
        with patch.object(reporting, 'london_today', return_value=dt.date(2026, 11, 1)):
            self.assertEqual(errors(take(), ad(), live=True, campaign=week('live')), [])
            self.assertTrue(errors(take(), live=False, campaign=week('live')))
            mixed = state()
            mixed['rail'][0]['date'] = '2026-10-19'
            self.assertTrue(errors(take(), live=True, st=mixed, campaign=week('live')))
        with patch.object(reporting, 'london_today', return_value=MONDAY.date()):
            self.assertTrue(errors(take(), live=True, campaign=week('live')))
            self.assertTrue(errors(ad(), live=True, campaign=week('live')))
            self.assertEqual(errors(take(), live=False, campaign=week('proof')), [])


class LiveApproval(unittest.TestCase):
    """Only synthetic files, a fixed London day and in-process decision records."""

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.day = dt.date.fromisoformat(DAY)
        self.now = instant('2026-11-01T11:00:00Z')
        self.clock = patch.object(reporting, 'london_today', return_value=self.day)
        self.today = self.clock.start()
        self.addCleanup(self.clock.stop)
        self.current = dict(state(), synced_at=self.now.isoformat(), rules_ok=True,
                            rulings={key: {'in_force': True} for key in ('D1', 'D7', 'ORGANIC')},
                            brand_identities={'brand': {'platform': 'tiktok', 'account_scope': 'brand',
                                                        'verified_at': self.now.isoformat(), 'verified': True,
                                                        'source_url': 'https://www.tiktok.com/'}})
        self.context = {take()['creative_id']: {'checks': {}, 'unit_cost_gbp': 0, 'unit_minutes': 1}}

    def proposal(self, mode):
        built = pack.build([take()], RUN, DAY, self.current, allowlist(), True, campaign=week(mode))
        return pack.proposal(built, EXPIRES, mode)

    def answer(self, proposal, decision='approved'):
        response = {'proposal_id': proposal['proposal_id'], 'decision': decision,
                    'payload_sha256': proposal['payload_sha256']}
        return control_center.classify([response], [proposal])

    def posts(self, local='released', remote='active', now=None, **changes):
        with patch.object(activation, 'local_state', return_value=local):
            result = actions.compute(self.root, self.day, dict(self.current, **changes), {},
                                     {'directive': {'activation': remote}}, now=now or self.now, owner=[])
        return [item for item in result['krish'] if item['kind'] == 'post']

    def test_proof_verdict_never_means_post_or_approves_a_replacement(self):
        proof = self.proposal('proof')
        gates.prepare(self.root, 'g2', proof, self.context, checked=True)
        old = self.answer(proof)
        self.assertEqual(old['instructions'], [])
        live = self.proposal('live')
        self.assertNotEqual(proof['payload_sha256'], live['payload_sha256'])
        gates.prepare(self.root, 'g2', live, self.context, checked=True)
        self.assertEqual(gates.settle(self.root, old), [])
        self.assertEqual(gates.pending(self.root), [live])
        self.assertEqual(self.posts(), [])
        gates.prepare(self.root, 'g2', proof, self.context, checked=True)
        self.assertEqual(gates.settle(self.root, old)[0]['verdict'], 'post_it')
        self.assertEqual(self.posts(), [])

    def test_only_a_current_exact_approved_live_item_can_generate_a_reminder(self):
        live = self.proposal('live')
        gates.prepare(self.root, 'g2', live, self.context, checked=True)
        gates.settle(self.root, self.answer(live))
        self.assertEqual(len(self.posts()), 1)
        for changes in ({'local': 'held'}, {'remote': 'held'}, {'remote': 'unknown'}, {'remote': None},
                        {'remote': 'paused'}, {'remote': 'inactive'}, {'brand_identities': {}},
                        {'now': instant(EXPIRES)}, {'rail': []}, {'rulings': {}},
                        {'rail': [dict(self.current['rail'][0], date='2026-10-19')]},
                        {'rail': [dict(self.current['rail'][0], drop='another-match')]}):
            with self.subTest(changes=changes):
                self.assertEqual(self.posts(**changes), [])
        path, saved = gates._gates(self.root)[0]
        changed = copy.deepcopy(saved)
        changed['proposal']['exact_payload'] = changed['proposal']['exact_payload'].replace('Doomer', 'Gaffer')
        path.write_text(json.dumps(changed), encoding='utf-8')
        self.assertEqual(self.posts(), [])
        path.write_text(json.dumps(saved), encoding='utf-8')
        self.assertEqual(len(self.posts()), 1)
        gates.settle(self.root, self.answer(live, 'declined'))
        self.assertEqual(self.posts(), [])
        self.assertEqual(len(gates.verdicts(self.root)), 1)

    def test_live_check_expires_at_the_next_london_day(self):
        draft = pack.build([take()], RUN, DAY, self.current, allowlist(), True, campaign=week('live'))
        self.today.return_value = self.day + dt.timedelta(days=1)
        with self.assertRaisesRegex(ValueError, 'live ask needs'):
            pack.proposal(draft, EXPIRES, mode='live')
