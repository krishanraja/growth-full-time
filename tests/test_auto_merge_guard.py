"""Own-pull-requests-only auto-merge (Ruling, Krish, 2026-11-14, decision 1.11).

Runs the real jq rule .github/workflows/auto-merge.yml runs: only a ready pull
request of ours, at the commit whose checks passed, merges itself.
"""
import json
import os
import pathlib
import re
import subprocess
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
RULE = ROOT / '.github' / 'scripts' / 'auto-merge-pick.jq'
WORKFLOW = ROOT / '.github' / 'workflows' / 'auto-merge.yml'
SHA = 'a' * 40
OWNER = 'krishanraja'
OURS = {'number': 7, 'headRefOid': SHA, 'isDraft': False, 'isCrossRepository': False,
        'author': {'login': 'krishanraja'}, 'headRepositoryOwner': {'login': OWNER}, 'labels': []}


def pick(prs):
    out = subprocess.run(['jq', '-r', '--arg', 'sha', SHA, '--arg', 'owner', OWNER, '-f', str(RULE)],
                         input=json.dumps(prs), capture_output=True, text=True, check=True)
    return out.stdout.strip()


def but(**changes):
    return {**OURS, **changes}


def merge_step(*label_lists):
    """Run the workflow's own merge step, its real shell and jq, against a stand-in gh.

    Each argument is the label list one look at the pull request returns, in order; the last one repeats.
    """
    step = re.search(r'\n {8}run: \|\n((?: {10}[^\n]*\n|\n)+)', WORKFLOW.read_text(encoding='utf-8')).group(1)
    with tempfile.TemporaryDirectory() as tmp:
        tmp = pathlib.Path(tmp)
        (tmp / 'step.sh').write_text(re.sub(r'(?m)^ {10}', '', step), encoding='utf-8')
        for n, labels in enumerate(label_lists, 1):
            (tmp / f'prs{n}.json').write_text(json.dumps([but(labels=labels)]), encoding='utf-8')
        (tmp / 'runs.json').write_text(json.dumps({'workflow_runs': [
            {'name': 'check', 'workflow_id': 1, 'event': 'pull_request', 'run_number': 1,
             'status': 'completed', 'conclusion': 'success'}]}), encoding='utf-8')
        (tmp / 'gh').write_text(f"""#!/bin/sh
echo "$*" >> "{tmp}/calls"
case "$1 $2" in
  "pr list") n=$(grep -c '^pr list' "{tmp}/calls"); [ -f "{tmp}/prs$n.json" ] || n={len(label_lists)}; cat "{tmp}/prs$n.json" ;;
  "api "*) q=.; while [ $# -gt 0 ]; do [ "$1" = --jq ] && q=$2; shift; done; jq -r "$q" "{tmp}/runs.json" ;;
esac
""", encoding='utf-8')
        (tmp / 'gh').chmod(0o755)
        subprocess.run(['bash', '-e', str(tmp / 'step.sh')], cwd=ROOT, check=True, capture_output=True, text=True,
                       env={**os.environ, 'PATH': f"{tmp}{os.pathsep}{os.environ['PATH']}", 'GH_TOKEN': 'none',
                            'REPO': f'{OWNER}/repo', 'SHA': SHA, 'BRANCH': 'claude/x', 'OWNER': OWNER, 'CHECKS': 'check'})
        return 'pr merge 7 ' in (tmp / 'calls').read_text(encoding='utf-8')


class AutoMergeGuard(unittest.TestCase):
    def test_merges_our_own_ready_pull_request(self):
        self.assertEqual(pick([OURS]), '7')

    def test_merges_a_pull_request_the_actions_bot_opened(self):
        self.assertEqual(pick([but(author={'login': 'app/github-actions', 'is_bot': True})]), '7')

    def test_never_merges_a_fork(self):
        self.assertEqual(pick([but(isCrossRepository=True)]), '')
        self.assertEqual(pick([but(headRepositoryOwner={'login': 'stranger'})]), '')

    def test_never_merges_a_stranger(self):
        self.assertEqual(pick([but(author={'login': 'stranger'})]), '')
        self.assertEqual(pick([but(author=None)]), '')

    def test_leaves_drafts_and_other_commits_alone(self):
        self.assertEqual(pick([but(isDraft=True)]), '')
        self.assertEqual(pick([but(headRefOid='b' * 40)]), '')
        self.assertEqual(pick([]), '')

    def test_leaves_a_pull_request_labelled_keep_for_krish(self):
        for name in ('keep', 'Keep', 'KEEP'):
            self.assertEqual(pick([but(labels=[{'name': 'bug'}, {'name': name}])]), '', name)
        self.assertEqual(pick([but(labels=[{'name': 'bug'}, {'name': 'keep-warm'}])]), '7')

    def test_holds_when_the_label_list_was_never_asked_for(self):
        self.assertEqual(pick([{k: v for k, v in OURS.items() if k != 'labels'}]), '')
        self.assertEqual(pick([but(labels=None)]), '')
        self.assertIn('headRepositoryOwner,labels)', WORKFLOW.read_text(encoding='utf-8'))

    @unittest.skipIf(os.name == 'nt', 'the merge step runs on Linux')
    def test_the_merge_step_reads_the_label_and_looks_again_before_merging(self):
        self.assertTrue(merge_step([]))
        self.assertTrue(merge_step([{'name': 'bug'}]))
        self.assertFalse(merge_step([{'name': 'keep'}]))
        self.assertFalse(merge_step([], [{'name': 'Keep'}]), 'the label was added after the first look')

    def test_workflow_waits_on_this_repositorys_own_checks(self):
        wf = WORKFLOW.read_text(encoding='utf-8')
        self.assertIn('workflows: ["check"]', wf)
        self.assertRegex(wf, r'CHECKS: check\n')
        self.assertIn('workflow_run.head_repository.full_name == github.repository', wf)
        # Both copies of check may merge, so whichever finishes last always can (#62: a push run that did was skipped).
        self.assertIn("(github.event.workflow_run.event == 'pull_request' || github.event.workflow_run.event == 'push')", wf)
        self.assertIn('the last green one merges', wf)
        self.assertIn('-f .github/scripts/auto-merge-pick.jq', wf)
        self.assertIn('isCrossRepository,author,headRepositoryOwner', wf)


if __name__ == '__main__':
    unittest.main()
