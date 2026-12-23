# Full Time now

Read from `krishanraja/full-time` at commit `f89bddeb0a` and from fulltime.fm on 2026-12-23T23:10:35+00:00 UTC by `python3 growth.py sync`.
Rewritten when a sync finds full-time, its open pull requests, the rail or the feed changed. The full-time repository and the live site are the source of truth; this is a reading of them.

## STOP: Full Time's rules changed

A rules section this engine checks against has changed or is no longer canon. No pack passes until
a person reads the new words and updates RULES and RULES_BASIS in growth.py (AGENTS.md, rule 2).

| Section | Now | Engine was written for |
|---|---|---|
| `docs/product-state.json commercialState` | a54c8da4f66121ea | 93b4389fcdd995a9 |

## Push gate: HOLD

No published show verified for 2026-12-22, yesterday in London (latest listed coverage 2026-10-19). A push sends fans to a match only when at least 4 of the six AI Pundits made a show for it (PLAYBOOK.md, "The rail gate").

## The rail at fulltime.fm

| Match | Shows on | AI Pundits | Made a show |
|---|---|---|---|
| Tottenham 3-1 Coventry | 2026-10-19 | 1 of 6 | The Reporter |
| Crystal Palace 3-1 Nottingham Forest | 2026-10-11 | 1 of 6 | The Reporter |
| Manchester City 5-3 Sunderland | 2026-09-20 | 1 of 6 | The Romantic |
| Tottenham 2-3 Aston Villa | 2026-09-19 | 1 of 6 | The Gaffer |

## Canon changed since the last sync

Read these again before drafting anything:

- changed: `NOW.md`
- changed: `docs/00-product.md`
- changed: `docs/01-brand.md`
- changed: `docs/09-growth.md`
- changed: `docs/11-legal.md`
- changed: `docs/12-roadmap.md`
- changed: `docs/19-release-state.md`
- changed: `docs/product-state.json`

## Krish's actions

His matchday and plan answers wait in Control Center; `growth.py actions` lists them with the rest. From what this public reading can see:

- Rule on D7 in Control Center: Close the PostHog and Google Analytics consent item.
- Switch Full Time to handcrafted in Control Center (one click), so every approved post comes back to you to post by hand. (1 min, one-off)
- Listen to the whole Liverpool v8 mix once, on headphones, and give it one verdict: post it, change it (say what), or bin it. It is session/outputs/Liverpool-v8-mid-broadcast-TV-mix.mp3 in the session archive in Drive Growth Build/06_Reference/creative-handoff/2026-10-27/ (HANDOVER-2026-10-27-CREATIVES.md). (3 min, one-off)
- Approve briefs/2026-10-27-decision-log-rulings.md and start a full-time session with it, so the per-take ruling (D1 and ORGANIC) comes into force. (2 min, one-off)
- Approve the two product briefs (share attribution and rail supply) so a full-time session can build them. (5 min, one-off)
- Create the Full Time handles on YouTube (a Brand Account), TikTok and Instagram (Business) first, with one handle everywhere and the brand inbox, never a personal email. Then reserve Threads, X, Facebook and a WhatsApp Channel. (30 min, one-off)
- Connect the three Full Time channels to Buffer and put their Buffer channel IDs in local/buffer-channels.json (copy examples/buffer-channels.example.json). (10 min, one-off)
- Start a Control Center session with briefs/2026-10-27-control-center-measurement.md, so its directive carries ga4_landings and registers the two new objective keys. (2 min, one-off)
- Run the Cowork prompt in briefs/2026-10-27-cowork-canva-brand-kit.md on your PC: the Full Time brand kit and six templates in Canva, built from the approved social kit. (20 min, one-off)
- Let a session on your PC run scripts/baseline.py over your Codex and Claude logs, so the 20x cost target has a real baseline. (5 min, one-off)

## Rulings the playbook needs

| Ruling | Here | In full-time's decision log | In force |
|---|---|---|---|
| D1: Invite-led at scale: testers and every shared edition invite others; fan channels open | approved | no | no |
| D2: Cover every Premier League match each weekend, not one a day | pending | no | no |
| D3: Sign-up after the first finished show, and the morning recap for beta users | pending | no | no |
| D4: Name Full Time under Krish's own name: LinkedIn, Show HN, Product Hunt, press | pending | no | no |
| D5: Paid creators (up to £600) and one paid test (up to £300) | pending | no | no |
| D6: FPL "Beat the AI Pundits" league, framed as a game, never as forecast performance | pending | no | no |
| D7: Close the PostHog and Google Analytics consent item | pending | no | no |
| ORGANIC: Organic brand posts recruit pilot-beta testers before the December release, gated per take | approved | no | no |
| RELEASE: The product release decision | pending | no | no |

