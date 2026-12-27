"""Does a line of public copy put a month, season or year on a Full Time launch?

December was the target until 21 December 2026 and nothing has replaced it (full-time docs/22, the
release bar), so any month, season or year beside a Full Time launch is a promise nobody has made.
On 22 December full-time went further: there is no public release date at all, and only Krish sets a new
target (docs/product-state.json, commercialState). So a release target is refused too, with a date or
without one (TARGETS).
Football uses the same words: clubs launch title charges, strikers launch runs of goals, kits launch
in July. So the date alone is not enough. A line is refused when either is true:

- the thing launching is Full Time, the AI Pundits, their app, podcast or shows, "we", "it", "they",
  or nothing named at all (RULES);
- it has a launch, a full release, "go live" or "open to everyone" beside a date, and the launch is not
  plainly football's own (LAUNCHES and _is_football).

The second test refuses when in doubt. It does not need to know the subject: it needs to know the
football. A subject or object it has never seen is refused, and a person reads every draft anyway.

Days, weeks and "soon" are not read here. "December", "launch date", "release date" and "coming
soon" are refused outright by AVOID in growth.py.
"""
import re

_I = '(?i:%s)'
# A month needs a capital, except in full lower case where "may" and "march" must follow a preposition.
_MONTH = (r'(?:Jan(?:uary)?|Feb(?:ruary)?|March|April|May|June|July|Aug(?:ust)?|Sept?(?:ember)?|Oct(?:ober)?|'
          r'Nov(?:ember)?|JANUARY|FEBRUARY|MARCH|APRIL|MAY|JUNE|JULY|AUGUST|SEPTEMBER|OCTOBER|NOVEMBER|'
          r'january|february|april|june|july|august|september|october|november)')
_SEASON = _I % r'spring|summer|autumn|winter|(?:new |next |this )?(?:year|season)'
_YEAR = r'20\d\d(?:[/-]\d\d)?'
_DAY = _I % r'\d{1,2}(?:st|nd|rd|th)?(?:\s+of)?'
_PREP = _I % (r'in|on|by|for|from|around|before|after|during|this|next|early|late|later|mid|come|the|new|'
              r'start of|end of|beginning of|middle of|time for|as early as|as soon as|back end of')
_LEAD = r'(?:' + _PREP + r'[\s-]+){0,5}'
_DATE = (r'\b(?:' + _LEAD + r'(?:' + _DAY + r'\s+)?' + _MONTH + r'\b(?:,?\s+' + _YEAR + r')?'
         r'|(?!(?i:the|new|come)\b)(?:' + _PREP + r'[\s-]+){1,5}(?:' + _SEASON + r'|' + _YEAR + r'|(?i:may|march))\b'
         r'|' + _YEAR + r'\b'
         r'|(?i:spring|summer|autumn|winter)(?:\s+' + _YEAR + r'\b|(?=\s+(?i:launch|release)\b)))')

# What Full Time is called when it is not named: "our new app", "the podcast", "every daily show".
_THING = (r'(?:(?:our|the|your|a|an|this|every|each|all|six|new) )'
          r'(?:(?:new|free|full|first|whole|daily|weekly|public|open|official|ai|pundits?|podcast|football|fan|fans|'
          r'mobile|web|iphone|android|club|six) ){0,3}'
          r'(?:app|apps|pundits|podcasts?|shows?|network|beta|site|website|platform|service|version|public release|full release)\b')
_PRODUCT = (r'(?:(?:Full[ -]?Time|FULL[ -]?TIME)(?: by Mindmaker)?|(?:AI|ai|Ai)[ -](?i:pundits?)|(?i:' + _THING + r'))')
_POSSESSIVE = r'(?:\'s|\u2019s|\'|\u2019)?'
# Words that may stand between the product and its verb without changing who is launching.
_AUX = (r'(?:\s+(?i:app|shows?|podcasts?|network|is|are|was|be|been|being|will|would|can|could|should|might|may|to|and|'
        r'has|have|not|now|all|both|six|finally|officially|publicly|properly|fully|only|just|also|then|first|'
        r'set|due|expected|planned|scheduled|ready|about|going|gets?|getting|hopes?|plans?|aims?|wants?|'
        r'aiming|hoping|planning|beta|team))')
