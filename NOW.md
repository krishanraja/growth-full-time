---
repo: krishanraja/growth-full-time
product: Full Time growth engine
as_of: 2026-12-26
head: 0c8e61e
lifecycle: building
production_url: none
state_doc: README.md
history_log: docs/history/LOG.md
truth_files: [docs/NORTH_STAR.md]
authority_order: [docs/NORTH_STAR.md, README.md]
steward: https://github.com/krishanraja/ai-harness/blob/main/docs/steward/RUNBOOK.md
---

# Full Time growth engine: where it is right now

## What it is

Full Time's growth engine: it drafts the moves that bring football fans to Full Time, and nothing it makes sends or posts on its own.

## Who it is for and why it matters for Mindmake

Football fans who become Full Time's returning listeners. It proves Mindmake can grow a product with drafted, approved moves at close to no cost.

## Where it is right now (as of 2026-12-26)

<!-- north-star-state {"week_of": "2026-12-21", "week_target": 310, "current": null, "current_as_of": "2026-12-21", "current_source": "Not measured: Full Time share links are not yet joined to new listens", "urgency": 4, "urgency_reason": "current number unmeasured"} --> **North Star number: U4, unmeasured.** New listeners this week who arrived through a fan's shared link or clip: unknown, against 310 this week, on the way to 1,250 by 25 January 2027. The 14 December checkpoint (225) passed with no reading. Five weeks are left and nothing counts it yet: full-time must first export one weekly aggregate, `attributed_new_completers` (exact fields in MEASUREMENT.md, "The North Star number").

**Held since October, with no new show to share.** Krish held the engine on 29 October 2026 (Ruling, Krish, 2026-10-29: Not ready means a held activation state). `activation.json` and Control Center both say held, so nothing wakes it, posts, spends or asks. Two things must happen before a release can move the number: Full Time publishes again, and a share can be counted.

- **The two watches are built and have nothing to read yet.** `python3 growth.py audience arguments` lists what fans are arguing about, and the week's fixtures are ranked by it after the derbies. `python3 growth.py audience rivals` says which rival posts travelled at twice that show's usual or more. Both read files saved by hand; neither reads the network, posts or asks. (2026-12-26)
- **The weekly forecast is built and answers "unknown" for every step, because no weekly count has been supplied.** `python3 growth.py forecast` works out the shares, and the listeners who share, that each step of the ladder still ahead needs. A released weekly report carries its next step; a held one does not. (2026-12-26)
- **On release day the weekly plan and the matchday pack can reach Krish's list.** A released workspace report now carries the queued plan first and then the packs, proved only against the local stand-in. A held report still carries no proposals and one NOT_READY hold. (2026-12-26)
- **Packs can pass the rules check again.** The words that changed in full-time on 22 December were read at commit 8d50a83. There is no public release date and only Krish sets a new target, so copy that names a release target is now refused. The engine stays held, so nothing goes out. (2026-12-26)
- The two lines in the North Star file that say which of Krish's goals this project helps, and what the project is for, are now plain sentences that make sense to someone who has never seen it. The North Star, its number, target and date are unchanged. (2026-12-25)
- The North Star file now names the goal of Krish's that this repository serves, and says in one line what the repository is there to do. Its North Star, number, target and date are unchanged. (2026-12-25)
- **There is one page for making any part better, and two checks that could not fail now can.** `docs/QUALITY_MANUAL.md` gives each part's bar, check, judge and last reading, and is checked on every pull request. A clip counts toward ready only with a recorded human listening verdict; before, a session could type it. A matchday pack is refused while Full Time's rules have changed unread, which has been so since the reading of 23 December, 23:10 UTC (`state/FULLTIME-NOW.md`, STOP). Nobody has read those new words here yet. The engine stays held. (2026-12-24)
- The humour reads no longer lose a sound reading to how the reply cites a supplied fact. The pinned engine threw a whole reading away when the reply named the fact as `provided_facts[0]`, or put a target or an extra label where only one value fits: three of eight real replies saved from another caller. The pin is now f23129a, which keeps all eight and still refuses a fact that was not supplied or a quote that is not in the text. Not yet proven on a live read here. (2026-12-22)
- **The held loop works.** A hand-started run on 14 November reached Control Center as `held`, with one NOT_READY hold and no proposals. No workspace run has ever reached it.
- **The engine side is built and tested:** specs, gates, format locks, the take_clip renderer, attribution's reader, the insight and revenue desks, and humour and divergent checks that stay dormant until Control Center serves them. Render steps for the other three formats are not built (`docs/OPEN.md`).

## What changed recently

