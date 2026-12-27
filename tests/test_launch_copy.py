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
# The first eight passed after #62 although the rule before it refused them. The ninth passed both.
ORDINARY = (
    'The podcast launches in January, with six AI Pundits',
    'The new app launches in January. Six AI Pundits',
    'The AI Pundits podcast network launches in January',
    'Full Time by Mindmaker launches in January with six AI Pundits',
    'The AI Pundits are here to stay and launch in January',
    'AI Pundits. The full launch comes early next year',
    'Beta opens to everyone in January. AI Pundits',
    'AI Pundit shows for every club launch in January',
    'The wait for the AI Pundits ends in January',
)
# A launch of ours that borrows football's words, or hides who is launching.
DECOYS = (
    'The new season goes live in January. AI Pundits',
    'The new season launches in January. AI Pundits',
    'Our new kit of voices launches in January. AI Pundits',
    'The home of football launches in January. AI Pundits',
    'A new home for every kit launches in January. AI Pundits',
    'Coverage for every fixture goes live in January. AI Pundits',
    'Early access tickets go live in January. AI Pundits',
    'Tickets go live in January. AI Pundits',
    'The sign-up window opens to everyone in January. AI Pundits',
    'Our podcast: the kit launches in January. AI Pundits',
    'The AI Pundits launch a challenge in January',
    'The AI Pundits launch a campaign in January',
    'Full Time launches a new era this season',
    'Full Time launches another run in January',
    'The AI Pundits launch into a new season in January',
    'The podcast launches into the debate in January, with six AI Pundits',
    'Arsenal launch in January. AI Pundits',
    'Arsenal launches in January, City in February. AI Pundits',
    'Arsenal and City go live in January. AI Pundits',
    'Every match goes live in January. AI Pundits',
    'The launch of a new home for fixtures in January. AI Pundits',
    'The launch of the new season in January. AI Pundits',
    'We launch a row in January. AI Pundits',
    'We launch a new era in January. AI Pundits',
    'Something new launches a run of takes in January. AI Pundits',
    'City launch the AI Pundits in January',
    'City launch a title charge and we go live in January. AI Pundits',
    'City launch a title charge. We launch in January. AI Pundits',
    'City launch a title charge this season, and our app is live in January. AI Pundits',
    'An attack map launches in January. AI Pundits',
    'Launching an attack map in January. AI Pundits',
    'We go live on TV in January. AI Pundits',
    'The full thing goes live on TV in January. AI Pundits',
    'The AI Pundits say they launch in January',
    'The AI Pundits say they go live in January',
    'The AI Pundits on your phone launch in January',
    'The AI Pundits, who love City, launch in January',
    'The AI Pundits and every club launch in January',
    'Your club launches a new era in January. AI Pundits',
    'Every club launches its AI Pundit in January',
    'The match centre launches in January. AI Pundits',
    'The kit room podcast launches in January. AI Pundits',
    'The podcast for City fans launches in January. AI Pundits',
    'Six fans, six clubs, one launch in January. AI Pundits',
    'Fans of City: we go live in January. AI Pundits',
    'LAUNCHING IN JANUARY. AI Pundits',
    'The app that knows the kit launches in January. AI Pundits',
    'The podcast\u2019s launch is in January. AI Pundits',
    'The big match launches in January. AI Pundits',
    'The tournament goes live in January. AI Pundits',
    'The league launches in January. AI Pundits',
    'The league launch is in January. AI Pundits',
    'The club launches in January. AI Pundits',
    'Mindmaker launches a new era in January. AI Pundits',
    'Football chat, but better, launches in January. AI Pundits',
    'At full time we launch in January. AI Pundits',
    'The podcast arrives in January. AI Pundits',
    'Our app lands in March. AI Pundits',
    'The show starts in January. AI Pundits',
    'The podcast is out in January. AI Pundits',
    'The podcast launches on 3 February. AI Pundits',
    'The podcast launches January 2027. AI Pundits',
    'The new app: launch, February 2027. AI Pundits',
    'Countdown to Full Time ends in January',
    'The wait for our podcast is over in January. AI Pundits',
    'Full Time by Mindmaker lands in January',
    'We can launch a run in January. AI Pundits',
    'We finally launch a bid in January. AI Pundits',
    'The AI Pundits want to launch a run in January',
    'The AI Pundits - City fans, all of them - launch a row in January',
    'The podcast is nearly here, says an AI Pundit: launching in January',
    'Launch, says an AI Pundit, in January',
    'Launching in January, says an AI Pundit',
    'Will launch a run in January. AI Pundits',
    'The Premier League launches in January on Full Time',
    'The fixtures go live in January with the AI Pundits',
    'Arsenal launch a new era in January with Full Time',
    'In January, something new launches. AI Pundits',
)
# Football copy the first rule mostly refused.
MORE_FOOTBALL = (
    'Arsenal launch a title charge in January',
    'Liverpool launched a comeback in April',
    'Everton open the new stadium in August',
    'The new stadium opens to everyone in August',
    'United launch their new away kit in July',
    'The third kit launches in September',
    "City's new shirt launches in July",
    'The kit launch is in June',
    'Spurs launch the new home shirt this summer',
    'The January transfer window opens for business next week',
    'The transfer window opens in January and shuts in February',
    'The window shuts in February',
    'The season starts in August',
    'The Premier League season starts in August',
    'The season kicks off in August',
    'The match starts in January',
    'The derby is in March',
    'Arsenal play City in January',
    'The new Premier League season launches in August',
    "The club launch a new women's team in 2027",
    'Chelsea launch a bid for the striker in January',
    'Newcastle launch an assault on the top four this season',
    'Villa launch another comeback this season',
    'Salah launches another run in January',
    'Haaland launches a one man title charge this season',
    'Forest launch counter attacks for fun this season',
    'They launch long balls from deep this season',
    'Wolves launch attack after attack in January',
    'Brentford launch a counter attack from every corner this season',
    'The keeper launches it long from every goal kick this season',
    'Pickford launches long balls for fun this season',
    'Raya launches it forward from the back this season',
    'City launch a defence of their title this season',
    'City launch their title defence in August',
    'Palace launch their European campaign in September',
    'Leeds launch their season in August',
    'Sunderland launch a fightback in the new year',
    'Fulham launch a late run in April',
    'Brighton launch a new recruitment plan this summer',
    'The FA launches an inquiry in January',
    'UEFA launch a new competition this season',
    'The Premier League launch an investigation in March',
    'The league launches a new ball for the winter',
    'The manager launches a rant in January',
    'The manager launches into a rant about January fixtures',
    'The gaffer launches a defence of his striker this season',
    'Rangers launch a charge in the new year',
    'Celtic launch an appeal in March',
    'England launch their World Cup bid in June',
    'Scotland launch their campaign in June',
    'The fixtures go live in June',
    'The new fixtures go live in June',
    'The official release of the fixtures is in June',
    'Season tickets go live in May',
    'Derby tickets go live in January',
    'Away tickets go live next week',
    'United go live on Sky in January',
    'Arsenal go live on TNT in March',
    'Liverpool go live on TV again this season',
    'The derby goes live on Sky in February',
    'The game goes live on BBC in January',
    "Arsenal's new stand opens to everyone in August",
    'The club museum opens to everyone in the spring',
    'The fan zone opens to everyone in January',
    'Launching attacks from the back this season',
    'Launching counters from their own box this season',
    'Can Spurs launch a title charge in the new year?',
    'Will Villa launch a late charge in April?',
    'Who launches a comeback in January?',
    'How City launch attacks from the left this season',
    'Why Chelsea launch their season in August with a derby',
    'If Liverpool launch a run in January, it is over',
    'When Newcastle launch an attack this season, everyone runs',
    'As City launch another charge in April, Arsenal wobble',
    'Full Time: City launch a comeback in January',
    'At full time Arsenal launch an appeal in January',
    'The Champions launch their title defence in August',
    'The hosts launch a comeback in the new year',
    'The striker launches a run of goals in January',
    'The winger launches another run at the full back this season',
    'The captain launches a defence of the manager in January',
    'Rice launches a rocket in January',
    'Bournemouth launch raids from both wings this season',
    'Burnley launch an assault on the table in the new year',
    'Leicester launch a survival bid in January',
    'Ipswich launch a survival run in the new year',
    'Southampton launch a search for a manager in January',
    'West Ham launch a rebuild this summer',
    'Everton launch a new era this season',
    'Everton launch a new era in their new home next season',
    'Tottenham launch a rebuild in January',
    'Juventus launch a bid for him in January',
    'Bayern launch a raid for Wirtz in January',
    'Barcelona launch a bid for Rashford this summer',
    'Real Madrid launch a move for him in January',
    'Milan launch a move for the defender in January',
    'Inter launch an attack in January',
    'PSG launch a comeback this spring',
    'The launch of the 2026/27 Premier League season',
    'The launch of the new Premier League season in August',
    'The launch of the new kit is in July',
    'The launch of the third shirt in September',
    'The launch of the transfer window in January',
    'The launch of the Club World Cup in June',
    'Man City launch a legal appeal in January',
    'Manchester United launch a new stand in 2027',
    'Man United launch their new kit this summer',
    'Newcastle United launch a new stadium plan in 2027',
    'Aston Villa launch their season in August',
    'Nottingham Forest launch a protest in January',
    'Crystal Palace launch an appeal in July',
    'Six defenders and not one can launch an attack this season',
    'Nobody launches a cross like him this season',
    'Nobody launches a free kick from there this season',
    'He launches it into the stands in January',
    'He will launch it long again this season',
    'She launches a comeback in January',
    'He launches a comeback in January',
    'Two signings arrive in January',
    'The new striker arrives in January',
    'The loan starts in January',
    'His ban ends in January',
    'The wait for a title ends in May',
    'The wait for the derby ends in January',
    'The striker returns in January',
    'The league resumes in January',
    'The Cup final is in May',
    'Released in June, signed in July',
    'Chelsea release two players in June',
    'City open 2027 with a derby',
    'Arsenal open the new year at home',
    'The new year opens with a derby',
    'The stadium opens for the first match in August',
    'United launch an academy in 2027',
    'The new boots launch in January',
    'The new boots launch next season',
    'The World Cup launches in June',
    'The FA Cup launches a new trophy in January',
    'The new league campaign launches in August',
    'Wales launch a World Cup bid in March',
    'Ireland launch a comeback in March',
    'Dortmund launch wave after wave from the first minute in April',
    'Napoli launch attacks from deep in January',
    'Six points off, and City launch a chase in January',
    'Kane launches a title charge in January',
    'A new manager launches a new era in January',
    'The new owner launches a rebuild in January',
    'Fans launch a protest in January',
    'The board launches a review in January',
    'City launch their Christmas advert this winter',
    'In January City launch a comeback',
    'In January, Arsenal launch a comeback',
    'This season the new stand opens to everyone',
    'In July the new kit launches',
    'In August the season launches',
    'This season Salah launches another run',
    'In June, the fixtures go live',
    'Arsenal want to launch a comeback in January',
    'Salah is launching another run this season',
    'Saka will launch a run in January',
    'Arsenal win again and launch a title charge in January',
    'Can anyone launch a title charge this season?',
)

