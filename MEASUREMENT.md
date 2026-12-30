# Full Time measurement contract

Only aggregate data enters this engine. The source system resolves anonymous
identity, consent, cross-device joins and deduplication. Do not export person
IDs, addresses, contact records, event payloads or transcripts into a metric.

## The North Star number

Product supplies one weekly **`attributed_new_completers`** total for Monday
through Sunday in Europe/London. Count each permitted new listener once in
the week of their first completed show. Their first visit must carry a
valid fan token `s`, and the finish must be within seven days of that visit.
A brand creative in `utm_content` alone belongs to `brand_post_new_listeners`.
A valid fan token takes precedence when both are present.

[Product owns the join](briefs/2026-10-27-share-attribution.md). Growth reads
the aggregate. Use the [readiness checkpoint](docs/SHARE-READINESS.md) for
the dated baseline, ownership and local acceptance checks.

| Input for the requested window | Decision value | How to handle it |
|---|---|---|
| Completed query with an explicit measured total of 0 | 0 | A real zero counts even with positive web traffic. |
| Missing file, empty array, missing total or explicit missing row | `null` | No supported count. Never infer a zero. |
| Another window, including a set of daily rows | `null` | Report the mismatch. Never add uniques. |
| Marked stale or older than 48 hours | `null` | Retain the dated receipt in history only. Exactly 48 hours is still current unless marked stale. |
| Invalid provenance, duplicate row or conflicting version of one capture | Refuse | Keep the last verified history intact and reconcile at source. |

Control Center reads the seven complete London days ending yesterday. Its
Monday window coincides with the weekly export. For example, on Monday
21 December 2026 both cover 14–20 December. On Tuesday 22 December the
rolling window covers 15–21 December. A weekly total cannot fill Tuesday's
different window even if its capture is less than a day old.

## Input and observation windows

`growth.py metrics FILE` validates a version 1 export with product `fulltime`
and an observations array. `run --observations FILE` imports it into private
history. Each observation contains metric, value, source, query_ref,
window_start, window_end, observed_at and status. Dates are inclusive London
days written YYYY-MM-DD. Capture `observed_at` after the final day ends in
London. Include the UTC offset, for example `2026-12-21T07:30:00+00:00`.
The optional `note` is text. Omit all identifiers, raw fan links, contact
details and credentials. Use a versioned query reference.

Statuses are `measured`, `missing` and `stale`. A missing observation has
a null value. A stale source receipt may contain its historical number.
Only a current measured total can supply a listener decision value.
The ledger key is metric, start date, end date and optional brand creative ID.
One export may carry each key once. A later capture adds a version. Repeating
the same capture adds nothing, including with an equivalent time offset.
An older receipt cannot supersede a newer capture. Only matching windows
supply a reading.

Validation and import both refuse duplicate JSON fields. An empty observation
array has no reading. An explicit import of it stops before touching history
so the previous count cannot masquerade as a successful new delivery.

For retention measures, include cohort_start, cohort_end and follow_up_through.
The cohort interval identifies first completions; the observation window and
follow-up interval identify when the mature reading was taken. Numerators and
denominators must refer to the same complete cohort interval. Every member
of the reported cohort must have a full seven-day opportunity to return.
Immature cohorts are refused as measured retention. Supply gaps belong beside
the cohort, not in a guessed explanation of its behaviour.

## Required source queries

These are semantic query requirements, not claims that collectors already
implement them. The full-time/Control Centre implementation owns the joins.
Version the actual executed query in query_ref and reconcile a controlled
journey before calling its output measured.

| Metric | Whole-window definition |
|---|---|
| unique_visitors | Distinct permitted anonymous/product identities with a valid visit in the exact window |
| unique_players | Distinct identities with actual media playback, not loading, intent or resume duplication |
| unique_completers | Distinct identities completing an approved edition; deduplicate repeat completions |
| reachable_completers | Completers with a verified, permission-covered contact or push opt-in; count the intersection upstream |
| mature_completers | Distinct first completers whose entire seven-day follow-up has elapsed |
| returners_7d | Members of that same mature cohort who actually start another approved show within seven days |
| returners_playing_second_pundit | Returning cohort members with actual playback of two distinct AI Pundits on the same match |
| survey_respondents | Distinct eligible respondents to the disappointment question |
| very_disappointed | Respondents selecting that exact answer; retain denominator and response rate |
| shares_attempted | Observed share intents; never label this delivered private messages |
| attributed_new_completers | Distinct first completions within seven days of a first visit with a valid fan token |
| brand_post_new_listeners | The same completion rule with a brand creative ID and no valid fan token |
| untokenised_new_listeners | First completions, within seven days of the first visit, with neither a valid token nor a creative ID on the first visit |
| shares_created | Fan tokens minted in the window, independent of the number of recipients |
| sharing_listeners | Distinct devices that agreed to be counted and minted at least one token in the window (`fulltime:distinct-sharers:v1`), counted inside Product. One person on two devices counts as two, so the forecast's listeners who share are devices, not people (`engine/forecast.py`). Until Product switches its counting on and one full week has closed, it reads missing |
| wrong_fact_reports | Verified inbound reports in the exact window; absent inbox access is missing |
| ga4_users, ga4_sessions | GA4's stated users/sessions in its source window, separate from listening outcomes |
| posthog_active_users, pageviews, events | Coarse source counters, never substitutes for completers |
| marketing_cash_gbp, model_spend_usd, founder_minutes | Recorded actual usage in the window; missing usage stays unknown |

