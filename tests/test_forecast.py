"""The weekly forecast on synthetic counts (engine/forecast.py)."""
import datetime as dt
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

import growth
from engine import control_center as cc, forecast, reporting
from engine.cli import main as cli
from tests import test_control_center as loop

TODAY = dt.date(2026, 12, 21)                       # a Monday: 14 to 20 December has just closed
AS_OF = dt.datetime(2026, 12, 21, 9, tzinfo=dt.timezone.utc)


def row(metric, value, status='measured', start='2026-12-14', end='2026-12-20', source='synthetic'):
    return {'metric': metric, 'value': value, 'source': source, 'query_ref': f'synthetic:{metric}:v1',
            'window_start': start, 'window_end': end, 'observed_at': '2026-12-21T07:30:00+00:00', 'status': status}


def counts(listeners=20, shares=100, sharers=40):
    return [row('attributed_new_completers', listeners), row('shares_created', shares), row('sharing_listeners', sharers)]


def work(rows, today=TODAY, as_of=AS_OF):
    return forecast.forecast(rows, today, as_of)


class ForecastTests(unittest.TestCase):
    def test_each_step_ahead_gets_its_shares_and_sharing_listeners(self):
        result = work(counts())                     # 5 shares a listener, 2.5 shares a sharing listener
        self.assertEqual(result['week'], ['2026-12-14', '2026-12-20'])
        self.assertEqual([s['new_listeners'] for s in result['steps']], [419, 559, 738, 965, 1250])
        first = result['steps'][0]
        self.assertEqual((first['week_start'], first['week_end']), ('2026-12-21', '2026-12-27'))
        self.assertEqual((first['shares_needed'], first['sharing_listeners_needed']), (2095, 838))
        low, high = first['shares_range']
        self.assertTrue(low < 2095 < high)
        self.assertEqual(result['unknown'], {})

    def test_with_nothing_measured_every_answer_is_unknown(self):
        result = work([])
        for step in result['steps']:
            self.assertEqual({step[k] for k in ('shares_needed', 'shares_range', 'sharing_listeners_needed')}, {'unknown'})
        self.assertEqual({i['value'] for i in result['inputs'].values()}, {'unknown'})
        self.assertIn('missing', result['unknown']['shares_needed'])

    def test_each_missing_or_unusable_input_is_unknown_and_named(self):
        whole = counts()
        cases = {'no shares': ([whole[0], whole[2]], 'shares made'),
                 'no listeners': (whole[1:], 'new listeners'),
                 'reported missing': ([row('attributed_new_completers', None, 'missing')] + whole[1:], 'missing'),
                 'another week': ([row('attributed_new_completers', 9, start='2026-12-07', end='2026-12-13')] + whole[1:],
                                  'missing'),
                 'a real zero': (counts(listeners=0), '0 in the week'),
                 'no shares made': (counts(listeners=0, shares=0, sharers=0), '0 in the week'),
                 'two sources': ([row('attributed_new_completers', 20, source='other')] + whole[1:], 'different sources')}
        for name, (rows, why) in cases.items():
            with self.subTest(name):
                result = work(rows)
                self.assertEqual(result['steps'][0]['shares_needed'], 'unknown')
                self.assertEqual(result['steps'][0]['sharing_listeners_needed'], 'unknown')
                self.assertIn(why, result['unknown']['shares_needed'])

    def test_a_stale_count_is_unknown(self):
        result = work(counts(), as_of=AS_OF + dt.timedelta(days=3))
        self.assertEqual(result['steps'][0]['shares_needed'], 'unknown')
        self.assertIn('stale', result['unknown']['shares_needed'])

    def test_shares_are_known_while_the_sharing_listeners_are_not(self):
        result = work(counts()[:2])
        self.assertEqual(result['steps'][0]['shares_needed'], 2095)
        self.assertEqual(result['steps'][0]['sharing_listeners_needed'], 'unknown')
        self.assertEqual(list(result['unknown']), ['sharing_listeners_needed'])

    def test_a_small_count_has_no_upper_end(self):
        self.assertEqual(work(counts(listeners=4))['steps'][0]['shares_range'][1], 'unknown')

    def test_the_line_is_plain_and_the_last_step_ends_it(self):
        self.assertIn('419 new listeners need 2,095 shares from 838 listeners who share', forecast.line(work(counts())))
        self.assertIn('unknown shares', forecast.line(work([])))
        self.assertIn('has passed', forecast.line(work([], today=dt.date(2027, 1, 25))))

    def test_the_command_reads_only_the_journal(self):
        with tempfile.TemporaryDirectory() as root, patch.object(growth, 'LOCAL', root), \
                patch('urllib.request.urlopen', side_effect=AssertionError('no network')), patch('builtins.print') as out:
            cli(['forecast', '--date', '2026-12-26'], growth)
            self.assertEqual(list(Path(root).iterdir()), [])
        self.assertEqual(json.loads(out.call_args[0][0])['steps'][0]['shares_needed'], 'unknown')