# Subjects the rule has no list for. It refuses them because nothing says they are football's.
SUBJECTS = (
    'The podcast', 'The shows', 'Our new app', 'The new app', 'The free app', 'Our app', 'The AI Pundits podcast network',
    'Full Time by Mindmaker', 'The full thing', 'Something new', 'Your new favourite podcast', 'The big one', 'Every show',
    'The pundits', 'Football talk that fits your pocket', 'A new kind of football show', 'AI Pundit shows for every club',
    'The match show for every fan', 'The AI Pundits are here to stay and', 'The beta', 'Six voices for every club',
    'The home of match reaction', 'Every club', 'Takes on every match', 'The new season', 'Arsenal', 'City fans, your show',
    'The wait is over. It')
REFUSED = 'names a launch or release time (22 release bar: no new date is set)'

# Full-time's commercialState since 22 December 2026: no public release date, and only Krish sets a target.
TARGETS = (
    'The target release is January 2027.', 'The release target has moved to spring.', 'We are aiming for February.',
    'Full Time has a new target date.', 'We\u2019re targeting the new year.', 'The launch window is open.',
    'Our target month is March.', 'Full Time is on track for spring.', 'The AI Pundits are aiming for January.',
    'Targeting a public release.', 'fulltime.fm is aiming for February', 'A new launch target is set.')
