"""The two watches: what fans argue about, and rival posts that travelled. All synthetic."""
import datetime as dt
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

import growth
from engine import audience, fixtures, rivals
from engine.cli import main as cli

NOW = dt.datetime(2026, 12, 26, 9, tzinfo=dt.timezone.utc)


def argument(name='Was the penalty soft?', **change):
    return {'platform': 'x', 'kind': 'argument', 'name': name, 'observed_at': '2026-12-25T09:00:00+00:00',
            'source': 'manual', 'clubs': ['Rovers FC', 'United'], **change}


def post(n, show='Synthetic Show', **change):
    return {'show': show, 'platform': 'youtube', 'post_ref': f'post-{n}', 'subject': f'Subject {n}',
            'published_at': '2026-12-20T09:00:00+00:00', 'observed_at': '2026-12-25T09:00:00+00:00',
            'source': 'manual', **change}


def match(ref, home, away, hour, rivalry=False):
    return {'fixture_ref': ref, 'kickoff': f'2026-12-26T{hour}:00:00Z', 'home': home, 'away': away, 'rivalry': rivalry}


class ArgumentTests(unittest.TestCase):
    def test_a_live_argument_is_listed_once(self):
        found = audience.arguments([argument(), argument('was the  penalty soft?', platform='tiktok')], NOW)
        self.assertEqual([a['name'].lower() for a in found], ['was the penalty soft?'])
        self.assertEqual(found[0]['clubs'], ['Rovers FC', 'United'])

    def test_old_ones_real_pundits_broadcasters_and_betting_are_left_out(self):
        self.assertEqual(audience.arguments([
            argument(observed_at='2026-12-22T09:00:00+00:00'), argument('Is Roy Keane right?'),
            argument('Sky Sports picked the wrong team'), argument('Best odds for the derby')], NOW), [])

    def test_a_bad_argument_is_refused(self):
        for bad in ({'clubs': []}, {'clubs': 'United'}, {'name': 'x' * 201}, {'author': 'a fan'}, {'source': ''},
                    {'name': 'Ask fan@example.com'}, {'kind': 'hashtag', 'name': '#derby'}, {'kind': 'rumour'}):
            with self.subTest(bad), self.assertRaises(ValueError):
                audience.arguments([argument(**bad)], NOW)

    def test_an_argument_changes_nothing_in_the_daily_plan(self):
        actions = json.loads(json.dumps(audience.load_actions()))
        self.assertEqual(audience.daily_plan({}, [], [argument()], 100, actions=actions, now=NOW),
                         audience.daily_plan({}, [], [], 100, actions=actions, now=NOW))

    def test_the_fixtures_people_argue_about_come_after_the_derbies(self):
        rows = [match('a', 'Town', 'City', 12), match('b', 'Rovers', 'Wanderers', 15), match('c', 'Albion', 'County', 17, True)]
        day = dt.date(2026, 12, 26)
        self.assertEqual([r['fixture_ref'] for r in fixtures.rank(rows, day, day)], ['c', 'a', 'b'])
        ranked = fixtures.rank(rows, day, day, audience.arguments([argument()], NOW))
        self.assertEqual([(r['fixture_ref'], r['rank']) for r in ranked], [('c', 1), ('b', 2), ('a', 3)])
        self.assertEqual(ranked[1]['arguments'], ['Was the penalty soft?'])
        self.assertNotIn('arguments', ranked[2])


class RivalTests(unittest.TestCase):
    def test_a_post_is_compared_with_its_own_shows_usual(self):
        result = rivals.watch([post(1, shares=10), post(2, shares=10), post(3, shares=40),
                               post(4, show='Bigger Show', shares=900), post(5, show='Bigger Show', shares=1000),
                               post(6, show='Bigger Show', shares=1100)], NOW)
        self.assertEqual([(p['post_ref'], p['times_usual']) for p in result['travelled']], [('post-3', 4.0)])
        self.assertEqual(result['unknown'], [])

    def test_views_stand_in_only_when_shares_are_not_shown(self):
        result = rivals.watch([post(n, views=100 * n, shares=5 if n == 1 else None) for n in (1, 2, 3)], NOW)
        self.assertEqual({p['basis'] for p in result['posts']}, {'views'})

    def test_too_little_to_compare_is_unknown_never_zero(self):
        for rows in ([post(1, shares=9), post(2, shares=1)], [post(n) for n in range(4)],
                     [post(n, shares=0) for n in range(4)]):
            result = rivals.watch(rows, NOW)
            self.assertEqual({p['times_usual'] for p in result['posts']}, {'unknown'})
            self.assertEqual((len(result['unknown']), result['travelled']), (1, []))
        self.assertEqual(rivals.watch([], NOW), {'posts': [], 'unknown': [], 'travelled': []})

    def test_the_newest_reading_counts_and_old_posts_drop_out(self):
        rows = [post(1, shares=1, observed_at='2026-12-21T09:00:00+00:00'), post(1, shares=8), post(2, shares=8),
                post(3, shares=8), post(4, shares=99, published_at='2026-12-01T09:00:00+00:00')]
        self.assertEqual([p['count'] for p in rivals.watch(rows, NOW)['posts']], [8, 8, 8])

    def test_people_and_bad_counts_are_refused(self):
        for bad in ({'author': 'someone'}, {'comment_text': 'x'}, {'shares': -1}, {'views': 1.5}, {'show': 'Full Time'},
                    {'subject': 'mail fan@example.com'}, {'platform': 'fax'}, {'observed_at': '2026-12-19T09:00:00+00:00'}):
            with self.subTest(bad), self.assertRaises(ValueError):
                rivals.watch([post(1, **bad)], NOW)

    def test_the_commands_read_only_saved_files(self):
        with tempfile.TemporaryDirectory() as root, patch.object(growth, 'LOCAL', root), \
                patch('urllib.request.urlopen', side_effect=AssertionError('no network')), patch('builtins.print') as out:
            cli(['audience', 'rivals'], growth)
            self.assertEqual(json.loads(out.call_args[0][0])['posts'], [])
            cli(['audience', 'arguments'], growth)
            self.assertEqual(json.loads(out.call_args[0][0]), [])
            self.assertEqual(list(Path(root).iterdir()), [])


if __name__ == '__main__':
    unittest.main()