_VERB = _I % (r'launch(?:es|ed|ing)?|releas(?:e|es|ed|ing)|debuts?|debuting|arriv(?:e|es|ing)|land(?:s|ing)?|'
              r'com(?:e|es|ing)|roll(?:s|ing)? out|go(?:es|ing)? (?:live|public)|hits?|reach(?:es)?|drops?|dropping|'
              r'(?:open(?:s|ing)?(?: up)?|start(?:s|ing)?|begin(?:s|ning)?)'
              # "The AI Pundits open the new season with a row" starts a season, not Full Time.
              r'(?!\s+(?:the|their|a)\s+(?:new\s+)?(?:season|year)\b|\s+this\s+(?:season|year)\s+(?:with|by|on|against)\b)')
# States are a launch only when they say to whom, or sit right beside the date.
_STATE = (_I % r'out|live|available|open|here|public|with you'
          + r'(?!\s+(?i:for|all)\s+(?i:the |a |rest of the |whole |new ){0,3}(?i:season|year|spring|summer|autumn|winter)\b)')
# "The AI Pundits start on the January window" names a football month, not a launch.
_NOT_FOOTBALL = (r'(?!(?:\'s|\u2019s)?\s+(?i:window|transfers?|sales?|signings?|fixtures?|games?|match(?:es)?|form|defeats?|wins?|'
                 r'loss(?:es)?|derby|kick-?off|goals?|table|squad)\b)')
_AUDIENCE = (r'(?:\s+(?i:to|for|with|on|across|in|the|your|their|doors|every|all|any|everyone|everybody|anyone|public|publicly|'
             r'fully|officially|properly|fans?|listeners?|testers?|supporters?|phones?|apps?|stores?|web|'
             r'shows?|episodes?|ios|iphone|android|uk|world|is|are|will be|be|set|due|planned|expected|scheduled|coming|happens|'
             r'happening|lands|sometime|date|only|early|late|as|soon|now|again|properly))')
_SEP = r'(?:\s*[:,\u2013-]?\s*)'
_GAP = r'[^.!?\n]{0,40}?'
# "The AI Pundits launch into a row this season" is football talk, not a release.
_FIGURE = (r'(?!\s+(?i:into|an?\s+(?:\w+\s+)?(?:attack|rant|defen[cs]e|tirade|row|argument|charge|comeback|broadside|'
           r'campaign|challenge)|another\b))')

_NOUN = _I % r'launch|release|roll-?out|opening|debut|arrival'
_KIND = _I % r'(?:public|full|open|official|general|wider|proper|big|grand|app)'