## Latest decisions (full-time `docs/12-roadmap.md`)

- 2026-10-26 - Solo analysis first; paid conversation after quality and adoption
- 2026-10-16 - A pilot beta for fans, a December target, one feedback inbox
- 2026-09-27 - Premier League only, one match, no scroll
- 2026-09-05 - Publish the pundits that passed
- 2026-09-04 - Launch by founder override
- 2026-08-10 - One documentation hierarchy

## The Reporter feed

- Thu, 22 Oct 2026: Take the points. Keep the bigger claims on hold.
- Mon, 12 Oct 2026: A comfortable result, an uncomfortable process

## The canon, in order

1. `docs/22-vision-and-beta.md`
2. `docs/12-roadmap.md`
3. `docs/00-product.md`
4. `docs/21-go-to-market-agent.md`
5. `docs/07-marketing.md`
6. `docs/01-brand.md`
7. `docs/product-state.json`
8. `NOW.md`
9. `docs/19-release-state.md`
10. `docs/09-growth.md`
11. `docs/11-legal.md`
12. `AGENTS.md`

## Recent commits on main

- `f89bddeb0a` 2026-12-23 Fail a pull request that adds a font Krish banned (#155)
- `63bda8d6b6` 2026-12-23 docs(closeout): fold closeout notes into NOW.md
- `109b1d4b53` 2026-12-23 Merge Full Time match morning recovery and release documentation (#154)
- `4c47e123e3` 2026-12-23 Record the public coverage check and validate both dated closeout notes
- `4dce6ad639` 2026-12-23 Document match morning verification, release holds and recovery ownership
- `72ceed9c85` 2026-12-23 Keep short-screen scores legible while the player loads
- `032adf046b` 2026-12-23 Keep keyboard focus visible at the edges of the player and tabs
- `6afaa631d5` 2026-12-23 Keep match scores and header tabs legible under both club lights
- `13e76ff446` 2026-12-23 Match spoken club and AI Pundit controls to their visible labels
- `1b4da7c799` 2026-12-23 Recover the same show when a script preload fails in WebKit
- `35fc930820` 2026-12-23 Keep the scoreboard still on Play and send one pulse per press
- `464197fd5d` 2026-12-23 Keep evidence references off public database requests
- `b548c46388` 2026-12-23 Keep raw transcripts, delivery notes and writer metadata out of listener responses
- `407ba25f16` 2026-12-23 Use verified dates and exact tester denominators for the launch decision
- `a85c015367` 2026-12-23 Recheck source permissions and match evidence across editorial steps
- `1709b90433` 2026-12-23 Stop a disputed evaluation before reserving a writer
- `c73bb3fdbe` 2026-12-23 Count only checkable calls, current voices and eligible recordings
- `d86d157cef` 2026-12-23 Document the release hold and checks for two match mornings
- `805c6c56ca` 2026-12-23 Refuse direct daily starts on invalid release dates or unusable media
- `cb1d1601de` 2026-12-23 Retire the recording reservation when the reviewed take becomes public
- `d5053e54aa` 2026-12-23 Verify current originality rights without queuing source text
- `1c7129ff25` 2026-12-23 Reserve missing evaluation scripts once and preserve completed reviews
- `0f03e8e387` 2026-12-23 Keep a private readiness save from replacing a live or paused release
- `ff5690e438` 2026-12-23 Read all evidence pages before counting a launch gate
- `e0443b0374` 2026-12-23 Count current scripts and check the evidence behind a passing rehearsal
- `0e68b327e5` 2026-12-23 Tie the audio readiness report to complete reviews of the current take
- `cbd11df4e3` 2026-12-23 Include the final partial second in the private listening handoff
- `5409c1ca4d` 2026-12-23 Cross-check weekly returns without counting future or guest receipts
- `8f464f10aa` 2026-12-23 Check ten match mornings against an independent calendar in one snapshot
- `cb6ecf8e6b` 2026-12-23 Restore the requested shared link after a paused or unplayed selection

## Work in flight (open pull requests)

- none
