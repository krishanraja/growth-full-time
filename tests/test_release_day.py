"""The first report after Krish releases the engine: his weekly plan, then the matchday pack
(docs/GET-GOING.md, F4). Everything here is synthetic and talks only to the local stand-in."""
import datetime as dt
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

import growth
from engine import control_center as cc, gates, pack, reporting, spec
from engine.records import History
from tests import test_control_center as loop
from tests.test_integration_v2 import all_checks, heard, rail, take_on
from tests.test_pack import allowlist
from tests.test_share_readiness import LiveApproval

ROOT = Path(__file__).resolve().parents[1]
UTC = dt.timezone.utc


def soon(hours=48):
    return (dt.datetime.now(UTC) + dt.timedelta(hours=hours)).replace(microsecond=0).isoformat()


def queue_plan(local, expires=None):
    example = spec.load(ROOT / 'specs' / 'examples' / 'synthetic-week.json')
    proposal = spec.proposal(example, expires or soon())
    gates.prepare(local, 'g1', proposal)
    return proposal


def queue_pack(local, expires=None):
    item = take_on('drop-a', 1)
    heard(local, item)
    built = pack.build([item], 'fulltime:2026-11-01:g2', '2026-11-01', rail('drop-a'), allowlist(), False)
    proposal = pack.proposal(built, expires or soon())
    gates.prepare(local, 'g2', proposal, {i['creative_id']: {'unit_cost_gbp': 0.0, 'unit_minutes': 4,
                                                             'checks': all_checks()} for i in built['items']}, checked=True)
    return proposal


class ReleaseDayTests(unittest.TestCase):
    setUp, tearDown, run_cli = (loop.EntryPointTests.setUp, loop.EntryPointTests.tearDown,
                                loop.EntryPointTests.run_cli)

    def morning(self, root, state=None):
        with patch.object(growth, 'LOCAL', str(root)), \
                patch.object(growth, 'load_state', return_value=state or loop.sample_state()):
            code, text = self.run_cli(['cc', 'morning', '--offline'], {cc.TOKEN_ENV: loop.TOKEN})
        self.assertEqual(code, 0, text)
        report = list(self.server.reports.values())[-1]
        self.assertEqual(reporting.schema_errors(report), [])
        return report

    def test_the_first_released_report_asks_the_plan_and_then_the_pack(self):
        with tempfile.TemporaryDirectory() as root:
            packed, plan = queue_pack(root), queue_plan(root)
            report = self.morning(root)
        self.assertEqual([p['proposal_id'] for p in report['proposals'][:2]], [plan['proposal_id'], packed['proposal_id']])
        self.assertEqual((report['proposals'][0]['stage'], report['proposals'][0]['wall']), ('plan', 'strategy'))
        self.assertEqual(report['proposals'][0]['exact_payload'], plan['exact_payload'])
        self.assertEqual(report['schema_version'], '1.1.0')
        lines = [a['line'] for a in report['activity']]
        self.assertTrue(any(x.startswith('Asked from the queue, the plan first: ' + plan['proposal_id']) for x in lines))
        self.assertTrue(any("Sign this week's plan" in x for x in lines))

    def test_his_yes_signs_the_plan_and_it_is_not_asked_again(self):
        with tempfile.TemporaryDirectory() as root:
            plan = queue_plan(root)
            self.server.decisions = [{'proposal_id': plan['proposal_id'], 'decision': 'approved', 'stage': 'plan',
                                      'decided_at': soon(0), 'payload_sha256': plan['payload_sha256']}]
            self.morning(root)
            self.assertTrue((Path(root) / 'specs' / '2026-W45.signed.json').is_file())
            again = self.morning(root)
        self.assertNotIn(plan['proposal_id'], [p['proposal_id'] for p in again['proposals']])
        self.assertEqual(again['schema_version'], '1.0.0')

    def test_an_ask_that_ran_out_is_not_repeated_but_his_answer_still_counts(self):
        past = soon(-2)
        with tempfile.TemporaryDirectory() as root:
            plan = queue_plan(root, past)
            self.server.decisions = [{'proposal_id': plan['proposal_id'], 'decision': 'approved', 'stage': 'plan',
                                      'decided_at': soon(-3), 'payload_sha256': plan['payload_sha256']}]
            report = self.morning(root)
            self.assertTrue((Path(root) / 'specs' / '2026-W45.signed.json').is_file())
        self.assertNotIn(plan['proposal_id'], [p['proposal_id'] for p in report['proposals']])
        self.assertFalse(any("Sign this week's plan" in a['line'] for a in report['activity']))

    def test_with_nothing_queued_the_report_says_so(self):
        with tempfile.TemporaryDirectory() as root:
            report = self.morning(root)
        self.assertEqual(report['schema_version'], '1.0.0')
        self.assertTrue(any(a['line'].startswith('No weekly plan or matchday pack is queued') for a in report['activity']))

    def test_changed_rules_hold_the_pack_and_never_the_plan(self):
        with tempfile.TemporaryDirectory() as root:
            packed, plan = queue_pack(root), queue_plan(root)
            asked = gates.askable(root, loop.sample_state(rules_ok=False), dt.datetime.now(UTC))
        self.assertEqual(asked['proposals'], [plan])
        self.assertEqual(asked['holds'], [('APPROVAL', packed['proposal_id'] + " was not asked: Full Time's rules "
                                           'changed and nobody has read them.')])

    def test_a_held_report_stays_empty_whatever_is_queued(self):
        self.server.held = True
        with tempfile.TemporaryDirectory() as root:
            packed, plan = queue_pack(root), queue_plan(root)
            self.server.decisions = [{'proposal_id': plan['proposal_id'], 'decision': 'approved', 'stage': 'plan',
                                      'decided_at': soon(0), 'payload_sha256': plan['payload_sha256']}]
            report = self.morning(root)
            self.assertFalse((Path(root) / 'specs' / '2026-W45.signed.json').exists())
            self.assertEqual(len(gates.pending(root)), 2)
        self.assertEqual(report['proposals'], [])
        self.assertEqual([h['reason'] for h in report['holds']], ['NOT_READY'])
        for proposal in (packed, plan):
            self.assertNotIn(proposal['proposal_id'], json.dumps(report))
        self.assertEqual({route.split('/')[0] for method, route, _, _ in self.server.calls},
                         {'attempts', 'directive', 'capabilities', 'reports', 'decisions'})

    def test_a_creative_in_a_pack_is_not_asked_again_alone(self):
        with tempfile.TemporaryDirectory() as root:
            packed = queue_pack(root)
            cid = json.loads(packed['exact_payload'])['items'][0]['creative_id']
            alone = [{'platform': 'tiktok', 'creative_id': c, 'text': 'x', 'holds': ['RAIL'], 'drop_id': 'drop-a'}
                     for c in (cid, 'TT_CLASH_CLIP_C08_H01_V1_20261101')]
            with patch.object(reporting, 'ready_creatives', return_value=alone):
                report = self.morning(root)
        rail_hold = next(h['detail'] for h in report['holds'] if h['reason'] == 'RAIL')
        self.assertIn('TT_CLASH_CLIP_C08_H01_V1_20261101', rail_hold)
        self.assertNotIn(cid, rail_hold)


