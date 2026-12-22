"""One cheap morning batch and one weekly review, with no outbound actions."""
import contextlib
import datetime as dt
import io
from pathlib import Path
import time

from . import policy
from .clock import LONDON
from .measurements import observation_key, read_export, scorecard
from .records import History, atomic_json, fingerprint, instant, now


def constraints(gate, measures, state):
    """The current constraints in priority order, as (key, instruction). The
    morning batch and the clean-runner loop share this list, capped at three."""
    blockers = []
    if not gate['open']:
        blockers.append(('rail', 'Read the stored editorial verdicts for the newest drop; fix the refusal in a full-time session before another paid run.'))
    if measures['attributed_new_completers']['status'] != 'measured':
        blockers.append(('measurement', 'Reconcile the Product fan-share total for the exact seven London days. '
                         'Keep repeat listening separate.'))
    if policy.release_needed(state):
        blockers.append(('release', 'Public acquisition stays held until Krish makes the product release decision and a full-time session records it in its decision log.'))
    return blockers[:3]


def import_observations(history, path):
    """Read once, then append atomically. A correction needs a new capture time."""
    incoming = read_export(path)
    if not incoming:
        raise ValueError('no observations in this export, the read is unknown')
    pending = {observation_key(row): row for row in incoming}
    with history.transaction() as journal:
        for old in journal['observations']:
            key = observation_key(old)
            row = pending.get(key)
            if row is None or instant(old['observed_at']) != instant(row['observed_at']):
                continue
            if dict(old, observed_at=row['observed_at']) != row:
                raise ValueError('conflicting aggregate for the same capture, reconcile upstream')
            del pending[key]  # Replay of an existing receipt, possibly with another offset.
        journal['observations'].extend(pending.values())


def run(growth, mode, offline=False, observation_file=None, run_date=None):
    started = time.monotonic()
    today = dt.datetime.now(LONDON).date()
    day = dt.date.fromisoformat(run_date) if run_date else today
    if day != today:
        raise ValueError('operational runs use today in Europe/London; historical windows belong in observations')
    state = growth.load_state() if offline else growth.sync(quiet=True)
    if not state or not state.get('rules_ok'):
        raise ValueError('no verified source sync; run stops before producing a pack')
    age = dt.datetime.now(dt.timezone.utc) - instant(state['synced_at'])
    if age < dt.timedelta(minutes=-5) or age > dt.timedelta(hours=26):
        raise ValueError('source sync is stale or future-dated; refresh it before running')
    history = History(Path(growth.LOCAL) / 'engine')
    if observation_file:
        import_observations(history, observation_file)
    rows = history.read()['observations']
    end = today - dt.timedelta(days=1)
    start = end - dt.timedelta(days=6) if mode == 'weekly' else end
    measures = scorecard(rows, start.isoformat(), end.isoformat())
    # Morning activity is daily. Its acquisition constraint still needs the
    # exact rolling week, including on days when no weekly export matches.
    week = measures if mode == 'weekly' else scorecard(rows, (end - dt.timedelta(days=6)).isoformat(), end.isoformat())
    rail = state.get('rail')
    gate = growth.push_gate(rail, state, today=today)
    source = 'full-time ' + state['sha'][:10] + ', read ' + state['synced_at']
    items = [{'item_id': 'fulltime-' + key, 'platform': 'other', 'why': key,
              'text': text, 'estimated_minutes': 5} for key, text in constraints(gate, week, state)]
    capture = now()
    run_key = f'fulltime:{today}:{mode}'
    usage = {'marketing_cash_gbp': 0, 'model_calls': 0, 'audio_generation_calls': 0,
             'model_spend_usd': 0, 'agent_spend_usd': None, 'hosting_spend_usd': None,
             'elapsed_seconds': round(time.monotonic() - started, 3)}
    raw_metrics = [row for row in rows if row['window_start'] == start.isoformat() and row['window_end'] == end.isoformat()]
    pack = {'schema_version': 2, 'policy_version': policy.VERSION, 'venture': 'fulltime',
            'pack_date': today.isoformat(), 'kind': 'report' if mode == 'weekly' else 'daily',
            'fulltime_sha': state['sha'], 'headline': 'Full Time: ' + ('OPEN' if gate['open'] else 'HOLD')
            + '; complete the current constraint before expanding acquisition',
            'items': items, 'source': source, 'run_id': run_key, 'metrics': raw_metrics}
    errors = growth.check_pack(pack, state)
    if errors:
        raise ValueError('generated pack failed validation: ' + '; '.join(errors))
    with contextlib.redirect_stdout(io.StringIO()):
        receipt = growth.store_pack(pack)
    week_start = today - dt.timedelta(days=today.weekday())
    native_review = {'product_slug': 'full-time', 'week_start': week_start.isoformat(),
                     'findings': {'headline': pack['headline'], 'source': source,
                                  'rail': gate['why'],
                                  'measurement': ('First finishes from fan shares are '
                                                  f'{week["attributed_new_completers"]["status"]}. '
                                                  f'Seven-day retention is {week["return_rate_7d"]["status"]}.'),
                                  'delivery': 'Packs stay local; the run report reaches Control Center only through growth.py cc.'},
                     'kill_list': ['Keep personal social accounts and cold email excluded; a paid test waits on D5 and D7.'],
                     'double_down': [item['text'] for item in items]}
    run_digest = fingerprint({'source_sha': state['sha'], 'rail': rail,
                              'observations': rows, 'policy': policy.VERSION})
    previous = history.read()['runs'].get(run_key)
    result = {'schema_version': 1, 'run_id': run_key, 'mode': mode, 'date': today.isoformat(),
              'source_sha': state['sha'], 'source_observed_at': state['synced_at'],
              'window': {'start': start.isoformat(), 'end': end.isoformat(), 'timezone': 'Europe/London'},
              'gate': gate, 'rail': rail, 'scorecard': measures, 'actions': items,
              'usage': usage, 'pack_receipt': receipt, 'native_weekly_review': native_review,
              'reporting_delivery': 'pending_handoff', 'input_digest': run_digest,
              'changed_since_same_run': not previous or previous['input_digest'] != run_digest,
              'finished_at': capture, 'offline': offline}
    with history.transaction() as journal:
        attempts = journal['runs'].get(run_key, {}).get('attempts', 0)
        journal['runs'][run_key] = {**result, 'attempts': attempts + 1}
    path = Path(growth.LOCAL) / 'runs' / (str(today) + '-' + mode + '.json')
    atomic_json(path, result)
    atomic_json(Path(growth.LOCAL) / 'outbox' / (str(today) + '-' + mode + '-review.json'), native_review)
    return {'run_id': run_key, 'gate': 'OPEN' if gate['open'] else 'HOLD',
            'actions': len(items), 'report': str(path), 'delivery': 'pending_handoff',
            'marketing_cash_gbp': 0, 'model_calls': 0,
            'changed_since_same_run': result['changed_since_same_run']}
