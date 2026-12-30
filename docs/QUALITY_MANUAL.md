# Quality manual

**What this repository makes.** Match-week posts that bring football fans to Full Time's AI Pundit shows, and the count of how many came because a fan shared one. It drafts; Krish posts by hand.

**What 11 out of 10 means.** One clip is cut from each of four published editions and mixed with four clips from real football accounts. Five fans say which one they would send to a named friend. Ours are chosen at least as often, and Krish gives a no-edit "post it" on three different matches. His three verdicts are ruling 7 in [AGENTS.md](../AGENTS.md). The fan test is this manual's proposal and has never been run.

**Where it stands, 26 December 2026.** Nothing here reaches a fan. Krish has held the engine since 29 October (`activation.json`). No post, no count and no verdict on a clip is recorded. The newest published show covers 19 October. No pack could pass from 23 to 26 December, because a rule in full-time had changed; its new words have now been read here.

## How to use this

1. Read "Held" in [AGENTS.md](../AGENTS.md). While full-time has no new show and no share count, the work that moves the number is there. Raise a part here only when that work is waiting on somebody else, or Krish asks.
2. Pick one part and read its entry, then the owner it links to. The owner holds the rule; this page points.
3. Follow [The loop](#the-loop). Change one thing.
4. Prove it with the named check and the named judge.
5. Write the reading into **Last result** with its date and evidence. If something got through, add it to `invariants/registry.json` and to the table below.

## The parts

All of these are built and run in tests. Only the reading of full-time runs live today.

### Take clips

- **Bar.** One AI Pundit's exact words from a published show, 45 seconds at most, in the look Krish approved. Ready means three no-edit "post it" verdicts on three matches, every check in `formats/take_clip/recipe.json` passed, cost and minutes measured (ruling 7, 27 October).
- **Good.** The look: The Switch, revision 3, "yes, approve the Full Time social board with the new logo" (Krish, 27 December; `brand/social-kit/LOCK.json`). There is no approved clip to copy.
- **Bad.** No take clip has been judged. The nearest is the Arsenal match ad, rejected by 27 October for "artificial faces, lip sync, excessive smiles and weak banter" ([handover](../HANDOVER-2026-10-27-CREATIVES.md)). A take clip has no faces to get wrong: it uses the published audio and the kit's artwork.
- **Check.** Blocks the merge: `python3 -m unittest discover -s tests -v` runs `tests/test_social_kit.py` and `tests/test_assets.py`. They fail if a locked kit file changes, a quote is not exact or a rendered clip is the wrong size. They use made-up shows. They do not check that captions keep time, or that anyone would send the clip.
- **Judge.** A fresh session that made nothing scores it against [COPY.md](../COPY.md). Krish's verdict is the only one that counts.
- **Last result.** Never measured. No verdict is recorded in this repository; the ledger is private, so read `python3 growth.py formats readiness --format take_clip` on Krish's machine.
- **Raise it.** Make one clip from each published edition (three are listed since 30 December) ("Proof zero" in [the runbook](RUNBOOK-MATCHDAY.md)). It costs no generation. Then light each caption word as it is spoken ([OPEN.md](OPEN.md), "Caption timing and motion").
- **Stop when.** Three clean verdicts on three matches under one lock. A clip that needs a second round of fixes is dropped for another take.

### Sound

- **Bar.** A person has heard the whole source edition and passed it. The Reporter's audition B is the reference for pace and opinion (Krish, 22 October; [the standard](LISTENING-STANDARD.md)). A caption cannot rescue dull audio.
- **Good.** The Reporter's audition B. It is not in this repository; the standard names it.
- **Bad.** By 27 October the Liverpool match ad's earlier mixes were "too dark, too late, too quiet or too loud" ([handover](../HANDOVER-2026-10-27-CREATIVES.md)).
- **Check.** Blocks the merge: `python3 -m unittest discover -s tests -v` runs `tests/test_listening.py`. It proves the engine refuses a pack that claims a listening verdict with no record, with only an excerpt heard, from a model, or with a hold still open (`engine/listening.py`). It cannot tell whether the person really listened. Nothing measures how loud or how late a mix is.
- **Judge.** A person with headphones, before the clip goes to Krish. Never a model, never the session that cut the clip.
- **Last result.** Never measured. No listening record exists in this repository; records are private, on Krish's machine.
- **Raise it.** Hear the three published editions whole and record what was said, using the example in the standard. Then set a tested range for the ad mix's entry time and level (registry R46).
- **Stop when.** The listener passes it with no open hold. If the edition itself is dull, choose another edition; do not process the audio.

### Words

- **Bar.** 38 of 48 on [COPY.md](../COPY.md)'s rubric, with Ethics and Action at 4 each. The line is one a fan would send to one named mate.
- **Good.** The kit's mate lines, approved 27 October. The Reporter's reads "Send to your mate who wants the facts before the arguments." (`brand/social-kit/spec.md`).
- **Bad.** 22 December: "The podcast launches in January" passed the launch rule for part of the day (31e3cb0). No launch date is set, so it is a promise nobody made. ff5a0bd refuses it.
- **Check.** Blocks the merge: `python3 -m unittest discover -s tests -v` runs `tests/test_launch_copy.py` and `tests/test_pack.py`; `python3 growth.py --self-test` runs the copy rules on known bad lines. They catch a launch date, a false score and a banned word. They cannot tell a dull line from a good one, and "Something new arrives in January" still passes.
- **Judge.** A fresh session with `crew/take_writer/lens.md`, which did not write the line. Then Krish, item by item.
- **Last result.** 22 December: of 3,125 launch lines the first rule refused, the second let 2,600 through and the third none ([CHANGES.md](../CHANGES.md) and [NOW.md](../NOW.md)). No real caption has a recorded score.
- **Raise it.** Score one real caption for each of the four editions and keep the score with the clip. Then add every line Krish edits to `tests/test_launch_copy.py` or the rule it broke.
- **Stop when.** It scores 38 or more and Krish leaves the words alone.

### The matchday pack

- **Bar.** Each item carries the exact words, the tracked link and the fingerprint of the file, and its show is still published. A live pack needs a show for yesterday in London. Nothing counts toward ready unless Krish decided it.
- **Good.** The three-match run in `tests/test_integration_v2.py`, made of invented shows. No real pack is recorded in this repository.
- **Bad.** Until 22 December a fresh sync could turn a match from the archive into a live request (20c6e67).
- **Check.** Blocks the merge: `python3 -m unittest discover -s tests -v` runs `tests/test_pack.py`, `tests/test_share_readiness.py`, `tests/test_integration_v2.py` and `tests/test_release_day.py`. They do not cover the spend approval or the realism proof on a match ad: a session can still type either as passed.
- **Judge.** Krish, on one list, with post, change or bin for each item. He did not make it.
- **Last result.** Never measured with Krish. 26 December: in tests, a released report carries the plan and then the pack, and a held one carries nothing (`tests/test_release_day.py`). No real pack has been asked.
- **Raise it.** Take the four proof clips through `python3 growth.py pack propose` on Krish's machine. Then make `realism_proof` need a record, the way `engine/listening.py` does for sound.
- **Stop when.** He answers a pack inside his twenty minutes a day. After that, send fewer items.

### The link a fan shares

- **Bar.** The link opens the exact show, keeps its tags to the last page, and the preview shows that AI Pundit and that match.
- **Good.** 15 November: on the Tottenham v Coventry show every tag survived the redirect ([the review](CLAUDE-ADS.md)).
- **Bad.** The same reading: the preview was the site's general card, so a fan's friend could not see which show was sent.
- **Check.** Run by hand: `python3 growth.py links audit` with a link or a pack. It reads the live site and changes nothing. `tests/test_links.py` proves the audit itself on stand-in pages.
- **Judge.** A second person opening the link on another phone. They did not send it.
- **Last result.** 26 December: all four published shows pass, tags and preview, one AI Pundit's link each. Full-time made the change (pull request 162). Nobody has opened the links on a second phone.
- **Raise it.** A second person opens each link on another phone and says which show it is.
- **Stop when.** All four pass. Audit again only when the site's pages change.

### The share count

- **Bar.** One weekly total from full-time for exactly Monday to Sunday in London, with its source. Missing is never zero, and website visits are never listeners ([MEASUREMENT.md](../MEASUREMENT.md)).
- **Good.** `examples/attribution-export.example.json`, which is made up.
- **Bad.** The 14 December checkpoint of 225 passed with no reading ([NOW.md](../NOW.md)).
- **Check.** Blocks the merge: `python3 -m unittest discover -s tests -v` runs `tests/test_attribution.py`, `tests/test_share_readiness.py` and `tests/test_forecast.py`. They prove the reader. They cannot prove full-time counts the right people.
- **Judge.** Full-time's own direct count for the same week. The two must agree before the number is used.
- **Last result.** Unknown against 310 for the week of 21 December. 26 December: `python3 growth.py forecast` answers "unknown" for every step still ahead, because no count has been supplied.
- **Raise it.** Full-time has built the token, the seven-day join and the weekly export, switched off. Today has had a share button since 30 December. It still needs a lawyer's answer on the consent wording, and a time limit on what it stores ([OPEN.md](OPEN.md)). Nothing in this repository can raise the number before that.
- **Stop when.** Two closed weeks agree with full-time's count, even if both are zero.

### The reading of full-time

- **Bar.** Every claim here matches full-time today. When a rule there changes, everything stops until somebody reads the new words.
- **Good.** 23 December: the `commercialState` section of full-time's product state changed and the next reading said STOP (e7348d0).
- **Bad.** 22 December: a sweep of the repository called every copied rule current while two had changed ([NOW.md](../NOW.md)).
- **Check.** Run by hand: `python3 growth.py doctor` says whether the rules match. `.github/workflows/sync.yml`, scheduled hourly and run about three times a day, goes red when they do not. Tests on a pull request prove the stop on made-up text; they do not go red because the live rules moved.
- **Judge.** A person who reads the changed section in full-time before the fingerprint moves. Moving it unread defeats the check.
- **Last result.** 26 December: `commercialState` read at full-time commit 8d50a83, and all eleven sections match again. Two lines had changed, and one of them asked for a new copy rule ([CHANGES.md](../CHANGES.md)). The STOP had stood for three days.
- **Raise it.** List the exact changed words in the STOP message, so the reader need not search. It took a clone of full-time and its history to find two lines.
- **Stop when.** The reading says no rule changed. A stop is the check working; never loosen it.

## The loop

- For a character, a voice, a joke or an advert: "Working cycle" in [creative-system/README.md](../creative-system/README.md).
- For a clip or a pack: [the matchday runbook](RUNBOOK-MATCHDAY.md), steps 1 to 10.
- For a test on fans once posts are live: `crew/what_works/card.md`.
- For a rule or a check: change it, break it on purpose to see it fail, then add it to `invariants/registry.json` and [the failure register](FAILURE-REGISTER.md).

## Focus on

1. A current show and a share count, both in full-time. Without them no clip can move the number ([the checkpoint](SHARE-READINESS.md)).
2. Three clean verdicts on take clips, the only format with a built renderer ([OPEN.md](OPEN.md)).
3. Krish's one verdict on the Liverpool advert, waiting since 27 October ([OPEN.md](OPEN.md)).

## Avoid

1. Another full video before a short proof that faces and lips look real. The Arsenal advert was rejected for both (registry R41, R47).
2. A builder written for one piece. The v6 and v8 mixes ran outside every gate (registry R50).
3. A rule that only knows the names on its list. The launch rule was written three times on 22 December (3fafc05, 31e3cb0, ff5a0bd).
4. Counting upkeep as progress. Up to 2d4971f, 123 of 203 commits that are not merges are readings of full-time or folded closeout notes; the last change to `engine/assets.py`, the clip renderer, was 15 November.
5. Taking a short audition as approval of a whole edition (Krish's ruling of 22 October, [the standard](LISTENING-STANDARD.md)).

## Misses that became checks

[The failure register](FAILURE-REGISTER.md) holds all of them. These are the ones that shaped the parts above.

| Date | What got through | The check that stops it now |
|---|---|---|
| 26 December 2026 | "We are aiming for February" and "The release target has moved to spring" passed the copy rules, though only Krish sets a target and none is set | `tests/test_launch_copy.py` |
| 24 December 2026 | A session could type "listening verdict: passed" and it counted; take clips did not ask for one at all | `tests/test_listening.py` |
| 24 December 2026 | A matchday pack asking only for a verdict passed while full-time's rules had changed; the older draft check already refused | `tests/test_pack.py` |
| 24 December 2026 | The failure register said 116 entries and 78 enforced when the registry held 119 and 81 | `tests/test_invariants.py` compares the counts |
| 22 December 2026 | A launch month in public copy, through a rule that knew only some names | `tests/test_launch_copy.py` |
| 22 December 2026 | An archive match could become a live request | `tests/test_share_readiness.py` |
| 15 November 2026 | A shared link previews the site, not the show | The audit finds it when run by hand; no check yet on a pull request, because the fix is in full-time |
| 27 October 2026 | Advert mixes too dark, too late, too quiet or too loud (R46) | no check yet |
| 27 October 2026 | Artificial faces and bad lip sync in a finished video (R47) | no check yet; a person sees it |
| 26 October 2026 | A new full video started only because a new session did (R41) | no check yet; `crew/motion_maker/card.md` tells the session to refuse |

## Open

- **Full-time:** a published show for yesterday, the share token and the weekly export. All of it waits on full-time sessions.
- **Krish:** release the hold; approve the two briefs in [OPEN.md](OPEN.md); one verdict on the Liverpool advert, about three minutes with headphones. The verdict and the approvals cost nothing. Releasing the hold lets the daily credits session, once switched back on, spend credits he has already paid for ([CREDITS-SESSION.md](CREDITS-SESSION.md)).
- **A session:** clips from the published editions, on Krish's machine.
- **Not built:** the renderers for the pundit row, the morning card and the match ad. The recipes exist in `formats`; nothing can make a finished file from them ([OPEN.md](OPEN.md)).
- **Not proven:** that a fan would send any of this to a friend. No fan has been asked.
- **Not proven:** that a listening record is true. The engine checks that it exists and covers the exact audio.