class VersionTests(unittest.TestCase):
    def build(self, **extra):
        plan = spec.proposal(spec.load(ROOT / 'specs' / 'examples' / 'synthetic-week.json'), soon())
        return reporting.build('fulltime:2026-11-02:daily', 'synthetic', '2026-11-02T06:00:00Z', loop.sample_state(), [],
                               growth.load_rulings(), [], ['test'], gate_proposals=[plan], **extra)

    def test_a_stage_raises_the_version_inside_the_one_choice(self):
        spent = [{'pool': 'higgsfield', 'amount': 1, 'unit': 'credits', 'what': 'fixture', 'evidence_url': None,
                  'reserve_id': None}]
        self.assertEqual(self.build()['schema_version'], '1.1.0')
        self.assertEqual(self.build(credits_spent=spent)['schema_version'], '1.16.0')
        self.assertEqual(self.build(engine_state={'priorities': [{'rank': 1, 'line': 'A line.', 'objective_key': None}]})
                         ['schema_version'], '1.20.0')

    def test_the_plan_is_never_the_proposal_that_is_cut(self):
        report = self.build(kill_list=[f'Line {n}' for n in range(12)])
        self.assertEqual(len(report['proposals']), 10)
        self.assertEqual(report['proposals'][0]['stage'], 'plan')

    def test_the_stand_in_refuses_a_stage_below_its_version(self):
        server = loop.StandIn()
        self.addCleanup(server.close)
        body = reporting.seal({**self.build(), 'schema_version': '1.0.0'})
        client = cc.Client(server.url, loop.TOKEN, loopback_for_tests=True)
        with self.assertRaises(cc.ControlCenterError):
            client.deliver(body)
        self.assertEqual(server.reports, {})


class LivePackTests(unittest.TestCase):
    """A live pack is read again when it is asked: what was true when it was queued may not be now."""
    setUp, proposal = LiveApproval.setUp, LiveApproval.proposal

    def ask(self, **changes):
        return gates.askable(self.root, dict(self.current, **changes), self.now)

    def test_a_live_pack_is_asked_only_while_it_still_stands(self):
        live = self.proposal('live')
        gates.prepare(self.root, 'g2', live, self.context, checked=True)
        self.assertEqual(self.ask(), {'proposals': [live], 'holds': []})
        for name, changes in (('stale sync', {'synced_at': '2026-10-30T00:00:00Z'}), ('no show', {'rail': []}),
                              ('rail unread', {'rail': None}), ('rules', {'rules_ok': False}),
                              ('consent', {'rulings': {k: {'in_force': True} for k in ('D1', 'ORGANIC')}}),
                              ('identity', {'brand_identities': {}})):
            with self.subTest(name):
                asked = self.ask(**changes)
                self.assertEqual(asked['proposals'], [])
                self.assertEqual([code for code, _ in asked['holds']], ['APPROVAL'])


del LiveApproval     # imported for its fixtures; its own tests run in tests/test_share_readiness.py

if __name__ == '__main__':
    unittest.main()