class ProtocolForecastTests(unittest.TestCase):
    """The 1.62.0 fields, as Control Center's protocol defines them."""

    def test_on_a_monday_the_closed_week_is_judged(self):
        for listeners, reaches in ((310, 'yes'), (309, 'no'), (0, 'no')):
            out = forecast.for_report(counts(listeners=listeners), TODAY, AS_OF)
            self.assertEqual((out['from'], out['to'], out['needed'], out['happened'], out['reaches']),
                             ('2026-12-14', '2026-12-20', 310, listeners, reaches))
            self.assertNotIn('inputs', out)

    def test_nothing_measured_is_null_and_unknown(self):
        out = forecast.for_report([], dt.date(2026, 12, 26), AS_OF)
        self.assertEqual((out['from'], out['to'], out['needed']), ('2026-12-21', '2026-12-27', 419))
        self.assertEqual((out['happened'], out['reaches']), (None, 'unknown'))
        self.assertEqual({v for i in out['inputs'] for v in (i['needed'], i['happened'])}, {None})

    def test_a_week_under_way_is_carried_on_at_its_pace(self):
        wednesday, at = dt.date(2026, 12, 23), AS_OF + dt.timedelta(days=1)
        days = {'start': '2026-12-21', 'end': '2026-12-22'}
        # Capture of two whole days (Monday and Tuesday); the needs come from the week before.
        rows = counts() + [dict(row(m, v, **days), observed_at='2026-12-23T07:00:00+00:00') for m, v in
                           (('attributed_new_completers', 120), ('shares_created', 500), ('sharing_listeners', 200))]
        out = forecast.for_report(rows, wednesday, dt.datetime(2026, 12, 23, 7, 20, tzinfo=dt.timezone.utc))
        self.assertEqual((out['happened'], out['reaches']), (120, 'yes'))
        self.assertIn('about 420', out['basis'])
        self.assertEqual([(i['needed'], i['happened']) for i in out['inputs']], [(2095, 500), (838, 200)])

    def test_a_week_off_the_ladder_has_no_forecast(self):
        self.assertIsNone(forecast.for_report([], dt.date(2027, 1, 26), AS_OF))
        self.assertEqual(forecast.for_report([], dt.date(2027, 1, 25), AS_OF)['needed'], 1250)

    def test_an_old_or_absent_reading_is_a_hold_with_its_age(self):
        self.assertIsNone(forecast.stale_hold(counts(), AS_OF))
        self.assertIsNone(forecast.stale_hold([], AS_OF)['age_days'])
        self.assertEqual(forecast.stale_hold(counts(), AS_OF + dt.timedelta(days=16))['age_days'], 16.1)


class WeeklyReportTests(unittest.TestCase):
    setUp, tearDown, run_cli = (loop.EntryPointTests.setUp, loop.EntryPointTests.tearDown,
                                loop.EntryPointTests.run_cli)

    def lines(self, job):
        with tempfile.TemporaryDirectory() as root, patch.object(growth, 'LOCAL', root), \
                patch.object(growth, 'load_state', return_value=loop.sample_state()):
            code, text = self.run_cli(['cc', job, '--offline'], {cc.TOKEN_ENV: loop.TOKEN})
        self.assertEqual(code, 0, text)
        self.report = list(self.server.reports.values())[-1]
        self.assertEqual(reporting.schema_errors(self.report), [])
        return [a['line'] for a in self.report['activity']]

    def sent(self):
        return ([o['key'] for o in self.report['objectives'] if 'forecast' in o],
                [h for h in self.report['holds'] if h['reason'] == 'reading_stale'])

    def test_the_fields_go_only_where_control_center_serves_them(self):
        self.lines('morning')
        self.assertEqual((self.sent(), self.report['schema_version']), (([], []), '1.0.0'))
        self.server.served = {'forecast': True, 'reading_stale': True}
        self.server.features = True                  # the engine state asks for 1.20.0 and never lowers it
        self.lines('morning')
        keys, holds = self.sent()
        self.assertEqual((keys, self.report['schema_version']), (['attributed_new_completers'], '1.62.0'))
        self.assertEqual([(h['objective_key'], h['age_days']) for h in holds], [('attributed_new_completers', None)])
        self.assertIn('priorities', self.report)

    def test_a_held_report_carries_neither(self):
        self.server.served = {'forecast': True, 'reading_stale': True}
        self.server.held = True
        for job in ('morning', 'weekly'):
            self.lines(job)
            self.assertEqual(self.sent(), ([], []))
            self.assertEqual([h['reason'] for h in self.report['holds']], ['NOT_READY'])

    def test_only_a_released_weekly_report_carries_it(self):
        self.assertTrue(any(x.startswith('Forecast') for x in self.lines('weekly')))
        self.assertFalse(any(x.startswith('Forecast') for x in self.lines('morning')))
        self.server.held = True
        self.assertFalse(any(x.startswith('Forecast') for x in self.lines('weekly')))


if __name__ == '__main__':
    unittest.main()
