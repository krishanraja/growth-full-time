# growth-full-time

**Count new listeners who finish a show after a fan shares a link or clip.**
The [North Star](docs/NORTH_STAR.md) sets the weekly target.
[NOW.md](NOW.md) records the reading and the next step.

**Held since 29 October 2026.** Repository activation and Control Center
both remain held. The latest verified coverage is 19 October. Product still
owes a current show and a reconciled weekly `attributed_new_completers` total.
Only Krish can release the holds. A repository merge cannot release them.

[Read the 22 December checkpoint](docs/SHARE-READINESS.md) ·
[Measurement contract](MEASUREMENT.md) ·
[Product handoff](briefs/2026-10-27-share-attribution.md)

## Check readiness locally

```bash
python3 -m unittest tests.test_share_readiness -v
```

The checks use synthetic totals and temporary history. They need no token
or live service. A verified empty result means zero. No export means unknown.
An archive show cannot clear distribution even when the page has traffic.
See [Verify](#verify) for the full suite.

Growth keeps private evidence under ignored `local/`. Its Control Center
engine ID remains `growth-fulltime` after the repository rename.

No personal social accounts, cold outbound email or paid media generation.
Paid ads are not banned (Krish, 2026-11-15): a paid test waits on ruling D5 and
his approval of the exact spend. All implementation belongs here. Full-time and Control
Center changes are handoff briefs. Nothing here sends or publishes marketing.

## Start here

- **What it is chasing:** [docs/NORTH_STAR.md](docs/NORTH_STAR.md), and its number
  and urgency on the first line under "Where it is right now" in [NOW.md](NOW.md).
- **How it works now (engine v2):** [docs/ENGINE.md](docs/ENGINE.md), the 6 KB map a
  fresh session starts from. The approved plan is [docs/ENGINE-V2.md](docs/ENGINE-V2.md).
- **Before making any part better:** [docs/QUALITY_MANUAL.md](docs/QUALITY_MANUAL.md), its bar, its check and its last result.
- **What happened last:** [NOW.md](NOW.md), then the two `HANDOVER-2026-10-27-*.md` files.
- **What waits on Krish today:** `python3 growth.py actions` (`--all` for every step).
- **Everything open, with its holder:** [docs/OPEN.md](docs/OPEN.md).
- **One matchday, step by step:** [docs/RUNBOOK-MATCHDAY.md](docs/RUNBOOK-MATCHDAY.md).

### Every current document

| For | Read |
|---|---|
| The whole brief and Krish's rulings | [AGENTS.md](AGENTS.md); his changes, dated: [CHANGES.md](CHANGES.md) |
| The build, step by step | [docs/GET-GOING.md](docs/GET-GOING.md) |
| Words | [COPY.md](COPY.md), and the source material behind it: [knowledge/README.md](knowledge/README.md) |
| Sound and voices | [docs/LISTENING-STANDARD.md](docs/LISTENING-STANDARD.md) |
| Characters and adverts | [creative-system/README.md](creative-system/README.md) |
| The approved look | [brand/social-kit/README.md](brand/social-kit/README.md) |
| The eleven crew cards | `crew/<name>/card.md`, listed in [docs/ENGINE.md](docs/ENGINE.md) |
| The two jobs | [jobs/morning.md](jobs/morning.md), [jobs/weekly.md](jobs/weekly.md) |
| Every past failure and its test | [docs/FAILURE-REGISTER.md](docs/FAILURE-REGISTER.md) |
| Full-time's rules and shows, as last read | [state/FULLTIME-NOW.md](state/FULLTIME-NOW.md) |
| Numbers | [MEASUREMENT.md](MEASUREMENT.md), [docs/SHARE-READINESS.md](docs/SHARE-READINESS.md), [docs/CLAUDE-ADS.md](docs/CLAUDE-ADS.md) (link audit and test planner), [docs/GA4-ACCESS.md](docs/GA4-ACCESS.md) (the direct readers are unused fallbacks) |
| Reporting | [docs/CONTROL-CENTER-BRIEF.md](docs/CONTROL-CENTER-BRIEF.md) |
| Prepaid credits, switched off while held | [docs/CREDITS-SESSION.md](docs/CREDITS-SESSION.md) |
| Handoffs waiting on Krish | [decision log](briefs/2026-10-27-decision-log-rulings.md), [share attribution](briefs/2026-10-27-share-attribution.md), [rail supply](briefs/2026-10-27-rail-supply.md), [Control Center](briefs/2026-10-27-control-center-measurement.md), [Canva kit](briefs/2026-10-27-cowork-canva-brand-kit.md) |

Background only, where AGENTS.md wins: [PLAYBOOK.md](PLAYBOOK.md),
[EXECUTION-PLAN.md](EXECUTION-PLAN.md) and [BROWSER.md](BROWSER.md).

### When the engine is released

The intended cadence is a Monday plan (G1) and a matchday pack (G2).
Both are queued locally. A released workspace report carries the plan, then the packs.
A held report has no proposals and a single `NOT_READY` hold. A local
approval fixture can never supply a live decision. Krish posts by hand
in Buffer. Growth reads publication receipts.

## Operational reference

The following commands describe future authorised work. While held, use
the local checks above. Even `run --offline` writes a private checkpoint.
A live sync, operational run, import, export or report is unnecessary for
fixture verification.

Python 3.9+, git and network access are required. Rendering additionally uses
local FFmpeg and FFprobe. Python modules use the standard library only.

```bash
python3 growth.py sync
python3 growth.py doctor
python3 growth.py run morning
python3 growth.py run weekly
python3 growth.py export
```

A run prepares at most three actions and saves a scorecard. It spends no
marketing cash and makes no model or audio calls. Its result cannot grant
permission to distribute.

`python3 growth.py metrics FILE` validates a version 1 Product export
without importing it. Only after release and an approved handoff, a weekly
run can import it with `python3 growth.py run weekly --observations FILE`.
Use the [contract](MEASUREMENT.md) for capture time, provenance, exact
dates, replay and privacy checks. Never import examples or fixtures.

## Drafts, history and experiments

```bash
python3 growth.py check local/draft.json
python3 growth.py post local/draft.json
python3 growth.py read --days 8
python3 growth.py history --backups
python3 growth.py history --restore local/engine/backups/REPLACE_WITH_BACKUP.json
python3 growth.py experiment add examples/experiment.json
python3 growth.py experiment list
python3 growth.py experiment result local/result.json --id exact-edition-share-v1
python3 growth.py creative CREATIVE_ID --status published --url https://youtube.com/watch?v=ACTUAL_ID --human-confirmed
```

`post` saves locally only. Stable pack IDs include product, date and kind;
revisions preserve history. Creative identities, actual publication proof and
experiment results survive reruns. No draft or export implies publication.
History writes are locked and atomic. Corruption fails closed; recovery validates
a backup and preserves the damaged file. Private data lives in ignored local/.

Brand verification is read from local/brand-identities.json, scoped to product
fulltime, with an identities object keyed by identity_ref. Each record needs
platform, account_scope brand, verified true, an actual HTTPS channel source_url
and a timezone-aware verified_at within thirty days. Missing or stale proof
keeps CHANNEL held. This registry does not approve release or consent.

Two checks adopted from the Claude Ads review ([docs/CLAUDE-ADS.md](docs/CLAUDE-ADS.md)):

```bash
python3 growth.py links audit --pack local/pack.json      # read-only: tags reach the landing page, and the share card
python3 growth.py learning plan --rate-b 24.5 --lift 1.5 --max-matchweeks 10
python3 growth.py learning cost --spend-gbp 40 --events 12
```

`links audit` fetches only https pages on fulltime.fm, runs no scripts (so no
analytics event fires), never follows a redirect elsewhere and never prints a share
token; a page it cannot read is unknown, never a pass, and any fail exits 1.
`learning plan` says how many matchweeks a two-arm test needs to meet the What-Works
bar at assumed rates; `learning cost` gives cost per counted event with the count's
interval. Both are planning, never evidence, and write nothing.

## Reuse approved media

```bash
python3 growth.py assets fetch --drop PUBLISHED_DROP_ID --pundit zen
python3 growth.py assets render local/clip-manifest.json
```

Use examples/clip-manifest.json as the input shape after downloading a real
published edition. One segment makes a private one-edition preview; two need
distinct published AI Pundits from the same match. The renderer checks source
hashes, transcript quotation, audio bounds, duration, audio/video streams and
portrait dimensions. It produces MP4, burned captions, SRT, thumbnail and a
receipt with source timestamps and a tracked destination. Caption timing still
needs review. Existing renders are reused. Nothing is uploaded.

## Two agent jobs

| Job | Europe/London | Instruction |
|---|---|---|
| Morning batch | Daily 06:15 | Run jobs/morning.md |
| Weekly review | Monday 08:00 | Run jobs/weekly.md |

`automations.json` owns these two tasks. Reuse this persistent project and its
private history. Scheduled commands use --require-existing-history. Never silently reset the ledger if a scheduled execution
cannot access it. Each task ends with the Control Center loop below. No
workspace run has reached Control Center yet: every report it holds for this
engine is a GitHub dispatch (checked 12 November 2026). The separate
GitHub sync, scheduled hourly but run by GitHub about three times a day, only keeps public source state current; its commits are named
`chore(heartbeat): sync full-time <sha>` so the harness reads them as
automation. Schedule status and task IDs are recorded in the final handover.

## The Control Center loop

Control Center is the reporting surface ([brief](docs/CONTROL-CENTER-BRIEF.md),
[protocol](docs/control-center/ENGINE-PROTOCOL.md)). This engine is slug
`fulltime`, engine_id `growth-fulltime`, product_slug `full-time`. One client
(engine/control_center.py) has two entry points:

```bash
python3 growth.py cc morning --require-existing-history   # end of the 06:15 task
python3 growth.py cc weekly --require-existing-history    # end of the Monday task
python3 growth.py cc dispatch                             # GitHub Actions, on Control Center's wake-up
```

Add `--synthetic` to report in synthetic mode (stored and read back, never
counted on his numbers or list). Each run, in order:

1. `POST attempts` with `status: started`, before reading any source.
2. `GET directive`: today's push. It is data, never permission to act.
3. The engine's own work. In the workspace that is `run morning` or `run
   weekly` over private history. On a clean runner it is the self-test,
   repository verification, a sync of the public sources (falling back to the
   committed `state/` snapshot) and the committed rulings.
4. `POST reports` with `Idempotency-Key: <run_id>`, then `GET reports/<run_id>`
   and compare `payload_sha256`. The client reads before it writes: a rerun
   the same day whose payload changed takes the next suffix (`:r2` to `:r9`).
   A 409 is read back, never retried blindly.
5. `GET decisions?since=<last read>`. A yes counts only when its digest equals
   the current payload. Even then nothing is sent or posted from here; a ruling
   is recorded by an interactive session in rulings.json and full-time's log.
6. `POST attempts` with exactly one terminal state, `succeeded`, `failed` with
   a lower_snake code (for example `unauthorized`, `report_conflict`,
   `history_unavailable`, `checks_failed`) or `unknown`.

**Held** (Ruling, Krish, 2026-10-29: Not ready means a held activation state:
no wake, no asks on his list, no growth council move, and the bearer stays
valid). The engine is held when Control Center's directive says so (its held
rule as the next action, or an `activation` state of `held`) or when the
tracked [`activation.json`](activation.json) says so; a missing or unknown
state there is held, and only Krish releases it. A held run still journals its
attempts, syncs and reads decisions, but its report carries no proposals and
exactly one `NOT_READY` hold naming what would make it ready: the rail at 4 of
6 AI Pundits, the release decision, D7, attribution, the workspace, and D1,
which stays pending until its full-time decision-log entry exists
(engine/activation.py, `reporting.held_build`). Both say held today: Krish held
it on 29 October 2026 in Control Center and in `activation.json`. Control
Center does not wake a held engine, so the last wake here was on 29
October; a hand-started run proved the held report live on 14 November.

**Krish's instruction and the engine's state** (protocol 1.20.0; Ruling,
Krish, 2026-11-11: every growth engine's priorities, obsessions, next steps
and outstanding items feed live across Control Centre, and Krish instructs
each engine with his next best action, which starts it). The directive may
carry `krish_instruction`, his own next best action for this engine. It is
never an approval, and his words never leave the private workspace: this
repository and its Actions logs are public, so only the id and a SHA-256
digest are printed or reported.

```bash
python3 growth.py cc instruction                     # read it; words go only to ignored local/control-center/instruction.json
python3 growth.py cc ack --state started --line "What I am doing, in my own words."
python3 growth.py cc ack --state done --line "What I did, in my own words."   # or blocked, with what would unblock it
```

`cc ack` refuses a line that repeats five of his words in a row, carries an
address or a phone number, or moves backwards, and refuses everything while
the engine is held. Sending the step it already holds again (`started` again,
`blocked` again) with a new line updates what Krish sees (protocol 1.21.0); the
same line again is refused as `ack_unchanged`. The next `cc morning` sends the
acks. On the clean runner a dispatch acks the instruction `received` (the
morning job acts on it), or `received` then `blocked` ("Engine held") while
`activation.json` holds it, and puts one activity line first naming its id.
While Control Center holds the engine its directive carries no instruction
(`krish_instruction: null`) and nothing wakes it; his instruction waits there
and is carried and woken once when he releases it. A dispatch's `run_id` adds
the GitHub run id and attempt (`:gh<run>.<attempt>`), because an instruction
can wake the repository twice in one day.

When the directive says `features.engine_state`, the report goes out at
`schema_version: "1.20.0"` with `priorities` (the latest complete seven days
beside the current target, then the open gates or constraints), `obsessions`
(Krish's own quoted aims from docs/NORTH_STAR.md and AGENTS.md), `next_steps`
(the first open step of docs/GET-GOING.md, then NOW.md's "What is next") and
`instruction_acks` (engine/engine_state.py). Before that, nothing new is sent.
It first reached Control Center in a hand-started held run on 14 November.

**Prepaid credits** (protocol 1.16.0; Ruling, Krish, 2026-10-29). The directive
may carry a `credits` block, Full Time's share of each prepaid pool.
engine/credits.py writes it into the report's activity (a missing block is
unknown: nothing is spent), and its guard refuses any spend past
`remaining_for_you` or while held. A report carries `credits_spent` at
`schema_version: "1.16.0"` only when a run itself spent. The runner holds no
generator keys and spends nothing; the share is spent by the daily session in
[docs/CREDITS-SESSION.md](docs/CREDITS-SESSION.md), whose scheduled task exists
and is switched off while the engine is held.

The report maps the engine's own outputs:

| Engine output | Protocol report |
|---|---|
| `fulltime:YYYY-MM-DD:<kind>` (daily, report, dispatch; a dispatch adds `:gh<run>.<attempt>`) | `run_id` |
| Ready actions, at most three | `proposals[]`, wall `none`; a creative that passed every gate is wall `post` with `exact_payload` and `channel` |
| Held drafts and closed gates | `holds[]`, one per code (NOT_READY, LIBRARY, RAIL, RELEASE, CHANNEL, CONSENT, DATA, D1 to D7). While `activation.json` or Control Center holds the engine, NOT_READY is the only hold and there are no proposals. LIBRARY is the weekly Growth Build reconcile |
| The release decision and pending rulings (D1 and ORGANIC are approved; RELEASE is the product's own) | wall `strategy` proposals, D5 (the paid test) among them since 15 November. D4 and D6 unlock only channels the owner excluded, so they are holds, not asks |
| Krish's actions when released, fan and brand readings, Google Analytics landings | Separate `activity[]` lines. Only the fan total also appears as a listener objective. |
| The weekly kill list | wall `strategy` proposals |
| Human-confirmed publication receipts | `events[]` `creative_published` with the permalink |
| `attributed_new_completers`, `marketing_cash_gbp` | `objectives[]` over the seven complete London days ending yesterday |

Only an approved, current aggregate for the exact requested dates can
supply `attributed_new_completers`. A missing or stale reading has a null
decision value. Cash comes from an approved usage aggregate or recorded
ledger usage. Both objectives are missing on a clean runner without access
to private history.

The bearer is read at run time from `CONTROL_CENTER_ENGINE_TOKEN`, or from
`local/control-center/token` in the persistent workspace (create it with mode
600; `local/` is ignored and never committed). It is never printed, logged or
written. `CONTROL_CENTER_URL` defaults to https://controlcenter.krishraja.com
and must be an https origin. Without a bearer `cc` prints `missing_token` and
exits 2 having done nothing. The client uses HTTPS only, follows no redirects
and times out after 20 seconds. The last summary is in
`local/control-center/last.json`. The Actions workflow
(.github/workflows/control-center.yml) has read-only contents permission,
one concurrency group, a ten-minute timeout and no artifacts.

## Closeout

A session that changes this repository leaves one note,
`now-notes/YYYY-MM-DD-<slug>.md` (`Status:`, optionally `Changed:`, `Next:` and
one `North Star check (YYYY-MM-DD): holds.` line). When it reaches main (a
push, or a merge by Auto-merge), `.github/workflows/closeout-fold.yml` runs
`python3 growth.py closeout fold`: the note goes into NOW.md and is deleted, and NOW.md's oldest lines move
verbatim to [docs/history/LOG.md](docs/history/LOG.md) to stay inside the
harness audit's limits (engine/closeout.py). `python3 growth.py closeout
check` refuses a note the fold cannot place, in the self-test and in CI.

## Reporting history

The earlier brief, [briefs/CONTROL-CENTRE-HANDOFF.md](briefs/CONTROL-CENTRE-HANDOFF.md),
and its [version 2 schema](contracts/reporting-v2.schema.json) are superseded by
the protocol. Full-time work is in [briefs/GROWTH-FOUNDATIONS.md](briefs/GROWTH-FOUNDATIONS.md).

`export` still writes local/handoff/reporting-bundle.json with report IDs,
revisions, held reasons, item identities, source commits, aggregate
observations, scorecards, usage and native weekly-review data. It is a private
local backup, not the hand-off, and never contacts Control Center. Packs are
never written to Control Center.

Existing access proof: all eighteen Vercel projects were visible; the existing
GitHub Actions GROWTH_ENGINE_TOKEN authenticated a pack GET with HTTP 200 in
run 39020906185. Full-time preflight run 39021034413 verified its configured
backend. These do not establish complete verdict/spend or listener-cohort access.
The manual reporting_access mode in .github/workflows/sync.yml remains available
as a read-only diagnostic; it is not invoked by the operational engine.

## Verify

Character and fictional-ad work starts with the
[creative system](creative-system/README.md) and `python3 growth.py standards startup`.
The actual product owns the reusable six-pundit core; this system imports a
hash-pinned product export and adds scoped ad variants. See the product/growth
bridge in that guide before changing any shared personality direction.
It pins per-character and shared-style versions, preserves private source
evidence, and holds unreviewed or regressing work. The private baseline is not
included in this public repository; restore its authorised bundle when absent.

```bash
python3 growth.py --self-test
python3 -m unittest discover -s tests -v
python3 scripts/verify_repository.py
python3 growth.py closeout check
```

Tests include actual local FFmpeg rendering, policy and release gates,
whole-window measurement, immutable experiment definitions, rerun preservation,
concurrent writers, damaged-history recovery, lossless reporting receipts, and
the Control Center client against an in-process stand-in on 127.0.0.1: the
worked-example digest, schema-valid reports, attempts, replay, readback, 409
and 401 handling, and that the bearer never appears in any output.
Three optional checks use the pinned reader in
`requirements-humour-engine.txt` and an Insight Desk checkout. On Python
3.12 with the reader installed, point `INSIGHT_DESK_SKILL` to the
`skills/insight-desk` folder in `ai-harness` before running the suite.
This exercises the current sample sheet and methods reference locally.
Current sheets list three to five methods from at least three categories.
The reader recognises both names for the divergence engine and keeps
earlier sheet receipts readable.

For completion evidence and remaining Product dependencies, see the
[share readiness checkpoint](docs/SHARE-READINESS.md).
