"""The recorded human listening verdict (docs/LISTENING-STANDARD.md).

A person listens to the whole source edition before a clip cut from it goes to Krish. The
verdict is one private record per audio file, local/listening/<audio SHA-256>.json, so it
binds to the exact bytes heard and covers every clip cut from them. The pre-live check
listening_verdict passes only when every source audio of a pack item has a clean record:
a session cannot type it as passed (engine/gates.py, prepare). A record says who listened;
it cannot prove they did. Nothing here plays, sends, posts or spends."""
import datetime as dt
import json
from pathlib import Path
import re

from .assets import render_receipt

CHECK = 'listening_verdict'
FOLDER = 'listening'
FIELDS = ('schema_version', 'audio_sha256', 'edition', 'listener', 'heard', 'heard_on', 'verdict', 'words', 'holds')
LISTENERS = ('owner', 'person')          # a model or a technical check never counts
SHA = re.compile(r'[0-9a-f]{64}')


def errors(record, audio_sha256):
    """Every reason one record does not pass this audio. Empty means a person heard all of it and passed it."""
    if not isinstance(record, dict) or set(record) != set(FIELDS):
        return ['a listening record must have exactly ' + ', '.join(FIELDS)]
    out = []
    if record['schema_version'] != 1:
        out.append('schema_version must be 1')
    if record['audio_sha256'] != audio_sha256:
        out.append('the record is for other audio')
    if record['listener'] not in LISTENERS:
        out.append('listener must be owner or person; a model or a technical check never counts')
    if record['heard'] != 'whole':
        out.append('heard must be whole; an audition or an excerpt does not pass an edition')
    if record['verdict'] != 'pass':
        out.append('the listener did not pass it')
    if record['holds'] != []:
        out.append('it still has an open hold')
    for key in ('edition', 'words'):
        if not isinstance(record[key], str) or not record[key].strip():
            out.append(f'{key} must say something')
    try:
        dt.date.fromisoformat(record['heard_on'])
    except (TypeError, ValueError):
        out.append('heard_on must be a date, YYYY-MM-DD')
    return out


def sources(local, item):
    """The SHA-256 of each audio file a person must have heard: the whole editions the item's
    own render receipt says it was cut from. A match ad is cut from no edition, so there it is
    the finished ad itself. Empty when any of them is unknown."""
    if item.get('format_id') == 'match_ad':
        found = [m.get('sha256') for m in item.get('media') or []
                 if isinstance(m, dict) and m.get('kind') in ('video', 'audio')]
    else:
        receipt = render_receipt(local, item.get('creative_id'), item.get('media')) or {}
        found = [s.get('audio_sha256') if isinstance(s, dict) else None for s in receipt.get('segments') or []]
    if not all(isinstance(s, str) and SHA.fullmatch(s) for s in found):
        return []
    return sorted(set(found))


def missing(local, item):
    """Why the listening check has not passed for one pack item. Empty means it has."""
    heard = sources(local, item)
    if not heard:
        return ['no render receipt says which audio it was cut from, so no listening record can cover it']
    out = []
    for sha in heard:
        path = Path(local) / FOLDER / (sha + '.json')
        try:
            record = json.loads(path.read_text(encoding='utf-8'))
        except FileNotFoundError:
            out.append(f'nobody has recorded listening to audio {sha[:12]} (docs/LISTENING-STANDARD.md)')
            continue
        except (OSError, ValueError) as error:
            out.append(f'the listening record for audio {sha[:12]} cannot be read ({type(error).__name__})')
            continue
        out += [f'audio {sha[:12]}: {why}' for why in errors(record, sha)]
    return out


def checks(local, item):
    """{'listening_verdict': True} when every source has a clean record, else {}."""
    return {} if missing(local, item) else {CHECK: True}