RULES = [re.compile(p) for p in (
    # The product launches, with or without an object, and a date in the same sentence.
    r'\b' + _PRODUCT + _AUX + r'{0,6}\s+(?i:launch(?:es|ed|ing)?|releas(?:e|es|ed|ing)|debuts?|debuting|roll(?:s|ing)? out|'
    r'go(?:es|ing)? (?:live|public)|opens? (?:up )?to every(?:one|body))\b' + _FIGURE + _GAP + _DATE,
    # Softer verbs and states only when nothing but the audience stands before the date.
    r'\b' + _PRODUCT + r'(?:\s*[:,])?' + _AUX + r'{0,6}\s+(?:' + _VERB + r'|' + _STATE + r')' + _AUDIENCE + r'{0,7}' + _SEP + _DATE + _NOT_FOOTBALL,
    # We, it or they launch, with nothing else named.
    r'\b(?i:we|it|they|we\'re|it\'s|they\'re|we\u2019re|it\u2019s|they\u2019re|we\'ll|it\'ll|they\'ll|we\u2019ll|it\u2019ll|they\u2019ll)' + _AUX
    + r'{0,5}\s+(?i:launch(?:es|ing)?|go(?:es|ing)? (?:live|public)|opens? (?:up )?to every(?:one|body))\b' + _AUDIENCE
    + r'{0,7}' + _SEP + _DATE,
    # A bare launch at the start of a clause: "Launching this spring", "Live January 2027".
    r'(?:^|[.!?\n:;,(\u2013-]\s*)(?i:(?:will |is |are |now |finally ){0,2}(?:launch(?:es|ing)?|go(?:es|ing)? (?:live|public))|'
    r'coming|live|opens? to every(?:one|body))' + _AUDIENCE + r'{0,7}' + _SEP + _DATE + r'(?=\s*(?:$|[.!?\n:;,)\u2013-]))',
    # A launch as a noun with no other owner: "our launch in March", "full release planned for spring".
    r'(?:^|[.!?\n:;,(]\s*|\b(?:' + _KIND + r'|(?i:our|its|the|a|their))\s+)(?i:launch|release|roll-?out)\b' + _AUDIENCE + r'{0,7}'
    + _SEP + _DATE,
    # The launch of the product, in either order.
    r'\b' + _NOUN + r'\s+(?i:of|for)\s+(?:(?i:the|our|all|six|new)\s+){0,3}' + _PRODUCT + _GAP + _DATE,
    r'\b(?i:launch(?:es|ing)?|releas(?:e|es|ing)|unveil(?:s|ing)?|debut(?:s|ing)?|open(?:s|ing)?|roll(?:s|ing)? out|'
    r'bring(?:s|ing)?)\s+(?:(?i:the|our|all|six|new)\s+){0,3}' + _PRODUCT + _GAP + _DATE,
    r'\b' + _PRODUCT + _POSSESSIVE + r'\s+(?:' + _KIND + r'\s+){0,2}' + _NOUN + r'\b' + _FIGURE + _GAP + _DATE,
    r'\b' + _DATE + r'\s+(?:' + _KIND + r'\s+)?' + _NOUN + r'\s+(?i:of|for)\s+(?:(?i:the|our|all|six)\s+){0,3}' + _PRODUCT,
    # Getting or first hearing it: "Get Full Time in January", "Hear the AI Pundits from January".
    r'\b(?i:get|download|try|install)\s+(?:(?i:the|our|all|six)\s+){0,3}' + _PRODUCT + _AUDIENCE + r'{0,5}' + _SEP + _DATE + _NOT_FOOTBALL,
    r'\b(?i:get|try|hear|meet|listen to|play)\s+(?:(?i:the|our|all|six)\s+){0,3}' + _PRODUCT + _AUDIENCE + r'{0,5}\s+(?i:from)\s+'
    + _DATE + _NOT_FOOTBALL,
    # The date first: "In January the AI Pundits launch", "Spring is when Full Time opens".
    r'(?:^|[.!?\n]\s*)' + _DATE + r'(?:\s+' + _YEAR + r')?(?:' + _SEP + r'|\s+(?i:is when|sees|brings)\s+)(?:(?i:the|our|all|six)\s+){0,3}'
    + _PRODUCT + _AUX + r'{0,6}\s+(?i:launch(?:es|ing)?|debuts?|arrives?|land|lands|go(?:es)? (?:live|public)|opens?|roll(?:s)? out|'
    r'(?:out|live|available|open) (?:to|for) (?:every(?:one|body)|all))\b' + _FIGURE,
)] + [re.compile(p) for p in (
    # The wait for it ends: "The wait for the AI Pundits ends in January".
    r'\b(?i:wait|waiting|countdown)\s+(?i:for|to)\s+(?:(?i:the|our|all|six|new)\s+){0,3}' + _PRODUCT + _GAP
    + r'\b(?i:ends?|ending|over|finish(?:es)?|stops?)' + _AUDIENCE + r'{0,3}' + _SEP + _DATE,
)]

# A target for the release, dated or not: only Krish sets one, and none is set. A transfer target, a target
# man and a side aiming for the top four are football's and pass, because each rule needs a release, a
# launch, or Full Time itself doing the aiming.
_AIMING = _I % (r'(?:aim(?:s|ing)?|hop(?:e|es|ing)|plan(?:s|ning)?|shoot(?:s|ing)?|push(?:es|ing)?)\s+(?:for|on)|'
                r'target(?:s|ing)?|working (?:to|towards?)|on (?:track|course) for')
TARGETS = [re.compile(p) for p in (
    r'\b(?i:release|launch|roll-?out)\s+(?i:targets?|windows?|timelines?|timetables?|months?)\b',
    r'\b(?i:target(?:ed|ing)?)\s+(?:(?i:for|a|an|the|our|its|public|full|open|official|new|first)\s+){0,4}(?i:release|launch|roll-?out)\b',
    r'\b(?:(?:Full[ -]?Time|FULL[ -]?TIME)\b' + _POSSESSIVE + r'|(?i:we|our|we[\'\u2019](?:ve|re|ll))\b)' + _GAP
    + r'\b(?i:target)\s+(?i:date|month)\b',
    r'\b(?:' + _PRODUCT + r'|(?i:we|we[\'\u2019]re))(?:\s+(?i:is|are|now|still|all))*\s+' + _AIMING + r'\s+(?:' + _DATE
    + r'|(?i:(?:the|early|late|mid)[\s-]+){0,3}' + _SEASON + r'\b)' + _NOT_FOOTBALL,
)]