Require actual playback of an approved published show ending in the
player's `listen_completed` event. Exclude bots, unfurlers, previews,
loads, play intent, failed or incomplete playback and paused switches.
Replays, duplicate events and further completions by an existing listener
add no new listener. Two new people can both qualify from one link.
Resolve edition, drop, AI Pundit and playback context inside Product.

**Same-week return is separate.** Product counts distinct signed-in accounts
with playback on at least two UTC dates in its trailing seven-day window.
That can happen without a completion. This figure is neither the acquisition
count nor the mature-cohort return ratio. Keep it out of the Growth export.

Use `COUNT(DISTINCT identity)` over the requested complete interval, a
source-local existence join for reachable consent, and cohort-based existence
queries for return/comparison. Keep identity joins inside the source. Report
anonymous-device and cross-device limitations; never assume an unimplemented
join. Refused consent must not produce prohibited analytics events.

## Derived rates and decisions

The scorecard computes play/visit, complete/play, reachable/complete,
returner/mature-completer, second-pundit/returner and very-disappointed/respondent
rates only from matching measured windows and compatible sources/cohorts.
It reports numerator and denominator. A zero denominator, missing or stale
input produces insufficient_data, never an invented zero. A numerator above
its denominator is refused. Rates are numeric internal evidence, not public
marketing claims.

Experiments need an immutable ID, hypothesis, audience, one changed variable,
primary metric, guardrails, duration of at least seven days, minimum sample
and stopping rule. Result files contain started_on, ended_on, sample, value,
decision and evidence_ref. Value may be null. Decisions are scale, iterate,
hold or kill. Immature/underpowered tests are inconclusive and cannot scale.
Newer results and failed tests remain in history.

The existing release thresholds remain product decisions: this contract does
not approve them, close consent or declare launch readiness.

## Share attribution and Google Analytics (v2, 2026-10-27)

The Measurement Analyst (`engine/attribution.py`) owns the North Star count. It
reads aggregates only, under every rule above. Missing, stale and measured zero
stay different: a count nobody has measured is null with its reason, never zero.

**The North Star: `attributed_new_completers`.** New listeners a week who
arrived through a fan's shared link or clip (`docs/NORTH_STAR.md`). The mechanism
is the 7-day first-touch join in `briefs/2026-10-27-share-attribution.md`, and the
two documents say the same thing:

> A new listener counts as share-arrived when their first touch, stored once on their first visit and never overwritten, carried a valid share token `s` and their first finished show came within 7 days of it; they count in the London week of that first finished show.

A later share link never changes the first touch: someone who first arrived from
search and opened a fan's link two days later counts as untokenised, not
share-arrived. The seven-day boundary is inclusive. A finish one second later does not
qualify. A first finished show means the player
reached the end of a published show; a listener who skips to the end is counted
too, so the number can include a show that was not heard in full. The product mints the token, stores the first touch and runs the
join inside its own source; the export carries only the weekly count. The product
has built the token and the join and has them switched off (full-time
`docs/29-share-count.md`). Until its first export this objective is reported as missing with
the reason "no product export yet". A new listener whose first touch carried
neither a valid token nor a brand post's creative ID never counts, even when they
are probably word of mouth: the export reports them apart as
`untokenised_new_listeners`. A new listener whose first finished show came more
than 7 days after the first visit is in none of the three counts, however they
arrived. Shares made outside Full Time, such as a platform's own clip
tool, are invisible and are never estimated into the number. `shares_created`
counts the tokens minted in the window, so share yield (arrivals per share) can be
read beside the count.

**Brand-post arrivals: `brand_post_new_listeners`.** The same join for a first
touch that carried a brand post's creative ID in `utm_content` (the tag
`growth.py link` adds) and no valid share token. It comes from the same product
export. The total is one row without `creative_id`. The breakdown by creative is
one more row per creative for the same window, carrying `creative_id`, a creative
ID the `CREATIVE_ID` pattern in `growth.py` accepts in full; only this metric may
carry it, the same creative appears once, and a breakdown row is never read as the
total.

**Google Analytics 4 landings: `ga4_landing_new_users` and `ga4_landing_sessions`.**
Google Analytics 4 runs on fulltime.fm (measurement ID `G-W2QL8RKFJ1`, page views
only). The consent banner is live; consent item D7 stays open until a lawyer has checked it.
Since 26 December 2026 it counts only visitors who said yes on the consent banner,
so a later week is never compared with an earlier one.
New users and sessions by session source, medium, campaign and manual ad content
(`utm_content`) are a leading web signal by creative ID: they show which posts sent
people to the site, not who listened. They are web sessions, never listeners. No
code path turns a GA4 row into any `*_listeners` metric, and a test proves it. A
`*_listeners` row whose source or query_ref names Google Analytics in any spelling
(GA4, GA-4, Google Analytics, the measurement ID, the Data API's runReport, or GA or
gtag as a word) is refused at import, by `growth.py metrics` and
`run --observations`, before it reaches history. GA4 numbers never replace
a listening outcome; the What-Works Analyst may use them only as a leading signal
beside the listener counts. `(not set)` traffic is reported as untagged and is
never assigned to a creative. Summing rows is sound here because each new user's
first session, and each session, has exactly one source, medium, campaign and
content within the one window.

