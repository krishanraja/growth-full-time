"""The weekly forecast (docs/GET-GOING.md, F7): how many shares, and how many listeners who share, each
step still ahead on the North Star's ladder needs.

Two rates are read from one whole London week of the product's own export, never assumed:
- listeners per share = attributed_new_completers / shares_created;
- shares per sharing listener = shares_created / sharing_listeners.
Shares needed is the step divided by the first rate; sharing listeners needed is the shares needed divided
by the second. A rate that was not measured, is stale, or rests on a zero answers "unknown" with the reason,
and nothing fills it in. It is a plan at last week's rates, not a promise: a listener can arrive from a share
made the week before, and a small count moves a lot, so the range follows the rough 95% interval
(attribution.poisson_interval). It reads the private journal and the North Star file, and nothing else:
no network, no post, no send, no spend. It assumes nothing about what a show is."""
import datetime as dt
import math

from . import attribution, engine_state
from .measurements import scorecard

LISTENERS, SHARES, SHARERS = 'attributed_new_completers', 'shares_created', 'sharing_listeners'
SAYS = {LISTENERS: 'new listeners who arrived through a shared link', SHARES: 'shares made',
        SHARERS: 'listeners who shared'}
UNKNOWN = 'unknown'


def last_week(today):
    """The last whole London week, Monday to Sunday."""
    end = today - dt.timedelta(days=today.weekday() + 1)
    return end - dt.timedelta(days=6), end


def _why(card, metrics):
    """Why the rate built from these inputs is unknown, or ''."""
    for name in metrics:
        if card[name]['status'] != 'measured':
            return f'{SAYS[name]}: {card[name]["status"]} for the week'
    if len({card[name]['source'] for name in metrics}) > 1:
        return 'the counts come from different sources'
    zero = next((name for name in metrics if card[name]['value'] == 0), None)
    return f'{SAYS[zero]}: 0 in the week, so no rate can be worked out' if zero else ''


def _up(value):
    """A whole number, rounded up; the first rounding forgives floating-point dust."""
    return math.ceil(round(value, 6))


def forecast(rows, today, as_of=None, root=None):
    """{'week', 'inputs', 'steps', 'unknown'}: each step whose week has not closed, with what it needs."""
    star = engine_state.north_star(root) if root else engine_state.north_star()
    if not star:
        raise ValueError('the ladder in docs/NORTH_STAR.md could not be read')
    start, end = last_week(today)
    card = scorecard(rows, start.isoformat(), end.isoformat(), as_of)
    inputs = {name: {'value': card[name]['value'] if card[name]['status'] == 'measured' else UNKNOWN,
                     'status': card[name]['status']} for name in (LISTENERS, SHARES, SHARERS)}
    no_shares = _why(card, (LISTENERS, SHARES))
    no_sharers = no_shares or _why(card, (SHARES, SHARERS))
    listeners, shares, sharers = (card[name]['value'] for name in (LISTENERS, SHARES, SHARERS))
    steps = []
    for day, target in star['ladder']:
        if day <= today:        # the reading on this day covers the seven days before it: that week has closed
            continue
        step = {'week_start': (day - dt.timedelta(days=7)).isoformat(),
                'week_end': (day - dt.timedelta(days=1)).isoformat(), 'new_listeners': target,
                'shares_needed': UNKNOWN, 'shares_range': UNKNOWN, 'sharing_listeners_needed': UNKNOWN}
        if not no_shares:
            needed = target * shares / listeners
            low, high = attribution.poisson_interval(listeners)
            step['shares_needed'] = _up(needed)
            step['shares_range'] = [_up(target * shares / high), _up(target * shares / low) if low > 0 else UNKNOWN]
            if not no_sharers:
                step['sharing_listeners_needed'] = _up(needed * sharers / shares)
        steps.append(step)
    return {'week': [start.isoformat(), end.isoformat()], 'inputs': inputs, 'steps': steps,
            'unknown': {key: why for key, why in (('shares_needed', no_shares),
                                                  ('sharing_listeners_needed', no_sharers)) if why}}


def _number(value):
    return value if value == UNKNOWN else f'{value:,}'


def line(result):
    """The next step in one plain sentence, for a released weekly report."""
    if not result['steps']:
        return 'Forecast: every step of the North Star ladder has passed.'
    step, unknown = result['steps'][0], result['unknown']
    text = (f'Forecast for {step["week_start"]} to {step["week_end"]}: {step["new_listeners"]:,} new listeners need '
            f'{_number(step["shares_needed"])} shares from {_number(step["sharing_listeners_needed"])} listeners who '
            f'share, at the rates of {result["week"][0]} to {result["week"][1]}.')
    why = unknown.get('shares_needed') or unknown.get('sharing_listeners_needed')
    return (text + (f' Unknown because of {why}.' if why else ''))[:500]