# Any launch beside a date, whoever is launching. The first date list is the rule of 22 December 2026 as it
# was first written, kept whole so that nothing it refused can slip past unless _is_football clears it.
_LAUNCH = (r'\b(?P<verb>(?i:launch(?:es|ing)?|(?:public|full|open|official) release|go(?:es|ing)? live|'
           r'opens? to every(?:one|body)))\b')
_FIRST_DATES = (r'\b(?i:(?:in|by|for|from|this|next|early|late)\s+(?:the\s+)?(?:early\s+|late\s+|new\s+)?'
                r'(?:january|february|march|april|may|june|july|august|september|october|november|'
                r'spring|summer|autumn|winter|year|season|20\d\d))\b')
LAUNCHES = re.compile(_LAUNCH + r'(?P<gap>' + _GAP + r')(?P<date>' + _FIRST_DATES + r'|' + _DATE + r')')
# The date first and the launch last: "In January, something new launches".
DATE_FIRST = re.compile(r'(?:^|[.!?\n]\s*)(?P<date>' + _FIRST_DATES + r'|' + _DATE + r')(?P<gap>)[^.!?\n]{1,60}?\s' + _LAUNCH
                        + r'(?=\s*(?:$|[.!?\n,;:)\u2013-])|\s+(?i:to|for|with|on)\b)')

# Words for the product. "City show they can" is a verb, not a show.
_OURS = (r'\b(?:full[ -]?time|pundits?|apps?|podcasts?|pods?|shows?(?!\s+(?:they|that|how|why|no|signs|up|us|he|she|what|it)\b)|'
         r'networks?|betas?|sites?|websites?|platforms?|services?|products?|features?|tools?|trackers?|feeds?|channel|'
         r'episodes?|newsletters?|versions?|audio|mindmaker|listeners?|testers?)\b')
_OURS_BEFORE = re.compile(_OURS, re.I)
_OURS_AFTER = re.compile(_OURS.replace('full[ -]?time|pundits?|', ''), re.I)
# "The fixtures go live in January on Full Time" is Full Time's news.
_WITH_US = re.compile(r'\b(?:on|with|by|from|at|in|via|through|inside|to|hear|meet|get)\s+(?:\w+\s+){0,2}(?:full[ -]?time|AI pundits?)\b', re.I)
# An AI Pundit talking about football is not the thing launching: "The AI Pundits say City launch ...".
_SPEAKER = re.compile(
    r'^.*\b(?:AI )?pundits?\s+(?:(?:all|both|still|now|also|just|never|even)\s+)?'
    r'(?:says?|said|thinks?|argues?|arguing|asks?|asking|reckons?|believes?|predicts?|expects?|insists?|claims?|doubts?|'
    r'wonders?|fears?|warns?|watch(?:es)?|saw|sees?|explains?|debates?|on|as|when|if|because|but)\b'
    r'(?:\s+(?:that|about|why|how|whether|if|over|on))?', re.I)
_CREDIT = re.compile(r',?\s*\b(?:(?:says?|asks?|reckons?|argues?|thinks?|warns?)|according to)\s+(?:\w+\s+){0,2}AI pundits?\b', re.I)
_WHISTLE = re.compile(r'\b(?:at|by|before|after|until) full[ -]time\b', re.I)

_CLUB = (r'(?:Arsenal|(?:Aston )?Villa|(?:AFC )?Bournemouth|Brentford|Brighton|Burnley|Chelsea|(?:Crystal )?Palace|Everton|'
         r'Fulham|Leeds(?: United)?|Leicester|Ipswich|Southampton|Sunderland|Liverpool|(?:Man(?:chester)? )?(?:City|United)|'
         r'Newcastle(?: United)?|(?:Nottingham )?Forest|(?:Tottenham|Spurs)|West Ham|Wolves|Celtic|Rangers|Barcelona|Barca|'
         r'(?:Real |Atletico )?Madrid|Bayern(?: Munich)?|Dortmund|Juventus|Inter|Milan|Napoli|PSG|Ajax|Benfica|Porto|'
         r'England|Scotland|Wales|Ireland|'
         r'(?i:clubs?|champions|visitors|hosts|manager|gaffer|striker|winger|midfielder|defender|goalkeeper|keeper|captain|owners?|board|'
         r'premier league|league|uefa|fifa|the fa|efl))')