**Export shapes.** The product export is a version 1 observation export, as above,
with `attributed_new_completers`, `brand_post_new_listeners`,
`untokenised_new_listeners`, `shares_created` and `sharing_listeners`, and the optional per-creative brand-post rows for
a complete Monday–Sunday London week. A rolling request needs its own exact
seven-day query
(`examples/attribution-export.example.json`, synthetic):

```json
{"schema_version": 1, "product": "fulltime", "observations": [
  {"metric": "attributed_new_completers", "value": 7, "source": "...", "query_ref": "...",
   "window_start": "2026-10-19", "window_end": "2026-10-25",
   "observed_at": "2026-10-26T07:30:00+00:00", "status": "measured"},
  {"metric": "brand_post_new_listeners", "value": 1, "source": "...", "query_ref": "...",
   "window_start": "2026-10-19", "window_end": "2026-10-25",
   "observed_at": "2026-10-26T07:30:00+00:00", "status": "measured",
   "creative_id": "TT_CLASH_CLIP_C01_H01_V1_20261020"}]}
```

The GA4 export is written by the read-only reader (`growth.py ga4 report`,
`engine/ga4.py`) or produced through Control Center
(`examples/ga4-export.example.json`, synthetic):

```json
{"product": "fulltime", "source": "ga4", "property": "G-W2QL8RKFJ1", "query_ref": "...",
 "window_start": "2026-10-19", "window_end": "2026-10-25",
 "observed_at": "2026-10-26T07:30:00+00:00",
 "rows": [{"utm_source": "tiktok", "utm_medium": "organic_video",
           "utm_campaign": "ft_growth_202610", "utm_content": "<creative ID or (not set)>",
           "new_users": 12, "sessions": 14, "engaged_sessions": 9}]}
```

A GA4 export carries exactly these fields. Its window is whole London days, given
as dates, and its last day had ended in London when it was read; the property must
report in Europe/London for its days to be London days. Counts are whole and
non-negative, and engaged sessions never exceed sessions. `utm_content` is a
creative ID, matched in full, or `(not set)`; a file with any other label is
refused, so an exporter folds other campaign labels (another site's tag, an empty
label) into `(not set)` first, but never Google's `(other)` row. One campaign tag
appears once. The property must be Full Time's. Any person-level field (a client
ID, user ID, IP address, email, device ID or similar) or any contact-like value
refuses the whole file. A read Google thresholded (hid small counts), or in which
it folded rows into `(other)`, is not sent at all, as `engine/ga4.py` refuses it:
sent, it would report hidden creatives as untagged or as zero. The shape has no
field to carry that limitation, and a file that adds one is refused.

## Decision report

`engine/attribution.py` computes the fan and brand readings. The protocol
report registers `attributed_new_completers` and `marketing_cash_gbp`.
The brand reading travels in activity, alongside the fan reading and separate
web landings. The fan total is the only listener objective in that report.
The former key `share_arrived_new_listeners` is retired.

For a measured fan total the reason gives the rough interval. It includes
the newest untokenised total for that window only when current and measured.
Other windows, per-creative rows and GA4 never supply the fan total.
An invalid listener row for the exact window fails validation. A bad row
from a different week cannot block the current one. A clean runner without
private history reports missing readings.

## The interval rule

Weekly counts are treated as Poisson. A measured count is
reported with a rough 95% interval: the count plus or minus twice its square root,
the low end floored at zero, both to one decimal (0.5 to 9.5 at 5; 35.0 to 63.0 at
49). Each arm's exposure (what it had to earn its count, such as its number of
posts) is recorded beside its count. Two arms are compared with
z = (a - r * b) / sqrt(r * (a + b)), where r is arm a's exposure over arm b's: the
conditional test for two Poisson counts, which scales by exposure and is
z = (a - b) / sqrt(a + b) when exposure is equal. A difference is called only when
z is 2 or more in size, and z is shown cut toward zero at two places, so a shown z
never crosses the bar. A result from fewer than 20 events per arm is directional
only. The learning register (`engine/learning.py`) applies this bar: a claim is
confirmed only when it was pre-registered, overlaps no other test, ran at least two
matchweeks, has at least 20 events per arm and z of 2 or more in its favour; it is
refuted on the same bar with z of 2 or more against it; and it shows no difference
on the same clean bar when the planned matchweeks have passed with z under 2 in
size. Anything else is directional. The definition, the pre-registered flag and the
planned matchweeks are frozen at the first observation, and a test once marked
overlapping stays so: a later change is refused, because a changed experiment needs
a new ID. Reading the register recomputes every status, z, interval and reason from
its evidence and refuses one that does not match.
