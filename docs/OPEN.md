# Open items

The [22 December checkpoint](SHARE-READINESS.md) records the first two
dependencies. Product must restore a current show and reconcile the weekly
fan-share total. Both holds remain in force. These rows record dependencies
only. A held engine files no asks.

Krish's own steps are also in `engine/config/owner-actions.json`, which
`python3 growth.py actions` reads (`--all` for every one); close a `manual` one there
with the date when he confirms it, and close the row here in the same commit.

## Krish

| Item | Why it matters | Next step |
|---|---|---|
| D7 consent (PostHog and Google Analytics) | Must close before the first public post (ruling 1) | Still open. The consent banner has been live since 26 December 2026 by Krish's ruling, and neither service loads before a yes. What is left is counsel's check: Krish chooses a lawyer to answer the questions in full-time's `docs/11-legal.md` |
| Handcrafted switch | Until then Control Center may show this engine as autonomous | One click in Control Center |
| Liverpool v8 | The fastest creative mover; the match ad's first verdict | Listen once, give one verdict: `session/outputs/Liverpool-v8-mid-broadcast-TV-mix.mp3` in the session archive, Drive `06_Reference/creative-handoff/2026-10-27/` |
| D1 and ORGANIC into force | The per-take gate stays shut until full-time's decision log carries the heading | Approve `briefs/2026-10-27-decision-log-rulings.md`, start a full-time session |
| Share count, the live database change | Without a count the North Star stays U4 | The count is built and switched off. Approve the database change once the steps in full-time's `docs/29-share-count.md` before it are done |
| Rail supply brief, questions 1 to 3 | Only one of six AI Pundits passed on each published match | Approve that part of the brief. Question 4 is answered (below) |
| Handles and Buffer channels | Nothing can be posted or read back without them | Create YouTube, TikTok and Instagram first; connect to Buffer |
| `ga4_landings` and any future brand objective | The fan key is already `attributed_new_completers`. Brand counts and landing traffic stay separate. | [Control Center handoff](../briefs/2026-10-27-control-center-measurement.md) |
| Canva brand kit and six templates | Card production from the approved kit | Ask a session for a new prompt made from Drive `Full Time/1 Brand kit (permanent)`, then run it in Cowork. The one in `briefs/2026-10-27-cowork-canva-brand-kit.md` builds the replaced look: do not run it |
| Baseline from his machine | The 20x cost target needs a real baseline | Let a session run `scripts/baseline.py` over his Codex and Claude logs |
| D2 and D3 | Coverage of every weekend match; sign-up and the morning recap | Not needed yet. The engine asks once it is released, one ruling at a time |
| Hosted task prompts | The hosted morning and weekly tasks must match `automations.json` | Copy the two prompts into the hosted tasks, or ask a hosted session to |

## full-time (each after Krish approves its brief)

| Item | Brief |
|---|---|
| The decision-log heading for D1 and ORGANIC | `briefs/2026-10-27-decision-log-rulings.md` |
| Share tokens, the first-touch join and the weekly export. **Built and switched off** in full-time pull request 163. Still to build: a share button that carries the code, a time limit on the stored rows and a way to delete them | `briefs/2026-10-27-share-attribution.md` |
| Why nothing has published since the show for 19 October. **Diagnosed 26 December:** the match-data account is on a free plan that refuses the 2026 season (full-time `docs/28-match-data-access.md`). **Restored 28 December:** Krish renewed the plan and the live site read three matches. Four runs that day were then withheld by the show's own checks, so the next step is a show that passes them | `briefs/2026-10-27-rail-supply.md`, question 4 |
| Why only one of six AI Pundits passes on a match. Not diagnosed | `briefs/2026-10-27-rail-supply.md`, questions 1 to 3 |
| The release decision heading (RELEASE) | Product's own decision |

**One show is enough to publish, four are needed to promote.** Since 27 December 2026 a Full Time
night may go out with one approved AI Pundit (full-time `docs/12-roadmap.md`). That changes what
the product may publish. It does not change this engine's rule: promoting a whole match still needs
four of the six. Only The Reporter's voice is approved, so no whole match can be promoted yet.

## Control Center

| Item | Brief |
|---|---|
| `ga4_landings` in the directive, a gateway operation, two objective keys, handcrafted mode | `briefs/2026-10-27-control-center-measurement.md` |

## The engine (on Krish's machine, ruling 6)

| Item | Next step |
|---|---|
| Proof zero | Take clips with each published edition's real audio, under a proof-mode spec per past week, reviewed, asked as the first G2 (`docs/RUNBOOK-MATCHDAY.md`, "Proof zero") |
| Caption timing and motion | Word timings to light the current word; the tab blink, seal stamp and cut, as `brand/social-kit/spec.md` specifies |
| Render steps beyond take_clip | The four recipes are registered and lockable; the steps behind `morning_card` (`canva_autofill`, `canva_export`), `row` and `match_ad` (`tv_mix` and its render) are not built |
| Canva fields and the morning_card slots | The Cowork templates name quote, pundit, home, away, score, date, cta; the recipe's slots are fixture_ref, pundits, headline, kicker, caption, link. Map them when `canva_autofill` is built (headline from quote, kicker from the match line) |
| Prepaid credits (GET-GOING Step 6) | Switch the paused daily task back on after release (`docs/CREDITS-SESSION.md`); stills first |
| The protocol copy | `docs/control-center/bundle.json` holds its version, and every report says whether Control Center still serves it. Before the first run after release, re-copy it if it is behind, read what every version after 1.22.0 gives a venture engine and adopt only what this engine uses (GET-GOING, "Before release", item 2) |

## The Librarian (weekly)

| Item | When |
|---|---|
| Archive the superseded v1 briefs and refile the two old-stamp v1 briefs as v2 | Was due Sunday 1 November; no completion recorded. Do it at the first week close after release |
| Refresh START-HERE's "This week" links (the social kit, the runbook) | First weekly review after release |
