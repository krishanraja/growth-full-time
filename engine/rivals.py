"""The watch on rival shows (docs/GET-GOING.md, F8): which of their posts travelled further than usual.

Input is a list of public post readings a person or an approved read saved by hand as
local/audience/rivals.json. Nothing here reads the network. Each reading is a subject and counts:
no author, no comment text, no person. A rival's words, clips and format are never copied into Full
Time; the watch says what subject travelled, so a show of our own can have its own view of it.

A post is compared only with the same show's own usual (the median of its posts in the last 14 days):
on shares when the show has three posts with a share count, else on views. With fewer than three, or
a usual of 0, the answer is "unknown". It assumes nothing about what a Full Time show is."""
import datetime as dt
import re
from statistics import median

from . import audience, policy

FIELDS = {'show', 'platform', 'post_ref', 'subject', 'published_at', 'observed_at', 'source', 'shares', 'views',
          'comments'}
COUNTS = ('shares', 'views', 'comments')
BASES = ('shares', 'views')         # a share is nearest to the North Star; views only when shares are not shown
DAYS, ENOUGH, TRAVELLED = 14, 3, 2.0
UNKNOWN = 'unknown'


def checked(readings, now):
    """The newest valid reading of each post published in the last 14 days."""
    newest = {}
    for reading in readings or []:
        if not isinstance(reading, dict) or set(reading) - FIELDS:
            raise ValueError('a rival reading has only ' + ', '.join(sorted(FIELDS)))
        for key in ('show', 'post_ref', 'subject', 'source'):
            if not isinstance(reading.get(key), str) or not reading[key].strip() or len(reading[key]) > 300:
                raise ValueError(f'a rival reading needs its {key} in under 300 characters')
        if reading.get('platform') not in audience.PLATFORMS:
            raise ValueError('a rival reading needs one of these platforms: ' + ', '.join(audience.PLATFORMS))
        if re.sub(r'[^a-z]', '', reading['show'].lower()) in ('fulltime', 'fulltimefm'):
            raise ValueError('Full Time is not a rival; its own posts are read as performance')
        for key in COUNTS:
            if reading.get(key) is not None and not audience._count(reading[key]):
                raise ValueError(f'{key} must be a whole number, or left out when the platform does not show it')
        if policy.sensitive_errors(reading):
            raise ValueError('a rival reading carries credential-like or private content')
        published = audience._moment(reading.get('published_at'), 'published_at')
        observed = audience._moment(reading.get('observed_at'), 'observed_at')
        if observed < published:
            raise ValueError('a post cannot be read before it was published')
        if observed > now or now - published > dt.timedelta(days=DAYS):
            continue
        key = (reading['platform'], reading['post_ref'])
        if key not in newest or observed > newest[key]['observed_at']:
            newest[key] = dict(reading, published_at=published, observed_at=observed)
    return list(newest.values())


def _usual(posts):
    """(basis, the show's usual count), or (None, None) when three posts do not show the same count."""
    for basis in BASES:
        seen = [p[basis] for p in posts if p.get(basis) is not None]
        if len(seen) >= ENOUGH and median(seen) > 0:
            return basis, median(seen)
    return None, None


def watch(readings, now=None):
    """{'posts': every post with its times-the-usual, best first, 'travelled': the ones at twice the
    show's usual or more, 'unknown': the shows with too little to say}. Compared per show and platform."""
    moment = audience._now(now)
    groups = {}
    for post in checked(readings, moment):
        groups.setdefault((post['show'].strip(), post['platform']), []).append(post)
    posts, unknown = [], []
    for (show, platform), group in sorted(groups.items()):
        basis, usual = _usual(group)
        if basis is None:
            unknown.append({'show': show, 'platform': platform, 'posts': len(group),
                            'why': f'fewer than {ENOUGH} posts show the same count, or the usual is 0'})
        for post in group:
            count = post.get(basis) if basis else None
            posts.append({'show': show, 'platform': platform, 'post_ref': post['post_ref'],
                          'subject': post['subject'], 'published_at': post['published_at'].isoformat(),
                          'basis': basis or UNKNOWN, 'count': UNKNOWN if count is None else count,
                          'times_usual': UNKNOWN if count is None else round(count / usual, 1)})
    posts.sort(key=lambda p: (p['times_usual'] == UNKNOWN, 0 if p['times_usual'] == UNKNOWN else -p['times_usual'],
                              p['show'], p['post_ref']))
    return {'posts': posts, 'unknown': unknown,
            'travelled': [p for p in posts if p['times_usual'] != UNKNOWN and p['times_usual'] >= TRAVELLED]}
