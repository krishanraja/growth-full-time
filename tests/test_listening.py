"""A pack item cannot claim a listening verdict that no person recorded (registry R29, DOC07).
Synthetic files only; nothing is played and nothing reaches the network."""
import json
from pathlib import Path
import re
import shutil
import tempfile
import unittest

from engine import control_center, formats, gates, listening, pack
from tests.test_integration_v2 import EXPIRES, LOCK, all_checks, allowlist, heard, rail, take_on

ROOT = Path(__file__).resolve().parent.parent


class ListeningTests(unittest.TestCase):
    def setUp(self):
        self.local = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.local)
        self.item = take_on('drop-a', 1)

    def queue(self, day='2026-11-01', item=None, skip=()):
        item = item or self.item
        built = pack.build([item], f'fulltime:{day}:g2', day, rail(item['drop_id']), allowlist(), False)
        proposal = pack.proposal(built, EXPIRES)
        context = {item['creative_id']: {'unit_cost_gbp': 0.0, 'unit_minutes': 4, 'checks': all_checks(skip=skip)}}
        gates.prepare(self.local, 'g2', proposal, context, checked=True)
        return proposal

    def refused(self, words):
        with self.assertRaises(ValueError) as caught:
            self.queue()
        self.assertIn('listening_verdict is claimed', str(caught.exception))
        self.assertIn(words, str(caught.exception))
        self.assertEqual(gates.pending(self.local), [])

    def test_a_typed_pass_with_no_record_is_refused(self):
        heard(self.local, self.item).unlink()
        self.refused('nobody has recorded listening')

    def test_a_clip_with_no_render_receipt_is_refused(self):
        self.refused('no render receipt says which audio')

    def test_an_audition_a_model_a_hold_or_a_fail_never_passes(self):
        for change, words in (({'heard': 'excerpt'}, 'heard must be whole'),
                              ({'listener': 'model'}, 'never counts'),
                              ({'holds': ['The ending is flat.']}, 'open hold'),
                              ({'verdict': 'fail'}, 'did not pass it'),
                              ({'words': ' '}, 'words must say something'),
                              ({'heard_on': 'yesterday'}, 'must be a date'),
                              ({'audio_sha256': 'f' * 64}, 'other audio'),
                              ({'score': 11}, 'exactly')):
            with self.subTest(words=words):
                heard(self.local, self.item, **change)
                self.refused(words)

    def test_a_comparison_needs_both_editions_heard(self):
        path = heard(self.local, self.item)
        receipt = self.local / 'renders' / self.item['creative_id'] / 'abcd' / 'render.json'
        data = json.loads(receipt.read_text(encoding='utf-8'))
        data['segments'].append({'audio_sha256': 'e' * 64})
        receipt.write_text(json.dumps(data), encoding='utf-8')
        self.refused('nobody has recorded listening to audio ' + 'e' * 12)
        record = json.loads(path.read_text(encoding='utf-8'))
        (path.parent / ('e' * 64 + '.json')).write_text(json.dumps({**record, 'audio_sha256': 'e' * 64}), encoding='utf-8')
        self.queue()

    def test_a_match_ad_is_heard_as_the_finished_ad(self):
        ad = {'format_id': 'match_ad', 'creative_id': 'TT_CLASH_CLIP_C07_H01_V1_20261101',
              'media': [{'kind': 'video', 'sha256': 'c' * 64}]}
        self.assertEqual(listening.sources(self.local, ad), ['c' * 64])
        self.assertEqual(listening.checks(self.local, ad), {})

    def test_three_post_its_nobody_listened_behind_never_make_a_format_ready(self):
        for n, (day, drop) in enumerate((('2026-11-01', 'drop-a'), ('2026-11-02', 'drop-b'),
                                         ('2026-11-03', 'drop-c')), start=1):
            proposal = self.queue(day, take_on(drop, n), skip=('listening_verdict',))
            gates.settle(self.local, control_center.classify(
                [{'proposal_id': proposal['proposal_id'], 'decision': 'approved',
                  'payload_sha256': proposal['payload_sha256']}], gates.pending(self.local)))
        ledger = gates.verdicts(self.local)
        self.assertEqual([r['prelive_checks_missing'] for r in ledger], [['listening_verdict']] * 3)
        self.assertFalse(formats.readiness(ledger, 'take_clip', LOCK)['ready'])

    def test_every_format_with_a_voice_names_the_check(self):
        naming = [f for f, r in formats.load_registry().items() if listening.CHECK in r['prelive_checks']]
        self.assertEqual(sorted(naming), ['match_ad', 'row', 'take_clip'])

    def test_the_record_shown_in_the_standard_is_one_the_engine_accepts(self):
        text = (ROOT / 'docs' / 'LISTENING-STANDARD.md').read_text(encoding='utf-8')
        record = json.loads(re.search(r'```json\n(.*?)```', text, re.S).group(1))
        self.assertEqual(listening.errors(record, record['audio_sha256']), [])


if __name__ == '__main__':
    unittest.main()
