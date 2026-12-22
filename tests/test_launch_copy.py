"""The launch-date rule: Full Time's launch may carry no month, season or year; football may."""
import unittest
from itertools import product

import growth
from engine import launch_copy

# Each of these promises when Full Time launches.
PROMISES = (
    'The AI Pundits launch on 3 February',
    'Full Time launches January 2027',
    'Full Time is out for everyone in January',
    'The AI Pundits arrive in January',
    'Full Time opens to all fans in spring',
    'The AI Pundits launch in January',
    'The full release of the AI Pundits is planned for spring',
    'The AI Pundits go live to all fans in 2027',
    'The AI Pundits launch early next year',
    'Launching January 2027. Meet the AI Pundits',
    'Six AI Pundits. Launching this spring.',
    'Meet the AI Pundits: we launch in March',
    'The AI Pundits are ready. They go live in February.',
    'In January, the AI Pundits launch',
    'From spring the AI Pundits are open to everyone',
    'Public release in March, says every AI Pundit',
    'Our launch is set for the new year. AI Pundits at the ready',
    'We release the AI Pundits next season',
    "The AI Pundits' launch is pencilled in for April",
    'fulltime.fm launches in the new year with six AI Pundits',
    'Full Time goes live 1 May',
    'Full Time goes live May 1st',
    'FULL TIME LAUNCHES FEBRUARY',
    'The AI Pundits launch next season',
    'AI Pundits: out January 2027',
    'Full Time will be available on iPhone in March',
    'The AI Pundits come to your phone this summer',
    'The AI Pundits launch in late January',
    'Full Time is coming in February',
    'the AI Pundits launch in february',
    'The AI Pundits will be released in 2027',
    'Full Time launches its app this spring',
    'AI Pundits, live from February',
    'Full Time is live from February',
    'The AI Pundits land in the App Store in March',
    'Full Time lands in March',
    'Full Time debuts this autumn',
    '2027 is when Full Time launches',
    'Full launch in January for the AI Pundits',
    'Full Time launches Jan 2027',
    'The AI Pundits launch by the end of the season',
    'AI Pundits launch at the start of 2027',
    'Spring launch for Full Time',
    'Full Time: launch, February 2027',
    'The AI Pundits are launching on 3rd of February',
    'Full Time starts in January',
    'January sees the AI Pundits go live',
    'Get Full Time in January',
    'Full Time hits your phone in January',
    'The AI Pundits will be with you in January',
    'You can hear the AI Pundits from January',
    'Full Time launches next year',
    'Full Time opens next year',
    'Full Time opens in spring with six AI Pundits',
    'Full Time launches in Q1 2027',
    'Full Time launches some time in 2027',
    'The AI Pundits launch, in January',
    'The AI Pundits (launching January) are ready',
    "Full Time's public release comes in January",
    'Our AI Pundits go public in February',
    'The AI Pundits launch to the public on the 3rd of February 2027',
    'The AI Pundits open their doors in March',
)
# Each of these is ordinary football copy that uses the same words.
FOOTBALL = (
    'City launch a title charge this season, says an AI Pundit',
    'Salah launches another run this season, says an AI Pundit',
    'An AI Pundit on the launch of the new kit this season',
    'Arsenal lost in January, says an AI Pundit',
    'He may launch it long again, says an AI Pundit',
    'An AI Pundit on the winger they released in January',
    'The AI Pundits say City launch a title charge this season',
    'AI Pundits argue: can Arsenal launch a comeback in January?',
    'The new kit launches in July, says an AI Pundit',
    'An AI Pundit on the new signings who arrive in January',
    'Two signings arrive in January. An AI Pundit is not happy',
    'The AI Pundits launch into a row about City this season',
    'The AI Pundit asks who goes live to the final day this season',
    'Full Time: Salah launches another run this season',
    'At Full Time, Spurs had launched one attack all season',
    'The official release of the fixtures in June has an AI Pundit worried',
    'Released in January, back in May: an AI Pundit on the free transfer',
    'United launch their bid for the title this season, says an AI Pundit',
    'City go live on TV more than anyone this season, says an AI Pundit',
    'An AI Pundit: they launch long balls all season',
    'Newcastle open the season in August, says an AI Pundit',
    'Spurs come into January in form, says an AI Pundit',
    'The AI Pundits on who lands in January',
    'The AI Pundits start on the January window',
    'The AI Pundits on the best goal of 2026',
    'An AI Pundit is out of patience with United this season',
    'The AI Pundits come down hard on City this season',
    'An AI Pundit on Chelsea launching a new era this season',
    'Liverpool launched their 2026 season with a win, says an AI Pundit',
    'We launch attack after attack this season, says an AI Pundit',
    'Launching attacks from deep this season: an AI Pundit on Rice',
    'The club launch a new stand in 2027, says an AI Pundit',
    'Villa open the new year with a derby, says an AI Pundit',
    'An AI Pundit may march out in protest',
    'The AI Pundit opens with City, who won in January',
    'The AI Pundits are out in force after the January window',
    'Out until March: an AI Pundit on the injury',
    'Out for the season. An AI Pundit on the injury',
    'Live for the first time this season, an AI Pundit on Spurs',
    'The AI Pundits come back to that January defeat',
    'He is out for the season, says an AI Pundit',
    'It opens in January. An AI Pundit on the transfer window',
    'The window opens in January, says an AI Pundit',
    'The launch of his career came in 2019, says an AI Pundit',
    'Available in January: an AI Pundit on three strikers',
    'The AI Pundits open the new season with a row',
    'The AI Pundits start the season in a mood',
    'The AI Pundits start this season with a row',
    'The AI Pundits open up about 2026',
    'AI Pundits argue over the launch of the 2026/27 season',
    'Six AI Pundits on one January signing',
    'The AI Pundits on a season to forget',
    'Full Time: the match that opened the season',
    'Meet the AI Pundits this season',
    'Hear the AI Pundits on the January window',
    'New season, new row. The AI Pundits are live',
    'Arsenal launch an appeal in January, says an AI Pundit',
    "The AI Pundits come for City in January's biggest row",
    'Hear every AI Pundit on the goal of the season',
    'Our AI Pundit on the first game in January',
    'Chelsea release three players in June, says an AI Pundit',
    'United go live on Sky in January, says an AI Pundit',
    'Coming off the bench in January, he scored. An AI Pundit approves',
    'Football is back in August. So is the AI Pundit',
)
REFUSED = 'names a launch or release time (22 release bar: no new date is set)'


