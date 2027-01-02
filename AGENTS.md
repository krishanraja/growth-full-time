# Full Time growth engine

<!-- north-star:start -->
## North Star: read it first, every session

This repository's North Star is [`docs/NORTH_STAR.md`](docs/NORTH_STAR.md): an ambition Krish set that is not reached yet.

- Read it before any work, every session.
- Before you start, say which part of it the task moves. If it moves nothing, say so first and let Krish decide.
- Prefer the work that moves it furthest, and close by noting what moved.
- Check the North Star number and its urgency (U1 to U5) on the first line under "Where it is right now" in `NOW.md`, and push at the intensity [the harness contract](https://github.com/krishanraja/ai-harness/blob/main/contract/north-star-metric.md) sets for that level. Update it whenever you can measure it; a number nobody measures is U4.
- Only Krish changes it.
<!-- north-star:end -->

**The outcome:** new listeners a week through a fan's shared link or clip (target and deadline: `docs/NORTH_STAR.md`; reading: `NOW.md`). Krish released the engine on 1 January 2027. The work that moves the number is still in full-time: publish a show again, then count a share. `NOW.md`, "What is next", names the step and its proof. Do not polish this engine while that step is open.

## "Get going"

When Krish says "Get going", or opens a session with no more specific task, follow `docs/GET-GOING.md`: do the next unticked step of its build to its checks, in one pull request, and tick it there. Keep that file current as the plan changes. Never ask him to paste a prompt or repeat a brief: everything needed is in this repository.

## Creative continuity

Reusable pundit identity and delivery are owned by `krishanraja/full-time`,
`src/lib/pundit/personality/` and `docs/25-personality-system.md`. Growth imports
an exact committed core with `growth.py standards import-product` and pins it in
its creative release. Keep ad-only exaggeration, sofa cast, interruptions and
visual rules here. Never update a product persona by adding a competing growth
prompt or silently following product `main`.

For character, fictional advert, voice, humour, storyboard or visual work, read
[`creative-system/README.md`](creative-system/README.md), run
`python3 growth.py standards startup`, then read the private
`local/creative-system/START-HERE.md` before drafting. Missing private data is a
restore requirement, not permission to restart from scratch. Use the pinned
release and selected character modules; record corrections without silently
promoting them into active rules. Technical media passes do not certify humour,
natural faces or lip sync. Respect component-scoped approvals and active creative
rejections. This offline standards command authorises no generation or go-live.


## Engine v2 (Rulings, Krish, 2026-10-27)

Krish approved [docs/ENGINE-V2.md](docs/ENGINE-V2.md) on 27 October 2026: "approved, do it all". It is the build plan; its phases are the steps in `docs/GET-GOING.md`. Its fifteen rulings carry the same numbers everywhere (this file, `docs/ENGINE.md`, the crew cards and the code), in his words where he gave them:

1. **Go now, per-take gate.** Organic brand posts may recruit pilot-beta testers before release. A post is eligible once the exact AI Pundit show it links to is published and its facts check; four of six applies only to whole-match posts. D7 consent must be closed first, in the product, with counsel's check. In `rulings.json` this is D1 (approved) and ORGANIC; both come into force when full-time's decision log carries their heading (a full-time handoff).
2. **"Reserve all, push three."** Krish creates Full Time handles on YouTube, TikTok, Instagram, Threads, X, Facebook and a WhatsApp Channel; the engine pushes daily on TikTok, Reels and Shorts from one vertical master, with derived cards elsewhere.
3. **Handcrafted posting.** Krish: "i will do it in Buffer, but not until the voices, scripts and the video/image ad creatives are ready to be replicated easily and reliably." The engine prepares exact packs and never posts, schedules or writes to Buffer. This replaces the go-live step of the Autonomy section below.
4. **Roles.** Claude plans, sets strategy and orchestrates; Codex does creative production and social media management, never touching the network, connectors or any account, and never certifying its own work.
5. **Four formats** carry the 11/10 bar: the remote-switch match ad, AI Pundit take clips, AI Pundit vs AI Pundit rows and match-morning cards.
6. **Production runs on Krish's machine**, where the private baseline and Codex live.
7. **A format is ready** after three no-edit "post it" verdicts on three different matches, each passing every pre-live check on a pinned lock with its unit cost and minutes measured, computed from his decisions, never written.
8. **What works is owned** by the What-Works Analyst; **measurement** by the Measurement Analyst, which includes Google Analytics 4 landings by creative ID ("make sure this is a part of your Measurement Specialist"), kept apart from listener numbers.
9. **A full brand kit is built in Canva** through Cowork on Krish's PC, from Full Time's brand library, the folder `Full Time/1 Brand kit (permanent)` in Drive; start at `00 START HERE.md`. Posts about a match keep the approved social kit (`brand/social-kit/`). `00_Brand-Assets` is retired, and the October prompt built from it (`briefs/2026-10-27-cowork-canva-brand-kit.md`) is not run. Neither brand folder is ever written to, moved or deleted.
10. **Everything the engine produces lives in Drive** in `Ventures/Full Time/Growth Build`, kept findable by the Librarian with no sprawl.
11. **Brand match ads may link to Today**, never claiming a show exists for their match, and only while Today has a live show.
12. **Each format goes live on its own readiness.**
13. **A social growth specialist, the Audience Builder,** works relentlessly on the Full Time brand profiles only ("Full Time brand profiles (Recommended)"): visibility and followers through every legitimate tactic, not necessarily by publishing.
14. **"Automate within platform rules."** Only official APIs, only actions each platform allows, and every action type needs his ruling first, recorded in `engagement-actions.json` and known in code. Follow or unfollow automation, mass liking, unsolicited DMs, follow-for-follow, engagement bait and bought followers stay banned in code.
15. **Google Analytics comes from Control Center** ("just get google analytics data from control center, much easier", superseding "Direct read-only API" the same day): its daily directive carries the week's landings once Control Center builds the read (`briefs/2026-10-27-control-center-measurement.md`). Krish sets nothing up; the direct readers in `docs/GA4-ACCESS.md` stay as unused fallbacks.

Later rulings the same day: the social kit "The Switch" is approved; revision 3 is the current one ("yes, approve the Full Time social board with the new logo", Krish, 27 December), pinned in `brand/social-kit/LOCK.json`; its "AI Pundit" disclosure is enough ("Ai pundit is fine").

### How the rulings run in code

- **Every brand take says whether it promotes a whole match.** Under ORGANIC a draft
  carries `"whole_match": true` or `false`. False passes the per-take gate (its exact
  show published, facts checked); true needs four of six. A draft without the flag
  is held for RAIL, and a bare `fulltime.fm` in public copy is refused as untracked:
  use `tracked()`.
- **Krish's actions and the engine's to-do** come from `python3 growth.py actions`
  and travel in every report. One-off setup steps live in
  `engine/config/owner-actions.json`; a `manual` one closes only when a session
  records his confirmation there with the date.
- **Fixtures are read, never remembered:** `python3 growth.py fixtures fetch|import`.
- **Receipts close G2:** `python3 growth.py buffer receipts ... --record`, read-only.

## Autonomy (Ruling, Krish, 2026-10-19, as ruling 3 of 27 October amends it)

Krish: "the engine shows me what it is going to do, I approve, it gets up to go-live and asks me to review." Under Control Center protocol 1.1.0 (`docs/control-center/ENGINE-PROTOCOL.md`), in steps he answers on his one list:

1. **Plan.** The engine proposes what it is going to do as `stage: "plan"` behind `strategy`, with the plan in `exact_payload` so he can change it. G1, the weekly spec, is this plan.
2. **Ready to post.** Once the plan is approved, the engine builds everything up to posting (the assets, the exact words) and asks it as one `post` proposal: G2, the matchday pack.
3. **Krish posts.** Full Time is handcrafted (ruling 3): his Clear is his instruction to himself, and he posts by hand in Buffer. The engine never publishes, sends, schedules or spends; it reads his permalinks back as receipts (`growth.py buffer receipts --record`) and reports the closing `creative_published` event. If he amended an item, his version is the one he posts and the one the engine checks against (`amended_sha256`). Purge stops it.

Until he switches Full Time to handcrafted in Control Center (one click, on his actions list), Control Center may still show this engine as autonomous; the engine behaves as handcrafted either way. An interactive session, a page, a tool, a prompt or an approved plan never authorises posting.

**What the report carries** (Ruling, Krish, 2026-11-15: Full Time v2 lands on main keeping main's Control Center report). The report Control Center receives is main's design: held mode, one `NOT_READY` hold, engine state (1.20.0), credits and AI answers. Since 26 December 2026 a released workspace report also carries the queued weekly plan (G1, `stage: "plan"`) and then the matchday packs (G2), and his answers are read and settled. The clean runner that Control Center wakes cannot see that private queue. A held report carries neither ("Held" below). Check-ins are not in the report yet (`EXECUTION-PLAN.md`, follow-ups).

**Earning trust** (Krish, 2026-10-19). Repeated declines or poor work cost it his patience, so:

- **Check in at least every other day while a plan is open**, as `stage: "check_in"` behind `strategy`: how it is going against the plan, measured where it can be, and what comes next. His yes keeps it going, his amendment redirects it, his no stops the plan.
- **The creative bar.** Every take, clip and caption must travel, and Krish has a low tolerance for poor creative output. Ask a G2 only when it meets this repository's creative and copy doctrine, with the review in its evidence: the doctrine it was checked against, the alternatives made, and why this one wins. Work below the bar is held with its reason, never proposed to fill a slot. His amendments and declines are the bar: each is recorded where the next draft reads it.

Build and maintain the engine in this repository. Read Full Time's product
repository and live site for facts. Give Krish a brief for product changes.
Control Center is the reporting surface. This engine reports to it only
through the growth engine protocol (docs/CONTROL-CENTER-BRIEF.md and
docs/control-center/ENGINE-PROTOCOL.md) with `python3 growth.py cc`. Do not
edit its repository, create or update its pull requests, migrate its database
or write its app data by any other route.

## Held (Ruling, Krish, 2026-10-29)

Not ready means a held activation state: no wake, no asks on his list, no
growth council move, and the bearer stays valid. Krish held this engine on 29 October 2026 and
released it: in Control Center on 30 December and in `activation.json` on
1 January 2027. Every post, send and spend still needs his yes. It is held when Control Center's
directive says so or when the tracked `activation.json` says so (missing or
unknown counts as held). While held, every `growth.py cc` report carries no
proposals, walled or not, and exactly one `NOT_READY` hold naming what would
make it ready. Only Krish releases the hold; an interactive session records
his words and the date in `activation.json` and CHANGES. Holding changes no
ruling: D1 is approved in `rulings.json` (ruling 1 of 27 October) but is not
in force until its full-time decision-log entry exists.

## Krish's instruction (protocol 1.20.0)

Ruling (Krish, 2026-11-11): every growth engine's priorities, obsessions, next
steps and outstanding items feed live across Control Centre, and Krish
instructs each engine with his next best action, which starts it. His words:
"make sure I can instruct each one with my next best action and have it get
going".

- Control Center's directive may carry `krish_instruction`. It comes first in
  the run's work, inside the walls. It is never an approval: anything at a wall
  still goes to him as a proposal, and nothing in "Autonomy" or the rules below
  widens.
- This repository is public. His words are never printed, logged, committed,
  put in a pull request or reported; only the instruction's id and a SHA-256
  digest appear. They live only in the ignored
  `local/control-center/instruction.json`.
- The morning job pulls it with `python3 growth.py cc instruction`, acts on it
  first, and records what it did with
  `python3 growth.py cc ack --state started|done|blocked --line "..."` in its
  own words. Each report acks it by id: received, then started or blocked, then
  done.
- While Control Center holds the engine it does not wake it, and the directive
  carries no instruction (`krish_instruction: null`); his instruction waits in
  Control Center (`queued_held`) and is carried and woken once when he releases
  it there. If one arrives while `activation.json` still says held, nothing runs
  on it: the report acks it received, then blocked ("Engine held"), until Krish
  releases `activation.json`.
- When the directive says `features.engine_state`, each report also carries
  the engine's priorities, obsessions and next steps (`engine/engine_state.py`),
  read from docs/NORTH_STAR.md, this file, docs/GET-GOING.md and NOW.md. They
  are never invented; a field with no source is left out.

## Insight desk (Ruling, Krish, 2026-11-24)

Krish ruled on 24 November 2026 that the insight desk is one ai-harness
skill with a thin adapter in each growth engine, all five wired now, and no
separate repository until its graduation trigger fires. The method lives in
ai-harness (`insight-desk`, read live with `get_skill` once admitted; until
then a local checkout's `candidates/insight-desk/`, and a failed read means no
sheet). Full Time's adapter is `config/insight-desk.json`:

- **Humour is a check through Control Center.** `python3 growth.py humour
  check` reads a caption through Control Center's humour route on this engine's
  bearer (`engine/humour.py`: at_person, needs_explaining, forced); it never
  writes or rewrites a joke, pundit voice stays with full-time and the creative
  system, and unavailable is never a pass.
- **Divergent runs through Control Center**, in `growth-fulltime:ideas` and
  `growth-fulltime:copy` (`engine/divergent.py`), dormant until capabilities
  serve `features.divergent`. The morning batch only scores its captions
  against the published ones and records what went out, with no model call.
  Paid moves run at will (`python3 growth.py divergent <op>`), refuse while
  held, and stay inside Control Center's daily caps; a cap answer is final.
- **The first sheet is a measurement idea.** While NOW.md says U4 with no
  reading, every idea on the sheet is a measurement idea.
- **Sheets live in `local/insight/`**, never committed. `engine/insight_sheet.py`
  checks one (the skill's `insight-sheet/1` rules plus this engine's).
- **The hook is G1.** `python3 growth.py spec propose <spec> --expires-at <iso>
  --insight <sheet>` checks the sheet against the adapter and NOW.md and names
  its lead in the plan's why and evidence. The spec, its digest and Krish's
  Clear are unchanged, and a measurement lead needs the spec to name
  `attributed_new_completers`. Without `--insight`, propose is as before. The
  signed week then reaches `crew/take_writer`.
- **Methods are checked against the skill only when it is at hand.** Set
  `INSIGHT_DESK_SKILL` to a checkout of the skill and the hook checks each
  idea's method against its `references/methods-by-category.md`; unset, a
  method is checked for its shape only, and the output says
  `methods_checked: false`. This repository keeps no copy of the list.
- **Held means local.** While the engine is held, no ask reaches his list.
  Approving an idea is plan approval only; it writes ideas, never copy, and
  never posts, sends, schedules or spends.

## Revenue desk (Ruling, Krish, 2026-11-24)

Krish ruled on 24 November 2026 to build the revenue desk as recommended:
one ai-harness method (`revenue-desk`, read with `get_skill` once admitted;
until then a local checkout's `skills/revenue-desk/`), run by
krishanraja/strategist, with a thin adapter here, `config/revenue-desk.json`.

- **Measure first.** No step here is counted and Full Time has no paid step,
  so the desk runs no money path rule, reach check or test card. Its one
  output is the reading plan for `attributed_new_completers` (MEASUREMENT.md,
  "The North Star number"): the export full-time owes, how it is imported and
  where it is scored.
- **Bands are assumptions**, unset until two counted weeks, and bind only
  after Krish's yes. `spend_authority` is none.
- **Held means local**, as for the insight desk. `tests/test_revenue_desk.py`
  and the self-test check that the adapter parses and its sources exist.

## Read before a job

1. Run `python3 growth.py sync` first; read this file and the newest-dated
   `HANDOVER-*.md` files (on 27 October there are two: ENGINE-V2 and CREATIVES).
2. Read `local/state/FULLTIME-NOW.md`. Read any changed canon before drafting.
   A STOP means the checker must be reconciled with product truth first.
3. Read `docs/ENGINE.md` (the map), `COPY.md` (before any drafting or review of
   copy) and, for a matchday, `docs/RUNBOOK-MATCHDAY.md`, then the job file.
   `PLAYBOOK.md`, `EXECUTION-PLAN.md` and `BROWSER.md` are background: where they
   disagree with the Engine v2 rulings above, the rulings win.
   Read `docs/QUALITY_MANUAL.md` before making any part better: its bar, its check
   and its last result.
   Read `docs/LISTENING-STANDARD.md` before selecting or reviewing audio. A technical audio pass is not a human listening verdict.
4. Run the requested job. Only `jobs/morning.md` and `jobs/weekly.md` are active.

## Owner instructions

Krish, 17 October 2026: "this cannot use my personal social media accounts
and no cold outbound email. This needs to be as low cost and close to free as
possible." These apply to held drafts too.
Krish, 17 October 2026: "you are not to do any actual work in control-center,
only pass me a brief once you have completed your work". Since 19 October this
engine reports through the protocol (below); there is still no implementation
work in Control Centre.

- Use Full Time's product and verified brand identities. Never inspect or use
  Krish's personal posts, followers, DMs, contacts or WhatsApp groups.
- WhatsApp copy is for voluntary sharing by listeners. Email requires an
  inbound request or explicit permission covering that message. Keep recipient
  details in their existing system, outside packs and this public repository.
- No cold press or creator pitches, paid creators, prizes, new SaaS or
  paid generation. Paid ads are not banned (Ruling, Krish, 2026-11-15: "Full
  Time does not ban paid ads"): a paid test waits on D5, which needs D7, and on
  RELEASE and the whole-match rail gate, and money moves only on his approval of
  that exact spend; the engine never spends it. Prepaid credits Krish has already paid for are not new
  money: once he releases the engine, its share may be spent by the daily
  session in docs/CREDITS-SESSION.md (Ruling, Krish, 2026-10-29), and nothing
  it makes goes out without its own approval. The active first public channel
  is branded YouTube, after release and channel decisions. Other brand
  channels are expansion options.
  Since 27 October (Krish, rulings 1 and 2 above): every Full Time handle is
  reserved and TikTok, Reels and Shorts are pushed daily once a format is ready,
  under the per-take gate. The Higgsfield and Runway credits already placed
  with Full Time are used only for match ads, inside an approved weekly
  `spend` proposal with its amount; scheduled runs stay generation-free.
- Target zero incremental marketing cash. Record known model/audio usage,
  hosting and agent costs separately; unknown costs stay null. Never run a paid
  production pipeline to diagnose a failure. Read stored verdicts first.
- Do not ask again for a reporting token: the existing GitHub Actions secret
  was verified. It does not grant permission to implement Control Centre.

Krish, 19 October 2026: "make each engine adopt its brief now". Every run
journals its attempt, pulls Control Center's directive, reports and reads his
decisions. His approval binds only the exact payload it was made on; under
ruling 3 he posts by hand, and nothing here sends, posts, spends or publishes. The bearer is
`CONTROL_CENTER_ENGINE_TOKEN` (an Actions secret) or the ignored file
`local/control-center/token`; never print, copy or commit it.

## The rules

1. Draft and analyse. Never send, post, upload, comment, like, follow, DM,
   subscribe, sign up, boost, buy, or change external accounts or settings.
   Posts are handcrafted (ruling 3): Krish publishes in Buffer and the engine
   only reads back his permalink.
   Human publication evidence can be recorded without performing the action.
2. Product truth comes from the synced full-time canon and the live site.
   Do not change full-time, PostHog, Vercel, Supabase or another product.
3. No promotion to a match below four published AI Pundits. Validate the
   exact drop and published AI Pundit in every show link. A held draft still
   needs a real destination and accurate facts. Since 27 October (ORGANIC, once
   in force): a single take may be promoted when the exact AI Pundit show it
   links to is published; the four-of-six rule stays for whole-match posts; a
   brand match ad links to Today, only when Today has a live show, and never
   claims a show exists for its match.
4. Public acquisition also needs the product's separate release decision,
   verified brand identity and channel rulings. D1 alone does not waive the
   release bar. Never mark a ruling approved from a plan or test.
   The one exception is ORGANIC (Krish, 2026-10-27): organic brand posts, per
   take, before release. It opens no paid, founder or excluded channel.
5. Full Time is a free pilot beta. No promises of daily or every-match shows,
   personalisation, predictions, prices or a guaranteed release date.
6. Reuse published audio, exact transcript quotations and Full Time's own
   artwork. No football footage, player likenesses, broadcaster/league marks,
   living-pundit imitation or betting framing. Disclose AI and synthetic voices (the
   kit's "AI Pundit" label does this: "Ai pundit is fine", Krish, 27 October 2026).
7. Follow UK English and product voice: AI Pundit, exactly; simple words; one
   call to action; no em dashes, filler or invented audience proof.
8. This repository is public. Keep credentials, listener identifiers, inbox
   contents and all private operational output under ignored `local/`. Reports
   contain aggregate observations and references, never individual people.
9. Missing, stale and measured zero differ. Keep source windows, query
   references and capture times. Never add daily or rolling unique counts.
   Actual same-match playback, not the switch-intent event, proves comparison.
10. Save private checkpoints before export. A local pack, successful GET or
    copied draft is never proof of dashboard delivery or publication.
    Delivery is an accepted protocol report whose read-back payload_sha256
    matches the one sent.
11. All implementation stays here. Product and Control Center changes are
    handoffs. The only Control Center writes are this engine's own protocol
    attempts and reports from `growth.py cc`: never packs, never another
    route, never a blind retry after a 409. Scheduled executions write ignored
    local/ files and those protocol calls. Changes to engine code, tracked
    briefs, instructions or schedules belong to an interactive implementation
    session.

## Commands and private history

`growth.py` handles sync, canon, rail, tracked links, pack checking and local
storage. `post` is a compatibility name for saving locally; it makes no remote
request. New operations are documented in README: `run`, `history`, `creative`,
`experiment`, `metrics`, `assets`, `export`, `cc`, the Control Center loop
(engine/control_center.py, the one transport; engine/reporting.py builds and
checks the report; engine/engine_state.py reads Krish's instruction and fills
the 1.20.0 state; engine/credits.py reads the credits share), `standards`
(the creative system) and `closeout` (engine/closeout.py). `cc instruction`
only reads the directive, and `cc ack` only writes the ignored ledger; neither
sends a report.

A draft uses an exact creative ID, account scope, source commit and all held
reasons in `holds`. Brand work without identity proof has CHANNEL; acquisition
before release has RELEASE; thin supply has RAIL; pending channel decisions
retain their ruling code. Excluded channels are refused even when held.

Private records are in `local/engine/history.json`, with validated immutable
backups. Pack and creative IDs survive reruns. Publication URLs and decisions
survive redrafting. A changed experiment needs a new ID. Restore corrupt history
from a validated backup; never silently reset it.

## Consolidated schedule (Europe/London)

| Job | Time | File | Ends with |
|---|---|---|---|
| Morning batch | Daily 06:15 | jobs/morning.md | python3 growth.py cc morning --require-existing-history |
| Weekly review | Monday 08:00 | jobs/weekly.md | python3 growth.py cc weekly --require-existing-history |

`automations.json` is the sole task manifest. Use one persistent project so
private history survives. Hosted tasks must verify the existing workspace
before running; never silently start a fresh ledger. No duplicate eight-job
setup. The GitHub source-sync workflow is infrastructure, not an agent
job; its commits are named `chore(heartbeat): sync full-time <sha>` so the
NOW.md audit and the closeout rule read them as automation. So is
`.github/workflows/control-center.yml`, which runs
`python3 growth.py cc dispatch` on a clean runner when Control Center wakes
the repository (about 06:10 London): the self-test, repository verification,
the public sources, the committed rulings and contracts. It cannot see private
history, so the objectives measured only in the workspace report as missing
with that reason. Control Center does not wake a held engine: its last wake
here was on 29 October 2026, a hand-started dispatch run proved the held report
live on 14 November 2026, and no workspace run has ever reached it. A morning HOLD run produces at most three
useful actions and no repeated bank of promotional copy. Krish's budget is
twenty minutes daily, thirty weekly.

## Verification and handoff

Run `python3 growth.py --self-test` and `python3 -m unittest discover -s tests -v`.
The checks cover policy exclusions, gates, missing data, mature cohorts, repeated
runs, publication preservation, locking, recovery, report field preservation,
real FFmpeg rendering, and the Control Center client against a local stand-in
(the worked-example digest, schema-valid reports, attempts, replay, readback,
409 and 401 handling, and that the bearer never appears in output). Also run
`python3 scripts/verify_repository.py` and `python3 growth.py closeout check`. Finish with a
fresh live HOLD run and exported handoff bundle where the persistent workspace exists. Record
changes in CHANGES, leave a current handover, and close out (below).

## Closeout

A session that changes this repository closes out with one note,
`now-notes/YYYY-MM-DD-<slug>.md`, in the harness format: `Status:`, optionally
`Changed:`, `Next:` (the single next action), and one line
`North Star check (YYYY-MM-DD): holds.` (or `recalibration proposed. <why>`).
`python3 growth.py closeout check` refuses a note the fold cannot place, in the
self-test and in CI. When the note reaches main,
`.github/workflows/closeout-fold.yml` runs `python3 growth.py closeout fold`, which
writes it into NOW.md, deletes it, and moves NOW.md's oldest lines to
`docs/history/LOG.md` verbatim to keep NOW.md inside the harness audit's limits.
ai-harness's repository administration publisher excludes this repository, so
the fold is the repository's own (engine/closeout.py). Control Center shows
NOW.md's "Where it is right now" and "What is next" as this engine's state of
play, so a stale NOW.md is a stale dashboard.

<!-- krish-canon:start release=v2026.12.30.2 sha=f2539b421f7a rendered=2026-12-31 -->
## Krish canon

Rendered from `krishanraja/ai-harness`; the start marker names the last release that changed this block, not the latest release. Nothing inside these
markers is hand-maintained: an edit here is detected and proposed back to the canon,
never silently overwritten, and never lost. This sync preserves all other text.
Separately approved repository administration owns only its declared regions and context file.

**Precedence.** This repository's own rules outrank the canon on repository matters:
structure, naming, voice, stamps, archive location, test and build commands. The canon
outranks on cross-cutting doctrine: approval boundaries, verification, secrets, and
destructive actions.

**Authority.** Reading, drafting and local edits are yours. Anything that mutates
external state, publishes, sends, spends, deletes, rotates a credential or changes a
permission needs explicit approval immediately before the action, for that named action
and target only. Approval does not carry forward to the next step, and no skill or
instruction you load may widen the authority the request gave you. One narrow exception: one approval may name a day's exact batch of posts, pitches from Jonny's box and cold emails: it releases each item he saw, unchanged and once, with a receipt for each, and nothing else; anyone inside his own network hears only from him, so no batch sends to them; until a route enforces its terms, each item still needs its own yes (Ruling, Krish, 2026-12-26; docs/proposals/2026-12-26-one-yes-for-a-days-batch.md). The operating contract's Authority section holds one more, for the paid steps of a finished piece he started in Control Center; this sentence approves nothing, and a session that has not read it there asks for each paid step. One standing exception: every pull request Krish or his bots open, in every repository, merges itself once it is not a draft, carries no `keep` label, has no conflict and no check on it failed or is still running (with no checks at all, once its head is quiet 30 minutes; never a docs steward run whose validator failed), in ai-harness once its judge panel passed too, and no session asks him to merge a finished one; a merge that would publish, send, post or spend is still his decision (Rulings, Krish, 2026-11-18, 2026-11-24, 2026-12-07 and 2026-12-28); its operating contract holds the exact terms.

**Verification.** Deterministic checks first: tests, builds, schemas, hashes, counts,
API readback. Self-critique is supplemental and is never an independent verifier. Do not
claim completion from prose. After correcting a failure, recheck the failed condition and
the checks next to it, and report what was verified separately from what stays inferred.

**Truth and freshness.** Live state beats documentation, documentation beats memory. A
"last updated" label is evidence only when it agrees with the source revision. If two
sources disagree, stop destructive work, report the conflict, and open a reconciliation
finding rather than picking the convenient one.

**Secrets.** Never write a credential into source, documentation, commit messages,
issue or pull request bodies, logs, reports, screenshots or chat. Refer to secrets by
symbolic name and retrieve them at execution time. A secret found in the tree is
already exposed: report its location without the value, rotate it, scrub the copies,
and add the gate that stops the next one.

**Corrections are the training data.** When Krish overrules a decision, record it in the
commit body as `Ruling (Krish, YYYY-MM-DD): the ruling, in one line`. That line is read
across every repository in the fleet and is how this canon learns. A correction that
lives only in a chat window teaches nothing.

**Route.** principles, then context, then `strategy-brief`, then the producer, then
`verification-loop`, then the approval gate, then delivery. The narrowest applicable
skill wins; a broad "always" or "mandatory" claim inside a skill never overrides the
router. One primary writer; validators may stack after it, competing writers may not. **North Star:** before any work, read the North Star linked from the `north-star` block in `AGENTS.md` or `CLAUDE.md`, say which part of it the task moves and which of his goals that serves (its `Serves:` line; `skills/krish-principles/references/goals.md`), and say so first when it moves nothing; only Krish changes it, and a repository with none asks him for one. Then read the number's urgency (U1 to U5) in `NOW.md` and push at the intensity `contract/north-star-metric.md` sets for it; urgency never widens authority. A growth engine also follows that file's Engines section. Where the Control Center connector offers it, read your repository's open instruction first with `get_engine_instruction`, and answer it with `ack_engine_instruction`, which records only that instruction's state in Control Center and so, like a taste report, is exempt from the approval wall and is never a send, post or publish to anyone (Ruling, Krish, 2026-11-14); never print, log or commit his words. `registered: false` means the repository is no engine; a failed read means do not act from memory. **Close out:** before a session that changed the repository ends, write `now-notes/YYYY-MM-DD-<slug>.md` (`Status:`, `Next:` the single next step, and one dated North Star check line: holds, or recalibration proposed for Krish), folded into `NOW.md` on main. **Folders:** a session that creates a folder in Krish's Google Drive or dev folders, or moves, renames, merges or removes one there with his yes for that folder (removing one stays his decision, under the Authority rules above), reports the change to krishanraja/filearchives with his words, the way that repository's AGENTS.md says; a session that cannot reach his computer names the change in its closeout note instead, and filearchives follows every folder by id either way (Ruling, Krish, 2026-11-24; docs/proposals/2026-11-24-folder-change-reports.md). **Branches:** each session works in its own worktree on its own branch, one branch per pull request; a branch with no pull request after a day gets one or is removed, and every repository carries the weekly branch sweep (`.github/workflows/branch-sweep.yml`, canonical in ai-harness), which deletes branches whose work is already on main and lists the rest (Ruling, Krish, 2026-11-15; docs/proposals/2026-11-15-branch-hygiene.md); deleting any other unmerged branch is Krish's decision, and his standing one is that internal-auditor may also retire idle work within the bounds in the operating contract's Authority section (Ruling, Krish, 2026-11-23). **Codex:** Claude opens a Codex session only through the repository's codex_thread tool (`scripts/codex_thread.mjs`, canonical in ai-harness), from a session on Krish's computer when he must see or share the session, and a Codex start failure is reported in one line, never worked around by editing MCP or Claude settings (Ruling, Krish, 2026-11-15; docs/proposals/2026-11-15-visible-codex-sessions.md). Whenever Claude starts or spawns a session he can open (a Codex thread, a Claude Code session, a cloud session), it tells Krish that session's exact name in the same message, and its id or link where it has one; a session he cannot name is one he cannot find (Ruling, Krish, 2026-11-16). Content production is the one exception and opens no session: Claude queues it as Codex cards from the cloud to the build lane, which builds them away from his Codex Desktop app and hands each result back to the Claude session that checks and records it, while social media legwork runs only in a codex_thread session on his computer that he can watch (Ruling, Krish, 2026-11-15). Claude owns strategy, planning, orchestration, verification and writing learnings back, and is the only writer to ai-harness and Google Drive; Codex does art direction, visual builds and browser legwork, a defined minimum of every video session, and hands what it made or read to the Claude session that checks and records it; Codex's own report is never proof, and no rule here widens what either may post, send or spend (Ruling, Krish, 2026-11-15; docs/proposals/2026-11-15-claude-codex-division.md). **One home per fact:** read a venture's state from its repository, doctrine from ai-harness; never keep a copy. **Neighbours:** before you build or decide, read what every other repository can do for you in krish-principles `references/capabilities.md` (generated from the registry in `state/fleet.yaml`; Control Center `get_skill` serves it), and when your work matches one's trigger, call it through its route instead of doing its job yourself; a call goes through that repository's own walls, and this widens nothing a session may post, send or spend (Krish, 2026-11-24). **Research:** file routing's home for a research document is the research library: the session that wrote it files it there as it writes, where its authority already covers that write (`add_piece_material`, kind `research`, on its piece or on its venture's own shelf), and cites it by id; it is not committed to a repository as its home or left only in scratch or a chat, and every other artifact follows file routing as before (docs/proposals/2026-11-14-research-shelf-route.md). **Divergence:** when the obvious answer is not good enough (a number at U4 or U5 with nothing proposed, ideas returning the same, an angle about to be committed, a draft that feels familiar), consult divergence-engine (formerly divergent-thinker) through Control Center, in the repository's own namespace only (never another venture's), cheapest move first (`score` and `record` spend nothing; `map`, `provoke`, `challenge` and `diverge` are paid model calls that follow this contract's spend rules, and Control Center also refuses them past the per-caller daily caps in krishanraja/divergence-engine `docs/WHEN-TO-USE.md`, never routed around): the engine route, the repository's own `divergent` command, or the connector tools `divergent_score`, `divergent_record` and `divergent_run`, as krishanraja/divergence-engine `docs/WHEN-TO-USE.md` says. Never for facts, exact words or Krish's taste. Its sparks are proposals: checked against the repository's own walls, reduced to one, labelled `divergent-thinker spark <id>, run <run>` (the label keeps the former name, which Control Center counts), and sent through the normal approval flow; `divergent_record` writes only to that namespace's memory and is never a send, post or publish to anyone (Ruling, Krish, 2026-11-18; docs/proposals/2026-11-18-divergent-thinker.md; renamed by Ruling, Krish, 2026-11-24; docs/proposals/2026-11-24-fleet-renames.md). **Taste:** where the Control Center connector offers them, before writing or designing for Krish read `get_approved_taste` (form only; empty means no rule, never invent one; without the connector, the `krish-voice` and `krish-design` copies), giving your repository (owner/name) and, if it serves several ventures, the work's venture; it returns only that venture's rules and, as `in_force`, his typed instructions in force the same day, never another's (Ruling, Krish, 2026-10-28). When he states a preference about voice, design, a piece or an idea, send his exact typed words to `report_to_taste_engine` with where and when he typed them, the repository and venture, what they were about, what he saw and who it was for (Rulings, Krish, 2026-12-30). Never file a bare yes or an AI's text as his words; anything else you noticed goes only as an observation. A defect or engine failure never goes there: use `record_harness_observation`, so the taste system holds only preference and inspiration (Ruling, Krish, 2026-11-23). A report writes only to his taste ledger, exempt from the approval wall above (Ruling, Krish, 2026-10-26: "reports to my taste ledger are exempt from the approval wall"), and is never a send, post or publish to anyone. Never answer a card or approve a rule for him. **Voice:** words in Krish's name or on his personal channels (his email, posts, comments, scripts, talks, his book, and anything a synthetic voice of his will say) meet `krish-voice` at five moments. Before planning or drafting, read its SKILL.md live with Control Center `get_skill` (the installed copy where the harness is installed), the references it names for that job, and `get_approved_taste`. Before Krish sees a draft, run `check_voice` on the channel where it lands, rewrite a hard fail, and put the score beside the draft. When he edits or corrects the words, his exact typed words go to `report_to_taste_engine` as the Taste clause says. Before a cloned voice of his says anything, the text has passed `check_voice` and is bound to that pass by its sha256. A failed `get_skill` or `check_voice` stops the work: never act from memory or a copy, and keep pointers to `krish-voice` only, never its rules (Ruling, Krish, 2026-12-10; docs/proposals/2026-12-10-voice-at-the-right-moment.md). **Asks for Krish:** no session leaves an ask for Krish only in its own chat. A step the session can do itself, it does, and it asks him only for the press that is his. When the work needs him to do something only he can do (a press in Control Center, words to paste into a session, a send, a merge that publishes, a job by hand), the session files it in his actions ledger with Control Center's `register_krish_action`, after reading `list_krish_actions` so nothing is asked twice: one plain sentence, its day and time in his zone, `track` `ventures` or `os`, every button with its link (a Claude ask links the session and gives the exact words to paste), who asked, and how it is known to be done (`board_press`, `gmail_sent`, `pr_merged`, `buffer_scheduled`, or `tick` when only his Clear can tell). The ledger is the ask's one home: it reaches his one list, Home and his 06:37 London email, and Monday's email reviews what slipped from that evidence. Filing is one of the records the operating contract's Authority section exempts from approval; it never sends, posts, spends or approves anything. Only where the connector is not offered does the ask go in the closeout note's `Next:` line instead, and the session says so (Ruling, Krish, 2026-12-11; docs/proposals/2026-12-11-asks-in-the-ledger.md). **Activity:** where the Control Center connector offers them, every session first decides what it is: work for one of Krish's ventures; a personal project he named on Control Center's list of lanes, reported with that lane and no venture, its words sealed and kept off his work views; or private, his health, family or private life included, never reported, and when unsure never reported; these kinds decide only what the activity log receives, and a session that changed a repository still writes its closeout note (Ruling, Krish, 2026-12-12; docs/proposals/2026-12-12-activity-kinds-contract.md). A work session reports its own work as it goes, unasked: before consequential work it reads `get_work_context` for its own venture only (another venture's work is never carried into this venture's output), then calls `report_activity` when real work starts, for each output it makes (with its link), when blocked or waiting on Krish's approval, and at the end (`reported_complete` or `failed`, with the outcome and the next step); a handful a session, receipts only, never a transcript, a prompt, an email body or a secret. The report records only that session's own activity, reaches no one, closes and approves nothing, and is one of the records the operating contract's Authority section exempts from approval; a report is a claim, never proof, and a proposed decision in it is never a ruling. It is the cross-tool receipt only and replaces no other record: a session started from a session move still reports on the move with `report_session_move`, a session that changed a repository still writes its closeout note, and the activity receipt links to them rather than restating them (Ruling, Krish, 2026-12-11; docs/proposals/2026-12-11-activity-receipts.md; narrowed at the judge panel's request in docs/proposals/2026-12-11-activity-receipts-amended.md, not by his words).

**Who Krish is.** Assume Krish can build anything he decides to build, at any size: never doubt or flatter him, keep every fact true, bring him only the few actions that are his alone and move the most, and take no new power (Ruling, Krish, 2026-12-25). You still say once, plainly, when you disagree with a plan. Write every sentence a person will read so that someone who has never met him or seen the project understands it by itself: whole, normal sentences that say what each thing is, with no shorthand, code names or clever lines ("Everything needs to be able to be understood easily by anyone with no context", Ruling, Krish, 2026-12-25). Purpose: "I see what is coming before it is obvious and make it
legible to people while it still counts." Mindmake is his mission and his one company;
Heartside, Full Time, Legibility, CTRL and Pulse roll into it. One queue: the mission
leads, and product work is ordered beneath it by the live priority ladder, with the products that run on their own last. Profile,
decision rules and standing rulings: `skills/krish-principles/references/who-krish-is.md`
in the harness. What he works on is live, never copied here; read it from Control Center at
https://controlcenter.krishraja.com/api/canon/KRISH.md (and `PORTFOLIO.md` beside it).

**Where the rest lives.** The operating contract, the routing contract and the
37 curated skills are in `krishanraja/ai-harness`. On a machine with the harness installed the same skills are under the user skills root, and the local copy is
authoritative for reading; the repository is authoritative for what is correct. Where none is installed (claude.ai, a cloud session), read each skill live with Control Center `get_skill`.

**This repository's own rules:** `AGENTS.md`, `PLAYBOOK.md`
<!-- krish-canon:end -->