TARGET_FOOTBALL = (
    'United missed their top transfer target.', 'City are aiming for the top four.', 'A target man who cannot head it.',
    'His release clause is the whole story.', 'We are aiming for the January window, says nobody at Spurs.',
    'The target date for his return has slipped again.', 'Arsenal had one shot on target this season.',
    'Chelsea are targeting January signings.', 'An AI Pundit says Leeds are on track for a good spring.',
    'We asked an AI Pundit who United should target.')


class LaunchCopyTest(unittest.TestCase):
    def test_a_release_target_is_refused_with_or_without_a_date(self):
        for line in TARGETS:
            with self.subTest(line=line):
                self.assertTrue(launch_copy.names_a_target(line))
                self.assertTrue(any('names a release target' in e for e in growth.check_pack(
                    {'kind': 'daily', 'items': [{'platform': 'tiktok', 'text': line}]}, {})))

    def test_football_targets_pass(self):
        for line in TARGET_FOOTBALL + FOOTBALL + MORE_FOOTBALL:
            with self.subTest(line=line):
                self.assertFalse(launch_copy.names_a_target(line))

    def test_the_full_version_is_the_product(self):
        self.assertTrue(launch_copy.names_a_date('The full version lands in the new year.'))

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

    def test_an_ordinary_or_disguised_subject_is_refused(self):
        for line in ORDINARY + DECOYS:
            with self.subTest(line=line):
                self.assertTrue(launch_copy.names_a_date(line))

    def test_a_launch_is_refused_whoever_the_subject_is(self):
        verbs = ('launches', 'will launch', 'is launching', 'goes live', 'opens to everyone', 'launch', 'are going live')
        dates = ('in January', 'by March', 'this spring', 'next season', 'early next year', 'for the new year', 'from May',
                 'in 2027', 'on 3 February')
        endings = ('', '. Six AI Pundits', ', with six AI Pundits', ', says an AI Pundit')
        for i, (subject, verb, date) in enumerate(product(SUBJECTS, verbs, dates)):
            line = '%s %s %s%s' % (subject, verb, date, endings[i % 4])
            with self.subTest(line=line):
                self.assertTrue(launch_copy.names_a_date(line))
        for subject, date in product(SUBJECTS[:18], dates):
            for shape in ('{1}, {0} launches. AI Pundits', 'We launch {0} {1}. AI Pundits', 'Launching {1}: {0}. AI Pundits'):
                line = shape.format(subject, date)
                line = line[0].upper() + line[1:]
                with self.subTest(line=line):
                    self.assertTrue(launch_copy.names_a_date(line))

    def test_more_football_passes_alone_and_beside_an_ai_pundit(self):
        for football in MORE_FOOTBALL:
            for line in (football, football.rstrip('?') + ', says an AI Pundit', 'An AI Pundit says ' + football):
                with self.subTest(line=line):
                    self.assertFalse(launch_copy.names_a_date(line))

    def test_the_pack_check_uses_the_rule(self):
        def errors(text):
            return growth.check_pack({'kind': 'daily', 'items': [{'platform': 'tiktok', 'text': text}]}, {})
        self.assertTrue(any(REFUSED in e for e in errors('The AI Pundits launch on 3 February')))
        self.assertTrue(any(REFUSED in e for e in errors(ORDINARY[0])))
        self.assertFalse(any('launch' in e for e in errors(
            'City launch a title charge this season, says an AI Pundit')))


if __name__ == '__main__':
    unittest.main()