class LaunchCopyTest(unittest.TestCase):
    def test_a_launch_with_a_month_season_or_year_is_refused(self):
        for line in PROMISES:
            with self.subTest(line=line):
                self.assertTrue(launch_copy.names_a_date(line))

    def test_football_copy_passes(self):
        for line in FOOTBALL:
            with self.subTest(line=line):
                self.assertFalse(launch_copy.names_a_date(line))

    def test_every_product_subject_verb_and_date_is_refused(self):
        subjects = ('Full Time', 'The AI Pundits', 'All six AI Pundits', 'fulltime.fm', 'We', 'It', 'They')
        verbs = ('launch', 'will launch', 'is launching', 'goes live', 'opens to everyone')
        middles = ('', 'to all fans', 'publicly', 'on iPhone')
        dates = ('in January', 'by March', 'from May', 'this spring', 'next season', 'early in 2027',
                 'on 3 February', 'in the new year', 'January 2027')
        for parts in product(subjects, verbs, middles, dates):
            line = ' '.join(filter(None, parts)) + '. Meet an AI Pundit'
            with self.subTest(line=line):
                self.assertTrue(launch_copy.names_a_date(line))

    def test_the_pack_check_uses_the_rule(self):
        def errors(text):
            return growth.check_pack({'kind': 'daily', 'items': [{'platform': 'tiktok', 'text': text}]}, {})
        self.assertTrue(any(REFUSED in e for e in errors('The AI Pundits launch on 3 February')))
        self.assertFalse(any('launch' in e for e in errors(
            'City launch a title charge this season, says an AI Pundit')))


if __name__ == '__main__':
    unittest.main()
