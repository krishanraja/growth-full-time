# Full Time share readiness

**22 December 2026 · Held in Growth and Control Center**

There is no current show to share and no verified count of new listeners from
fan shares. Keep distribution off. The [North Star](NORTH_STAR.md) is **unknown**
against 225 for 14–20 December. The target for the open week of 21–27 December
is 310. Neither the shortfall nor the share of all new listeners can be computed.

## Product’s next step
**Updated 30 December 2026.** The question this page asked is answered: the
match-data plan did exclude this season. Krish renewed it and the data came back on
28 December ([full-time's record][matchdata]). The next step is one show that passes
its checks and that Krish approves after hearing it. The share count is built and
switched off. Today has had a Share button since 30 December, and its links stay plain until counting is on. The rest of this page is the record of 22 December.

A fresh show and the [weekly export](../briefs/2026-10-27-share-attribution.md)
are separate requirements. Neither one releases an activation hold.

## What the receipts establish

| Evidence | Reading | What it establishes |
|---|---|---|
| [Saved rail][rail] on 22 December at 02:16 UTC | Four matches, each with one of six AI Pundits. Latest coverage 19 October. Latest feed item 22 October. | The newest match was 64 days old. [Product's coverage date][coverage] for 22 December was 21 December. The Today page can [show an older edition][today]. |
| Product sync on 22 December | [01:33 UTC failed][failed] on changed rule wording. [09:05 UTC succeeded][sync] with no change. | A successful sync confirms what is listed. It cannot make an old show current. |
| [Last confirmed Growth loop][loop] on 14 November | Manual check, one `NOT_READY` hold and zero proposals. [Previous automatic wake][wake] on 29 October. | A protocol receipt proves delivery of that report only. No fresh workspace completion or listener outcome is established. |
| [Acquisition](../MEASUREMENT.md) | No reconciled weekly `attributed_new_completers` row. | Count distinct permitted new listeners once, in the London week of their first eligible finish. The count has no denominator. |
| [Product return][return] as of 21 December | **0** signed-in returners against 214. The new recording path still needs a confirmed signed-in play. | Distinct accounts with playback on two UTC dates in a trailing seven-day window. Guests are excluded. A second day can count without a finish. |
| Seven-day retention | Unknown | Divide `returners_7d` by `mature_completers` for the same cohort after full follow-up. A missing or zero denominator leaves the rate unknown. |
| [Commercial outcome](../config/revenue-desk.json) | Free pilot. Weekly cash, model spend and founder minutes unverified. | No purchase, acquisition cost or incremental lift can be inferred. |

The [existing cadence](../automations.json) is 06:15 London daily and 08:00
Monday. A scheduled time is no evidence a run finished. No rerun is needed
for this check. See the [open work](OPEN.md) before proposing another task.

## Who owns each step

| Step | Owner | Evidence required |
|---|---|---|
| Audience and trigger | Sharing fan | A supporter voluntarily shares a link or clip. An attempt proves neither delivery nor listening. |
| Asset and destination | Product | Open the correct match and AI Pundit on a second device. Preserve the recipient's saved choice. |
| Qualification and source | Product | Record the first visit once. Validate the fan token, permission and human identity upstream. Exclude bots and previews. |
| First completed listen | Product | Actual playback of an approved show ends within seven days of first touch. Deduplicate by the permitted identity, across replays and shows. |
| Acquisition reading | Growth Measurement Analyst | Reconcile the aggregate to Product's direct count for the exact window. Keep web traffic, brand and untokenised arrivals apart. |
| Return | Product | Keep signed-in repeat playback and mature-cohort retention separate from acquisition. |
| Commercial assessment | Revenue desk | Record observed costs separately. Wait for evidence of a paid step before valuing one. |

## Check locally while held

From the repository root, run the synthetic acceptance checks with Python 3.9
or later. These checks use temporary history and a fixed clock. They need no
credentials, live rail, model call or operational run.

```bash
python3 -m unittest tests.test_share_readiness -v
```

The [fixture](../tests/fixtures/share-readiness.json) is a test document.
Never import it into the ledger. The [contract](../MEASUREMENT.md) governs an
actual delivery.

* **J01–J19 and R01–R05** describe journeys for Product to verify. J02–J07
  together produce one new listener. J01 is the control. One link can bring
  two different new listeners. The Growth tests check the expected totals
  without simulating a player or resolving identities.
* **E01–E22 and C1–C6** cover the aggregate reader and its recovery. Product
  must check E17 against the source before handoff. An array with no total
  means unknown. A complete query finding nobody must supply a measured zero.
  The exact week counts through 48 hours after capture. A stale reading keeps
  its history and has a null decision value.
* **G01–G24** describe the proposed comparison's stop conditions. Six cases
  remain held, 16 suppress distribution and two permit human review only.
  The engine tests exercise both holds, current supply, approvals and expiry.
  Consent, unsubscribe and source reconciliation also require upstream evidence.
  No case grants approval.

## What to do with a future reading

1. Confirm both releases independently. [Repository activation](../activation.json)
   defaults to held. Control Center is the decision queue. A held report has
   no proposals and exactly one `NOT_READY` reason. Unknown authority stops review.
2. Check the verified sync is at most 26 hours old and at most five minutes
   ahead. Check the **coverage date** separately against yesterday in London.
   Require a published show on the exact drop for every AI Pundit named.
   A whole-match claim still needs four of six. Traffic cannot clear this gate.
3. Compare like windows. Monday 21 December reads 14–20 December in both the
   weekly export and the rolling objective. Tuesday needs 15–21 December.
   Never shift a Monday total or add daily uniques to fill Tuesday.
4. On an unavailable read, stop after one attempt with **zero automatic retries**.
   Keep the dated last good receipt. Quarantine conflicts, incomplete coverage or
   a mismatch with Product's query. A correction needs a later capture.
   Replaying the identical capture adds no version. Check the next clean week
   separately, even when its measured count is zero.
5. Before any live step, recheck the release decision, D1 and ORGANIC where
   applicable, D7 with counsel, brand identity, channel permission, opt-outs,
   suppression and unsubscribe records. Stop immediately on a failed or unknown
   check. G1 signs the plan. G2 covers only the reviewed content. A proof verdict
   cannot authorise a post. A changed item needs fresh review. Only Krish posts.
   The [matchday runbook](RUNBOOK-MATCHDAY.md) describes the local queue boundary.

## One future comparison

**Unregistered candidate `ft-club-link-v1`.** No start date, budget request
or launch. Consider only after approval and fresh, reconciled Product evidence.
Check existing experiments in private history first. A changed design needs a
new ID.

| Choice | Proposed rule |
|---|---|
| Hypothesis | Naming the home club on a shared preview will increase first completed listens per 100 eligible fan tokens minted by 25% relative to naming the league. This is a planning assumption. |
| Assignment | Pair eligible matches within each matchweek by prior audience size and timing. Randomise one match per pair to each label. Keep destination rules, format, artwork, timing and AI disclosure fixed. |
| Measurement | Keep all minted tokens in their assigned arms. Count qualifying new recipients once. Retain exposure and completions by match in Product. Reconcile both arms plus other fan shares to the weekly total. The weekly total alone cannot identify the arms. Track repeat playback separately. |
| Window | Enrol for four complete matchweeks. For the comparison only, allow seven days from mint to first visit and another seven to finish. Close after 14 days of follow-up. The North Star still uses the week of the finish. |
| Sample | Before enrolment, calculate the pair count for 80% power at +25% using measured match-level variation. Require at least that many pairs, at least six pairs, four clean weeks, positive exposures and 20 finishes per arm. Missing power estimate, shortfall, overlap or incomplete follow-up means inconclusive. No automatic extension. |
| Review | The What-Works Analyst independently checks the [exposure-adjusted z](../MEASUREMENT.md#the-interval-rule) and a two-sided randomisation test that swaps labels within pairs. Favour the club at z ≥ 2 or the league at z ≤ −2, only with p ≤ 0.05 in the same direction. If both tests fall short on complete data, report no detected difference. Disagreement is inconclusive. |
| Stop | £0 incremental spend. Stop at the first charge, wrong edition, variant-caused playback failure, stale supply, attribution mismatch, loss of consent or approval, factual, safety, accessibility or privacy breach. No early win and no automatic promotion. |

## Change record

At [the reviewed base][base] a stale synthetic total of one still appeared in
the report, a newly fetched October show could produce a December post, and
identical proof and live packs shared an approval digest. The same cases now
give a null decision value, no post and distinct digests. Unmarked historical
packs remain evidence only. These are local software results. No Product
journey, independent human sign-off or listener gain is claimed.

The pull request records the patch and checks. To roll back, revert its squash
commit through a reviewed pull request, rerun the [repository checks](../README.md#verify)
and verify both holds again. Preserve the ledger, publication receipts and
decision history. Never replay a prior approval to recover a post.

[base]: https://github.com/krishanraja/growth-full-time/tree/35dd0ee0aee2d89b5187cce55cd79faadcdda87c
[matchdata]: https://github.com/krishanraja/full-time/blob/main/docs/28-match-data-access.md
[return]: https://github.com/krishanraja/full-time/blob/1cdd41608588f3b61c1125e53cea37d927bf83a8/docs/09-growth.md#L118-L151
[rail]: https://github.com/krishanraja/growth-full-time/blob/35dd0ee0aee2d89b5187cce55cd79faadcdda87c/state/FULLTIME-NOW.md
[coverage]: https://github.com/krishanraja/full-time/blob/1cdd41608588f3b61c1125e53cea37d927bf83a8/src/lib/london-date.ts
[today]: https://github.com/krishanraja/full-time/blob/1cdd41608588f3b61c1125e53cea37d927bf83a8/src/lib/api/editorial-public.server.ts#L479-L525
[failed]: https://github.com/krishanraja/growth-full-time/actions/runs/50945786120
[sync]: https://github.com/krishanraja/growth-full-time/actions/runs/51017882473
[loop]: https://github.com/krishanraja/growth-full-time/actions/runs/43585886658
[wake]: https://github.com/krishanraja/growth-full-time/actions/runs/40821893384
