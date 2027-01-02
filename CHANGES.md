# Changes Krish made to the growth engine

Newest first. Record his words with the date, then change the job file and
`automations.json` together. A ruling (D1 to D7) is recorded here with his
words, and in `rulings.json` with the full-time decision-log heading that
records it.

- 2027-01-01 The engine is released. Krish, asked whether to release the Legibility and Full Time engines in their own settings
  files too: "Release both engines". `activation.json` now says released; Control Center was released on 30 December. Every post,
  send and spend still needs his yes. No ruling in `rulings.json` changed, and the show, consent and product release gates stand.
- 2026-12-30 D1 and ORGANIC come into force: organic posts may recruit pilot testers before release. Krish, asked which of two
  rules stands: "Posts may invite (Recommended)". full-time's decision log now carries the heading. Five of its sections were read
  again and their fingerprints moved. It also says release has no date until the bar is met ("No date until the bar is met
  (Recommended)"). No copy rule changed. D7, the engine's hold and his yes to each post all remain.
- 2026-12-30 The morning and weekly jobs read `NOW.md` and `docs/ENGINE.md` first, instead of old handover pages. Krish: "ensure
  everything to do with this venture is coherent, clear, consistent". `jobs/` and `automations.json` changed together. The hosted
  copies of the two prompts have to be pasted again.
- 2026-12-30 Krish asked for “all documentation correct” for Observatory readers. Refreshed the shared Control Center protocol copy. No change to campaigns or permissions.
- 2026-12-27 The social kit is The Switch, revision 3. Krish, on the whole board redrawn with the new logo: "yes, approve the Full Time social board with the new logo".
  Only the logo changed: the side-eye football he chose the same day, on a dark disc. The kit now refuses any other logo
  picture (`brand/social-kit/LOCK.json`, `prepare-assets.mjs`).
- 2026-12-27 Full Time's look is read from Drive `Full Time/1 Brand kit (permanent)`, starting at `00 START HERE.md`. Ruling
  (Krish, 2026-12-26): every brand gets one standard brand library in its venture folder. `00_Brand-Assets` is retired. Both
  folders are read only, and rule LIB6 and its test now name both. The October Canva prompt builds the replaced look, so its
  brief says not to run it, and his Canva action asks a session for a new prompt first. No hold, format or ruling in
  `rulings.json` changed.
- 2026-12-27 The social kit is approved as The Switch, revision 2. Krish, on the whole board sent on 26 December:
  "yes, approve the Full Time social board". Revision 2 sets names, scores and quotes in Ancizar Serif 700 (upright only),
  turns the small tracked capital labels into plain sentence-case labels at 28 to 36px, draws a dimmed tab as a dark
  tab, and redraws the thumbnail. `brand/social-kit/LOCK.json` now holds revision 2 and his words; revision 1 (27
  October) is history. Layers made under revision 1 are refused and have to be rendered again. This approves the
  look only: it releases nothing, lifts neither hold, and no ruling in `rulings.json` changed.
- 2026-12-26 Two sections of full-time's `docs/22-vision-and-beta.md` were read again and their fingerprints moved
  (full-time pull request 166). They now say that PostHog sees only testers who said yes to the consent banner. The
  release bar, who is invited and what may be claimed did not change, so no copy rule changed. Both holds remain.
- 2026-12-26 A released report now carries the queued weekly plan (G1) and then the matchday packs (G2), so
  they reach Krish's list. A pack is read again before it is asked: changed rules, a show that is no longer
  current, an unverified identity or a missing D7 holds it. A held report still carries nothing. No ruling changed.
- 2026-12-26 `growth.py forecast` works out the shares, and the listeners who share, that each step of the ladder
  needs at last week's measured rates. A count that was not measured answers "unknown". MEASUREMENT.md names one
  new weekly count for full-time to supply, `sharing_listeners`.
- 2026-12-26 The protocol copy is Control Center's 1.62.0. A released workspace report carries the forecast on the
  North Star objective and, for an old or absent reading, a `reading_stale` hold, only where Control Center serves
  them. A held report carries neither.
- 2026-12-26 Two watches, on files saved by hand: `growth.py audience arguments` (what fans argue about, which now
  also ranks the week's fixtures after the derbies) and `growth.py audience rivals` (which rival posts travelled
  at twice that show's usual or more). The `row` render step was left: it assumes one show format.
- 2026-12-26 Full Time's changed words were read, and packs can pass the rules check again.
  Two lines of `commercialState` changed on 22 December. There is now no public release date at all, and only
  Krish sets a new target; so copy that names a release target or aims at a time is refused
  (`engine/launch_copy.py`). The product no longer says that each edition publishes on its own automated checks, so
  no copy may claim it. The ORGANIC ruling's title now says "before release", because December will be missed; his
  words, its date and its evidence are unchanged. No ruling changed, and both holds remain.
- 2026-12-26 Krish chose, from the planning session's options, "Readiness behind the holds." for Full Time's part of
  the growth plan. The option read: "Build everything that makes release day productive, with the pause and both
  holds untouched, so nothing wakes, asks or goes out. For Full Time the product work (shows and share counting)
  comes first, and your answer here is recorded as lifting 'do not polish' for this plan." The rows are in
  `docs/GET-GOING.md`. It releases nothing and approves no ruling.

- 2026-12-24 A clip cannot count toward ready until a person has listened. The engine now reads a recorded
  listening verdict (`engine/listening.py`, docs/LISTENING-STANDARD.md) and refuses a pack that claims one nobody
  recorded. A matchday pack is also refused while Full Time's rules have changed and nobody has read them; before,
  only a daily draft or a live pack was. `take_clip` and `row` name the check in their recipes, as the standard already required, so their public
  locks change: run `python3 growth.py formats lock` again before writing the next spec. The quality manual is
  `docs/QUALITY_MANUAL.md`, checked on every pull request. No ruling changed.
- 2026-12-22 Growth checks the show date and the exact fan-share total before reporting.
  No ruling changed. Both activation holds remain. A new sync cannot make archive coverage
  current, and proof verdicts cannot authorise live posts. Stale counts stay in history
  with null decision values. The aggregate reader ignores identical replays and refuses conflicting
  captures. The Insight Desk reader accepts the current methods list and the former engine
  name. See the [dated checkpoint](docs/SHARE-READINESS.md) and [Product handoff](briefs/2026-10-27-share-attribution.md).

- 2026-12-22: a pull request labelled `keep` waits for Krish.
  No ruling changed. AGENTS.md already said so, but `.github/workflows/auto-merge.yml` never read labels, so a
  green one merged itself. The label now holds it in any letter case, and is read again just before the merge.

- 2026-12-22: the launch-date rule refuses when in doubt.
  No ruling changed. The rule merged in #62 let through dated launches the rule before it refused, such as
  "The podcast launches in January" and "AI Pundit shows for every club launch in January", because it only
  knew a short list of names for Full Time. Now any launch beside a date is refused unless it is plainly
  football's: a club, a kit, a stand, a fixture list, an attack or a title charge.

- 2026-12-22: the launch-date rule reads who is launching.
  No ruling changed. The rule added earlier the same day refused football copy such as "City launch a
  title charge this season" and let "The AI Pundits launch on 3 February" through. It now lives in
  `engine/launch_copy.py`, with its examples in `tests/test_launch_copy.py`.

- 2026-11-24: the insight desk is wired.
  Ruling (Krish, 2026-11-24): the insight desk is the ai-harness insight-desk skill with a thin adapter
  in each growth engine, all five wired now; no separate repository until the graduation trigger fires.
  His own typed words are not copied into this public file; the ruling line above is its record.
  Full Time's adapter is `config/insight-desk.json` (humour unavailable, divergent through the connector
  only, the first sheet a measurement idea while U4 is unmeasured). `engine/insight_sheet.py` checks a
  sheet, and `spec propose --insight <sheet>` names its lead on the G1 plan without changing the spec or
  its digest. Without the flag nothing changes. Nothing was sent, posted or spent.

- 2026-11-15: paid ads are gated, not banned, and the Claude Ads review.
  Ruling (Krish, 2026-11-15): Full Time does not ban paid ads. His words: "Full Time does not ban paid
  ads." The bullet in AGENTS.md that listed ads beside paid creators was a session's reading of his
  17 October words, "as low cost and close to free as possible": `engine/policy.py` refused `ads` as
  excluded, so the report never asked D5, the one paid test. Now a paid draft waits on D5 (which needs
  D7), RELEASE, the whole-match rail and CONSENT, from a brand account; D5 is a strategy ask once the
  engine is released; paid creators and prizes stay excluded; the engine still never spends. The Claude
  Ads review (docs/CLAUDE-ADS.md) adopted a read-only link audit (`growth.py links audit`) and a test
  planner with a cost readout (`growth.py learning plan|cost`), and rejected the plugin and every
  paid-platform audit until a paid test is approved. Its first live run found that a fan's share of any
  show carries the site card, not the show (share brief, item 6). Nothing was sent, posted or spent.

- 2026-11-15: engine v2 lands on main, keeping main's Control Center report.
  Ruling (Krish, 2026-11-15): Full Time v2 lands on main keeping main's Control Center report. His words:
  "keep main's report". Everything v2 built on 27 October (the signed spec, the matchday pack, Google
  Analytics through Control Center, the Audience Builder, the social kit lock, the crew of eleven and the
  27 October rulings) is now on main beside main's report design: held mode, the NOT_READY hold, engine
  state at 1.20.0, credits, AI answers and the wake suffix. From v2's report logic, the parts that fit
  main's protocol were folded in: the North Star and Google Analytics readings, Krish's actions (only when
  not held) and the weekly library reconcile as activity lines, LIBRARY as a hold when not held, Google
  Analytics rows kept out of the completers objective, the ORGANIC per-take exception and the three pushed
  platforms in the holds, a refusal of any protocol major other than 1, his amended version checked by
  amended_sha256, an approved go-live recorded as his instruction, and his answers kept and settled
  against the queued G1 and G2. The 1.1.0 ask logic (stages, one ask at a time, the D7, D2, D3 order, G1
  and G2 in the report, the capabilities check) is not in the report; EXECUTION-PLAN.md lists it as
  follow-ups. The engine stays held, and nothing was sent, posted or spent.

- 2026-11-12: the docs match the engine, and closeout notes fold into NOW.md.
  Krish, 2026-11-12: "Is everything done? Are the project documentations up to date, 100%, every single
  word, with what this engine now is and how it works? Are there any other small bugs that you discovered
  that you just randomly left open?" NOW.md, README, AGENTS.md, the brief, GET-GOING, the credits session,
  the execution plan and the morning job now say what the code and Control Center do: the engine is held,
  Control Center has not woken it since 29 October, and no workspace run has reached it. The third
  obsession now quotes his own words of 17 October instead of summarising them. `growth.py closeout`
  checks and folds the closeout notes (engine/closeout.py, the fold job in check.yml); the six notes that
  had waited since 29 October are in docs/history/LOG.md. A repeated ack with a new line is now recorded,
  as Control Center accepts since protocol 1.21.0, the copy in docs/control-center/ is 1.21.0, and the
  hourly sync commits as `chore(heartbeat)` so the harness never marks NOW.md unreconciled for it. No
  job, schedule, ruling or wall changed, and the engine stays held.

- 2026-11-11: Control Center protocol 1.20.0, Krish's instruction and the engine's state.
  Krish, 2026-11-11: "Ensure the priorities, obsessions, and next steps for all the growth engines are
  feeding live to this dashboard, and not just in the growth tab. They are responsible for driving the
  overall success of each venture, so make sure I can instruct each one with my next best action and have
  it get going (as well as always understand the current state of play and what's outstanding). ... Get
  building". The morning job now pulls his instruction first (`growth.py cc instruction`) and records what
  it did (`growth.py cc ack`); the morning automation's prompt says so. Reports carry the acks and the
  engine's priorities, obsessions and next steps when the directive asks. His words stay in ignored
  `local/`. No wall moved and the engine stays held.

- 2026-10-30: the seven channel tasks join the plan as GET-GOING Step 7, dormant while the engine is
  held and until D1 is cleared. Krish asked for each of seven saved Instagram growth prompts to be its
  own task for every growth engine's specialists, defined once in ai-harness `contract/channel-tasks.md`.
  No job, automation or code changes.

- 2026-10-29: the credits step is built.
  Krish, 2026-10-29: "Scheduled sessions". `engine/credits.py` reads the
  share and guards any spend; the daily session in docs/CREDITS-SESSION.md
  spends it through Control Center's reserve and settle, never while held.
  No job, schedule or wall changed.
- 2026-10-29: Control Center protocol 1.16.0, prepaid credits.
  Ruling (Krish, 2026-10-29): a growth engine may spend up to its placement
  share of a tool's prepaid credits each cycle with no per-batch approval, and
  reports what it made. The protocol copy in `docs/control-center/` is now
  Control Center's current one, and docs/CONTROL-CENTER-BRIEF.md names Full
  Time's shares. While the engine is held it spends nothing. No code, schedule
  or wall changed.
- 2026-10-29: the engine is held until Krish releases it.
  Ruling (Krish, 2026-10-29): Not ready means a held activation state: no
  wake, no asks on his list, no growth council move, and the bearer stays
  valid. Full Time is a few weeks from being in motion. While Control Center's
  directive or the tracked `activation.json` (held by default) says held,
  each report has no proposals and one `NOT_READY` hold naming the readiness
  gates: the rail at 4 of 6, the release decision, D7, attribution, the
  workspace, and D1, still pending until its full-time decision-log entry
  exists. No ruling status, schedule or wall changed.

- 2026-10-27: the social kit's AI disclosure is enough as it stands. Krish, asked
  whether take clips also need "synthetic voices" as the old renderer said: "Ai
  pundit is fine". The kit shows "AI Pundit" on every frame and "Made by AI from
  checked match facts" on every plate. The kit's spec still has the audio say "an AI
  Pundit on Full Time" by 2 seconds, and the Voice Lock lint checks it within 5.
- 2026-10-27: approved the Full Time social kit, "The Switch, revision 1". Krish,
  shown the rendered kit cold: "I like it. Looks good." Each AI Pundit is a channel
  in its own paper; the default post is one channel and never claims a disagreement,
  and the cut and Pundit v Pundit render only when two real shows exist for the
  match. It lives in `brand/social-kit/`, pinned by `LOCK.json`; a change is a new
  revision he approves. The approval record, with every frame's SHA-256, is in
  Drive `Growth Build/05_Brand-Kit`. Posting, Canva uploads and spend each still
  need their own yes.
- 2026-10-27: Google Analytics comes from Control Center. Krish: "just get google
  analytics data from control center, much easier". Read live that day, Control
  Center has no Analytics read yet, so `briefs/2026-10-27-control-center-measurement.md`
  asks it to carry the week's landings in the engine's directive (`ga4_landings`); the
  engine reads that field now. The GitHub keyless route below stays as an unused
  fallback and is off Krish's list.
- 2026-10-27: Google Analytics moved off per-session access. Krish: "I need a
  more robust way of connecting Google Analytics than just in this session. That's
  so fragile. Can it not go in GitHub or Vercel?" The daily control center loop in
  GitHub Actions now signs in to Google keylessly (workload identity federation, no
  key or secret anywhere, accepted only from this repository's main branch) and
  reads aggregate landings read-only; Vercel was not used, because the engine's
  scheduled runs live in GitHub. Setup: `docs/GA4-ACCESS.md`, route A, and
  `scripts/ga4-github-setup.sh`. The per-session secrets step is gone.
- 2026-10-27: added the Audience Builder and a direct Google Analytics reader.
  Krish: "there needs to be a social media specialist working relentlessly: not
  necessarily to publish content, but to make sure that my profile is as visible
  as possible, with as many followers as possible, through all the different
  tactics". Profiles: "Full Time brand profiles (Recommended)". Growth work:
  "Automate within platform rules": official APIs only, each action type ruled by
  him first, in `engagement-actions.json`, with the risky types banned in code.
  Google Analytics: "Happy to let you read Google Analytics directly", then
  "Direct read-only API (Recommended)"; setup in `docs/GA4-ACCESS.md`.
- 2026-10-27: approved engine v2 and recorded nine rulings.
  Ruling (Krish, 2026-10-27): "approved, do it all" for [docs/ENGINE-V2.md](docs/ENGINE-V2.md).
  His decisions that day, in his words where given: going live "Go now, per-take
  gate (Recommended)" (D1 approved, new ORGANIC entry; in force once full-time's
  decision log carries the heading); accounts "Reserve all, push three
  (Recommended)"; publishing "i will do it in Buffer, but not until the voices,
  scripts and the video/image ad creatives are ready to be replicated easily and
  reliably"; roles "Claude handles planning, strategy, orchestration, whilst codex
  handles creative production and social media management"; the 11/10 bar built
  against the remote-switch ad, take clips, rows and match-morning cards;
  production on his machine; ready after "3 in a row, no edits"; brand match ads
  may link to Today; each format goes live on its own readiness; "knowing what
  works and what doesnt is CRITICAL"; a full Canva brand kit; every asset and
  strategy in the Drive Growth folder with no sprawl; Google Analytics as part of
  measurement. The Drive library `Ventures/Full Time/Growth Build` now has its
  fixed tree, START-HERE and INDEX, and the 27 October creative handoff moved,
  unrenamed and with its file IDs intact, into `06_Reference/creative-handoff/`.
  Nothing was posted, sent, scheduled or spent.

- 2026-10-26: connected creative releases to the product-owned personality core.
  Exact committed exports are verified and imported without activation; linked
  character variants receive only their selected core identity plus shared
  reusable speech. A changed product pin expands regression review. Core identity
  changes belong in the actual product; ad-only execution remains scoped here.
- 2026-10-26: added the offline creative continuity system.
  Ruling (Krish, 2026-10-26): "Build the engine, not the session."
  Separate versioned character and shared-style owners, pinned releases,
  scoped artifact judgments and regression gates now live behind
  `growth.py standards`. Actual dialogue, source media and review history stay
  under ignored `local/creative-system/`; the public schema and tests use no
  production creative. Technical success cannot override a human rejection.
  No schedule, channel, generation, product or Control Center authority changed.

- 2026-10-19: the copywriting, offers and demand corpus is now working knowledge.
  Krish: "all of these growth engines need to be imbued with this knowledge".
  Both files are preserved byte for byte in `knowledge/` and registered in
  `knowledge/sources.json`; repository verification and a unit test check
  their size and SHA-256. `COPY.md` applies the corpus to this engine and
  lists where its rules override it. PLAYBOOK.md, both job files and AGENTS.md
  now point drafting and review at it. No schedule, automation, contract,
  policy gate or Control Center behaviour changed.
- 2026-10-19: adopted the Control Center growth engine protocol.
  Ruling (Krish, 2026-10-19): "make each engine adopt its brief now".
  This supersedes the 17 October brief-only rule for run reports only: the
  engine now journals attempts, pulls its directive, reports with a digest
  readback and reads decisions through `growth.py cc`, at the end of both
  workspace tasks and on Control Center's daily `cc-growth-directive`
  dispatch (`.github/workflows/control-center.yml`). Packs stay local. The
  third morning action is now the release decision, since the reporting
  integration it named is done. Nothing sends, posts, spends or publishes,
  and an approval is recorded, never executed.
- 2026-10-17: completed the growth-side engine and made Control Centre a brief-only handoff.
  Ruling (Krish, 2026-10-17): "you are not to do any actual work in control-center, only pass me a brief once you have completed your work".
  Ruling (Krish, 2026-10-17): "Complete this all to 100% without coming back to me again."
  Enforced exclusions in code, removed remote report writes and the old eight-job
  setup, added durable history/recovery, aggregate measurement, experiment rules,
  local rendering, two consolidated jobs and a complete handoff contract. Product
  and release dependencies remain explicit; no product ruling was approved.
- 2026-10-17: verify existing access before requesting new credentials.
  Krish: "You should have full access to Vercel and all my projects.
  GROWTH_ENGINE_TOKEN is also in the github secrets". All eighteen Vercel
  projects are visible. The existing sync workflow now has a manual,
  read-only reporting check using that Actions secret. It skips sync writes
  and keeps credentials and report content out of logs. Authenticated reading
  does not waive the product-isolation requirement for report delivery.
- 2026-10-17: Control Centre is the unified reporting and action destination.
  Krish: "Control Centre is ultimately where the unified dashboard is going
  to be: where you report back on progress and recommendations to improve in
  the format that it requires." He also asks to be told when its UI cannot
  make recommendations actionable. E00 now proves access and native delivery;
  the private Control Center integration brief is pull request #470. Existing
  aggregate reads come before browser fallbacks, and local checkpoints do
  not count as dashboard delivery.
- 2026-10-17: execution plan and product build briefs, with the channel and
  cost limits carried into AGENTS, the playbook, browser rules and README.
  Krish: "Okay can you line up the execution plan? Just bear in mind that
  this cannot use my personal social media accounts and no cold outbound
  email. This needs to be as low cost and close to free as possible."
  The active plan targets £0 incremental marketing cash, uses Full Time's
  product and brand identity, and defers paid and founder-account channels.
  No product ruling or schedule is activated by the plan.
- 2026-10-16: a handover for the setup session (`HANDOVER-2026-10-16.md`),
  which `AGENTS.md` now tells every run to read after itself. Krish: "just
  save all of this in to the repo so the next codex session can go from here
  and set up the autonomous engine".
- 2026-10-16: the engine is built from the document in `knowledge/`. Krish
  attached "Full Time: The 1,000 Free Users in 30 Days Playbook" with the
  instruction below. Its seven decisions (section 9) are in `rulings.json`,
  all pending.
- 2026-10-16: a dedicated repository, the growth engine for Full Time. Krish:
  "now build out growth-fulltime repository as the dedicated growth engine
  for this app, obsessed with getting this into market". Built on the
  pattern of `growth-heartside`: drafts only, every run synced to the
  full-time repository first, a checker for Full Time's own rules, and
  scheduled Codex or Cowork runs.
