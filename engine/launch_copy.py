"""Does a line of public copy put a month, season or year on a Full Time launch?

December was the target until 21 December 2026 and nothing has replaced it (full-time docs/22, the
release bar), so any month, season or year beside a Full Time launch is a promise nobody has made.
Football uses the same words: clubs launch title charges, strikers launch runs of goals, kits launch
in July. So the date alone is not enough. A line is refused only when the thing launching is:

- Full Time, the AI Pundits, or "we", "it" or "they" doing the launching themselves;
- a bare launch with nothing named ("Launching this spring", "Public release: March 2027");
- the launch, release or opening of Full Time or the AI Pundits.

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

_PRODUCT = (r'(?:(?:Full[ -]?Time|FULL[ -]?TIME)|(?:AI|ai|Ai)[ -](?i:pundits?)|'
            r'(?i:(?:our|the) (?:app|pundits|public release|full release|service|podcast app)))')
_POSSESSIVE = r'(?:\'s|\u2019s|\'|\u2019)?'
# Words that may stand between the product and its verb without changing who is launching.
_AUX = (r'(?:\s+(?i:app|shows?|podcasts?|is|are|was|be|been|being|will|would|can|could|should|might|may|to|and|'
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
)]


def names_a_date(text):
    """True when the copy promises when Full Time launches."""
    text = re.sub(r'(?i)\bfulltime\.fm\b', 'Full Time', text)
    return any(rx.search(text) for rx in RULES)