_KIT = r'(?:kits?|shirts?|strips?|boots|stands?|stadium|training ground|academy|fan ?zone|club shop|museum|statue|mural|(?:season|away|home|derby|cup|final) tickets?)'
_FIXED = (r'(?:fixtures?|fixture list|(?:the|transfer|january|summer|winter) window|(?:premier|champions|europa|conference|super) league|'
          r'(?:world|fa|league|carabao|nations) cup|euros)')
_SEASON_NOUN = r'(?:season|campaign)'
# Before a football subject: the start of a clause, never a preposition ("takes for every club launch ...").
_START = (r'(?:^|,|\b(?:when|as|if|once|after|before|until|while|why|how|whether|that|who|can|could|will|would|should|did|do|'
          r'does|but|and|or|because|so|say|says)\b)\s*')
_WORDS = (r"(?:(?!(?i:for|of|in|on|to|from|with|by|at|about|our|my|your|we|every|each|all|any|six|"
          r"launch|beta|early|access|preview|live|waitlist|invites?|sign-?ups?)\b)[\w\u2019'-]+\s+){0,4}")
_BE = (r'(?:\s+(?i:is|are|was|will|would|can|could|should|may|might|must|to|have|has|not|finally|officially|then|also|only|now|'
       r'never|always|often|still|both|be|been|about|set|due|expected|planned|scheduled|ready|just|cannot|can\'t|can\u2019t))')
_CLUB_FIRST = re.compile(_START + r'(?:' + _WORDS + r')' + _CLUB + _BE + r'{0,4}\s*$')
_KIT_FIRST = re.compile(_START + _WORDS + _KIT + _BE + r'{0,4}\s*$', re.I)
_FIXED_FIRST = re.compile(_START + _WORDS + _FIXED + _BE + r'{0,4}\s*$', re.I)
_SEASON_FIRST = re.compile(_START + _WORDS + _SEASON_NOUN + _BE + r'{0,4}\s*$', re.I)
# "We can launch a run in January" may be Full Time talking, so a charge or a run needs a named subject.
_NOBODY = re.compile(r'(?:^|\b(?:we|it|they|our|you|i|the|a|an|now|something|(?:we|they|it|you|i)[\'\u2019]\w+))' + _BE + r'{0,5}\s*$', re.I)
_QUALIFIER = r"(?:(?!(?:for|of|in|on|to|from|with|by|at|and|or)\b)[\w\u2019'/-]+\s+){0,3}"
# The object ends here, so "an attack map" and "a run club" are not an attack and a run.
_END = (r'\b(?=\s*(?:$|[,.;:!?)])|\s+(?:in|on|by|for|from|at|of|to|into|with|without|against|after|before|during|this|next|early|late|'
        r'is|are|was|were|will|has|comes?|came|and|but|when|as|that|every|all|about|over|like|under|again|down|up|than)\b)')
# What only a side on a pitch launches.
_ATTACK = re.compile(r'^\s+(?:' + _QUALIFIER + r'(?:attacks?|counters|counter-?attacks?|raids?|long balls?|cross(?:es)?|free kicks?|rockets?|'
                     r'wave after wave)|(?:it|one|the ball|balls?) (?:long|forward|upfield|into the (?:box|stands?)))' + _END, re.I)
# What a player, club or pundit launches, once somebody has been named.
_CHARGE = re.compile(r'^\s+(?:into\s+)?(?:an?|another|the|their|his|her|its|one|yet another)\s+' + _QUALIFIER
                     + r'(?:charge|title defen[cs]e|run|comeback|fightback|assault|bid|appeal|tirade|rant|row|broadside|'
                     r'protest)' + _END + r'(?!\s+of\s+(?!(?:goals|wins|form|games|results)\b))', re.I)
_PUNDIT_ROW = re.compile(r'^\s+into\s+(?:an?|another|yet another)\s+(?:\w+\s+)?'
                         r'(?:attack|rant|defen[cs]e|tirade|row|argument|broadside)' + _END, re.I)
