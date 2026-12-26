---
repo: krishanraja/growth-full-time
product: Full Time growth engine
as_of: 2026-12-26
head: 0eff0fb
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

<!-- north-star-state {"week_of": "2026-12-21", "week_target": 310, "current": null, "current_as_of": "2026-12-21", "current_source": "Not measured: Full Time share links are not yet joined to new listens", "urgency": 4, "urgency_reason": "current number unmeasured"} --> **North Star number: U4, unmeasured.** New listeners this week who arrived through a fan's shared link or clip: unknown, against 310 this week, on the way to 1,250 by 25 January 2027. The 14 December checkpoint (225) passed with no reading. Five weeks are left and nothing counts it yet. The count is built in full-time and switched off (full-time pull request 163), and no page has a share button that carries the code. Once it runs, full-time exports one weekly aggregate, `attributed_new_completers` (exact fields in MEASUREMENT.md, "The North Star number").

**Held since October, with no new show to share.** Krish held the engine on 29 October 2026 (Ruling, Krish, 2026-10-29: Not ready means a held activation state). `activation.json` and Control Center both say held, so nothing wakes it, posts, spends or asks. Two things must happen before a release can move the number: Full Time publishes again, and a share can be counted.

- The open list, the measurement pages and the share brief now match full-time as of 26 December. The share count is built there and switched off, the reason full-time's match data is refused is known, and the preview of a shared link passes on all four published shows. The engine is still held. Model spend: $0. (2026-12-26)
- **The protocol copy is the final 1.62.0 text** (Control Center a8b8e849, bundle 3f32d6b8). This engine's code did not need to change: it reads all of Krish's answers in one call, which now returns up to 1,000 since the last read. The hold is unchanged. (2026-12-26)
- **The release steps now open with the one that decides whether Krish gets a plan.** The first run after release must be on Krish's machine with a weekly plan queued. MEASUREMENT.md also says that `sharing_listeners` counts devices, not people. (2026-12-26)
- **The protocol copy is 1.62.0, and a released report can carry the forecast beside the North Star number.** With nothing measured it says "unknown", and a `reading_stale` hold says no total was ever read. A held report still carries one NOT_READY hold and neither new part. (2026-12-26)
- **The two watches are built and have nothing to read yet.** `python3 growth.py audience arguments` lists what fans are arguing about, and the week's fixtures are ranked by it after the derbies. `python3 growth.py audience rivals` says which rival posts travelled at twice that show's usual or more. Both read files saved by hand; neither reads the network, posts or asks. (2026-12-26)
- **The weekly forecast is built and answers "unknown" for every step, because no weekly count has been supplied.** `python3 growth.py forecast` works out the shares, and the listeners who share, that each step of the ladder still ahead needs. A released weekly report carries its next step; a held one does not. (2026-12-26)
- **On release day the weekly plan and the matchday pack can reach Krish's list.** A released workspace report now carries the queued plan first and then the packs, proved only against the local stand-in. A held report still carries no proposals and one NOT_READY hold. (2026-12-26)
- **Packs can pass the rules check again.** The words that changed in full-time on 22 December were read at commit 8d50a83. There is no public release date and only Krish sets a new target, so copy that names a release target is now refused. The engine stays held, so nothing goes out. (2026-12-26)
- **The held loop works.** A hand-started run on 14 November reached Control Center as `held`, with one NOT_READY hold and no proposals. No workspace run has ever reached it.
- **The engine side is built and tested:** specs, gates, format locks, the take_clip renderer, attribution's reader, the insight and revenue desks, and humour and divergent checks that stay dormant until Control Center serves them. Render steps for the other three formats are not built (`docs/OPEN.md`).

## What changed recently

- 2026-12-26 The fingerprints of two sections of full-time's `docs/22-vision-and-beta.md` moved after they were read. The release bar did not change, and no copy rule or ruling changed.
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

## What is next and what is waiting on Krish

- Next (2026-12-26): Full-time gets a show out again. Krish decides on the API-Football plan, a full-time session checks one match day, and Krish approves one run of its `daily-ingest.yml`. The proof is a show dated after 19 October in this repository's next reading of full-time.
- Waiting on full-time, behind the next show: switch the share count on. It is built and off. It first needs a lawyer's answer on the consent wording, a time limit and a way to delete the stored rows, Krish's yes to the live database change, and a share button that carries the code (full-time `docs/29-share-count.md`). Clears when the first weekly export gives a number, even zero.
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