- 2026-12-26 The `row` render step (F5a) was left, because it assumes two AI Pundits on one match and Krish is still deciding what the show should be.
- 2026-12-26 The first released report asks for a plan only if one was queued and the run is on Krish's machine, because the runner Control Center wakes cannot see the private queue. `docs/GET-GOING.md`, "Before release", now says so. No ruling changed.
- 2026-12-26 Two lines of full-time's `commercialState` changed on 22 December and stopped every pack from 23 December. Krish chose "Readiness behind the holds." for this engine's part of the growth plan; its five rows are in `docs/GET-GOING.md`. No ruling changed.
- 2026-12-24 The failure register said 116 entries and 78 enforced while the registry held 119 and 81; a test now compares them. The public locks of `take_clip` and `row` changed because both now name the listening check; no verdict is recorded here under the old ones. No ruling changed.
- 2026-12-22 A fresh sync can no longer turn an archive match into a live proposal. Proof and live approvals have separate digests. A stale fan-share count stays in history and is null in the decision report. No ruling changed.
- 2026-12-22 The rule from #62 only knew a short list of names for Full Time, so a launch by "our new app", "the shows" or "Full Time by Mindmaker" passed. On 3,125 launch lines the first rule refused, #62 let 2,600 through and this one lets none through. Softer wordings with an unknown subject and no launch word ("Something new arrives in January") are still not read.
- 2026-12-22 The first version of the rule, written earlier the same day, refused any launch beside a season or year, and missed "launch on 3 February", "launches January 2027", "arrive in January" and "opens to all fans in spring". The line that said every other month and year was refused was not yet true. A pull request whose push check finishes last now merges itself too; before, it sat green and unmerged.
- 2026-12-22 The sync with full-time failed at 01:33 UTC because two rules sections there had new words. The bar and the "do not claim" list did not change; only the date did. The earlier sweep of the same day missed this and called every copied part current, which a Control Center release then made untrue.
- 2026-12-22 Repository sweep: the reading of full-time retries its push when main moves, and is described as about three times a day, not hourly. Links, configuration and both task prompts carry the name growth-full-time; the engine id stays growth-fulltime. The two hosted tasks keep the old prompts until Krish pastes the new ones.
- 2026-12-21 Documentation sweep: the North Star line moved from the week of 9 November to this week, the README opens with the outcome and the hold, and every open item names whose move it is. The protocol copy's real version (1.38.0, not 1.22.0) is recorded.
- 2026-12-19 The repository was renamed from growth-fulltime; scripts/ga4-github-setup.sh still limited Google's trust to the old name, and because the workflow's Analytics step may fail without stopping the loop, that read would have failed silently.
- 2026-12-09 engine/records.py (History.transaction retries on a Windows access-denied error from the lock folder).

## What is next and what is waiting on Krish

- Next (2026-12-26): Krish decides the show format; then F5a is built or dropped. Product publishes a show for the previous London day and exports the first weekly totals.
- Waiting on Krish, not yet filed (a held engine files no asks), open on 2026-12-21: approve `briefs/2026-10-27-share-attribution.md`. A full-time session can then build the count. Clears when the first weekly export gives a number, even zero.
- Waiting on Krish, open on 2026-12-21, not yet filed: release the hold in `activation.json` and Control Center. The engine's own hold names what makes it ready: four of six AI Pundits on a match, the release decision, D7 consent, attribution, the workspace and D1. Clears when a daily report arrives as live instead of held.
- Waiting on Krish, open on 2026-12-21, not yet filed: approve `briefs/2026-10-27-decision-log-rulings.md`, so D1 and ORGANIC come into force. Clears when full-time's `docs/12-roadmap.md` carries the heading.
- Waiting on Krish, open on 2026-12-21, not yet filed: one verdict on Liverpool v8 (three minutes, headphones; `HANDOVER-2026-10-27-CREATIVES.md`). Clears with one word: post, change or bin. The match ad needs three no-edit "post it" verdicts, and has none.
- North Star check (2026-12-26): recalibration proposed. The target remains 1,250 by 25 January 2027. With no current show and no share count, progress cannot be measured. Only Krish changes the target.

## Read next

- `docs/NORTH_STAR.md`: the North Star, its number and its weekly ladder.
- `README.md`: what this repository is and how it runs.
- `docs/GET-GOING.md`: the build, step by step, and which steps wait while held.
- `docs/CONTROL-CENTER-BRIEF.md`: how this engine reports to Control Center.
- `docs/history/LOG.md`: what this file used to say, verbatim.

## Do not trust

Do not treat a successful render, technical media pass or historical review-ready
receipt as current creative approval. Do not read the prior listener count as a
fresh attribution measurement, or an empty local reporting export as delivery.
Do not read the 7 proposals in Control Center's 29 October report as live
asks: they predate the hold, and a held engine's asks never reach his list.
`briefs/CONTROL-CENTRE-HANDOFF.md` was superseded on 18 October by
`docs/CONTROL-CENTER-BRIEF.md`, and `briefs/2026-10-22-media-credits.md` on 29
October by the prepaid credits ruling and `docs/CREDITS-SESSION.md`. The
creative next action in `HANDOVER-2026-10-26.md` was superseded on 27 October by
`HANDOVER-2026-10-27-CREATIVES.md`.