_PUNDIT_LAST = re.compile(r'\bAI pundits?' + _BE + r'{0,3}\s*$', re.I)
_A_THING = re.compile(r'^\s+(?:up\s+)?(?:an?|the|their|its|his|her|another|two|three)\s+[\w\u2019\'-]+', re.I)
_ON_TV = re.compile(r'^\s+(?:on|to)\s+(?:the\s+)?(?:TV|telly|television|Sky|BBC|ITV|TNT|Amazon|Prime|ESPN|NBC|DAZN|final day|last day)\b', re.I)
_ON_THE_BOX = re.compile(r'(?:\b(?:who|he|she|(?i:the|this|that) (?:match|game|derby|final|cup tie))|' + _CLUB + r')' + _BE + r'{0,3}\s*$')
_OF = r'^\s+of\s+' + _WORDS.replace('-]+', '/-]+')
_OF_FOOTBALL = re.compile(_OF + r'(?:' + _KIT + r'|' + _FIXED + r'|career|attacks?|title charge|comeback)' + _END, re.I)
_OF_SEASON = re.compile(_OF + _SEASON_NOUN + _END, re.I)
# A podcast has seasons too, so a season is football's only with its years, its competition or its month.
_FOOTBALL_SEASON = re.compile(r'\b20\d\d[/-]\d\d|\b(?:premier league|league|cup|title|football|domestic|european|WSL)\b|\baug(?:ust)?\b', re.I)


def _is_football(text, m):
    """True only when the launch at this match is plainly football's: a club, a kit, an attack, a fixture list."""
    before = re.split(r'[.!?\n:;(\u2013\u2014]|\s-\s', text[:m.start('verb')])[-1]
    after = re.split(r'[.!?\n]', text[m.end('verb'):])[0]
    # An AI Pundit may launch into a row. Nothing else of Full Time's may launch near a date.
    if _PUNDIT_ROW.search(after) and _PUNDIT_LAST.search(before):
        return True
    # "Our podcast: the kit launches in January" is still about the podcast.
    if _OURS_AFTER.search(re.split(r'[.!?\n]', text[:m.start('verb')])[-1]):
        return False
    if m.re is DATE_FIRST:
        before = before.replace(m.group('date'), '', 1)
    before = _WHISTLE.sub('', _SPEAKER.sub('', before)).strip(' ,')
    after = _WHISTLE.sub('', _CREDIT.sub('', after))
    gap = _CREDIT.sub('', m.group('gap'))
    if _OURS_BEFORE.search(before) or _OURS_BEFORE.search(gap) or _OURS_AFTER.search(after) or _WITH_US.search(after):
        return False
    verb = m.group('verb').lower()
    if _ATTACK.search(after):
        return True
    if _CHARGE.search(after) and not _NOBODY.search(' ' + before):
        return True
    if 'live' in verb and _ON_TV.search(after) and _ON_THE_BOX.search(before):
        return True
    if _CLUB_FIRST.search(before) and _A_THING.search(after):
        return True
    if verb.endswith('release') or verb.startswith('launch'):
        if _OF_FOOTBALL.search(after):
            return True
        if _OF_SEASON.search(after) and _FOOTBALL_SEASON.search(after):
            return True
    if _KIT_FIRST.search(before):
        return True
    # "The league launch" and "the season launch" name a product's launch as easily as football's.
    if verb != 'launch' or re.search(r'\b(?:will|to|can|could|should|may|might|must)\b[\w ]*$', before, re.I):
        if _FIXED_FIRST.search(before):
            return True
        if _SEASON_FIRST.search(before) and _FOOTBALL_SEASON.search(before + ' ' + m.group('date')):
            return True
    return False


def _launches(text):
    """Every launch beside a date, one that starts inside another included."""
    for rx in (LAUNCHES, DATE_FIRST):
        m = rx.search(text)
        while m:
            yield m
            m = rx.search(text, m.start() + 1)


def names_a_target(text):
    """True when the copy says Full Time has a release target, or aims at a time."""
    text = re.sub(r'(?i)\bfulltime\.fm\b', 'Full Time', text)
    return any(rx.search(text) for rx in TARGETS)


def names_a_date(text):
    """True when the copy promises when Full Time launches, or may."""
    text = re.sub(r'(?i)\bfulltime\.fm\b', 'Full Time', text)
    return (any(rx.search(text) for rx in RULES)
            or any(not _is_football(text, m) for m in _launches(text)))
