# Brief for full-time: share links that can be counted (27 October 2026)

**Updated 26 December 2026. Items 2 to 5 are built in full-time and switched
off** (full-time pull request 163, `docs/29-share-count.md`). The share button
of item 1 has been on Today since 30 December 2026. It sends a plain link while
counting is off, so no link carries a token yet. The preview of
item 6 is live. The consent banner of item 7 is live, and counsel has not
checked it. Product owns the
player, first-touch join and aggregate export. Growth owns the
[reader and its tests](../docs/SHARE-READINESS.md). This handoff grants
no permission to collect data, post or launch.

## Why

The [North Star](../docs/NORTH_STAR.md) counts new listeners who finish
their first show after a fan shares a link or clip. A brand campaign tag
cannot prove a fan shared it. The count stays unknown until Product can
reconcile a fan token to that first finish without exporting any identity.

## What to build

1. **A share action on every edition.** Use the phone's own share sheet from the player and from Today. Each share mints a token `s`, stored server-side: the token (random, unguessable), a hashed anonymous sharer ID, `drop_id`, `pundit`, the asset type (show, clip or card), the target app if the share sheet reports it, and the time created. The shared URL keeps today's deep link: `https://fulltime.fm/?drop=<drop>&pundit=<pundit>&s=<token>`.
2. **The recipient lands on that AI Pundit's show** and may preview it. The shared choice never overwrites the recipient's own saved AI Pundit (brand system rule).
3. **First touch, stored once.** On a new anonymous identity's first visit, keep `s` and the `utm_*` tags with the landing time. Never overwrite them: a later share link does not change the first touch, so someone who first arrived from search and opened a fan's link two days later is untokenised, not share-arrived.
4. **The join, inside the product's own data.** MEASUREMENT.md states the same rule in the same words:

   > A new listener counts as share-arrived when their first touch, stored once on their first visit and never overwritten, carried a valid share token `s` and their first finished show came within 7 days of it; they count in the London week of that first finished show.

   - share-arrived new listener: as above. A first finished show is actual playback completion, not a switch or a load;
   - brand-post new listener: the same join for a first touch carrying a `utm_content` creative ID and no valid `s`;
   - untokenised new listener: a new finished listener whose first touch carried neither a valid `s` nor a creative ID;
   - a new listener whose first finished show came more than 7 days after the first visit is in none of the three, however they arrived.
5. **A weekly aggregate export.** Supply `attributed_new_completers`,
   `brand_post_new_listeners`, `untokenised_new_listeners` and `shares_created`
   in the [version 1 contract](../MEASUREMENT.md). Use whole London weeks
   from Monday to Sunday. Capture after the week closes, include a versioned
   `query_ref` and use an authenticated, read-only delivery. A brand creative
   breakdown may carry `creative_id` beside the brand total. All other rows
   omit it. No raw token, device, contact, identity or event leaves Product.
6. **Per-edition share previews.** Open Graph title and image per edition, so a shared link shows the AI Pundit and the match, and the missing glyphs on the published share image are fixed.
7. **Close D7 before the first public post.** PostHog and Google Analytics consent, with counsel's check as `docs/11-legal.md` requires. Ruling (Krish, 2026-10-27): organic brand posts may recruit pilot testers before release, per take, once D7 is closed.

## Acceptance evidence

Use the [synthetic cases](../tests/fixtures/share-readiness.json). Keep
all identities and raw event checks inside Product.

1. Share from device A and open on B. Play an approved published show to
   its actual media end. Verify one `listen_completed` outcome and one
   new listener in the London week of completion. A clip ending on its
   own cannot qualify.
2. Replay, resume and duplicate the completion. Add a prior completer,
   bot, link preview, incomplete play and a paused switch. The mixed batch
   still has one new listener. Two distinct eligible recipients of a
   single fan token can count twice.
3. Test competing sources, a finish exactly seven days after the first
   visit, one second later, and a finish across London midnight on Sunday.
   Check that a valid fan token wins over a brand tag. Never infer a join
   across devices or collect analytics after refusal.
4. Reconcile to a direct count for the same dates. A successful query with
   no matches must report a measured zero. Missing or incomplete coverage
   stays unknown. A second day of signed-in play is a separate return
   measure and cannot increase the first-listen count.
5. Hand off only the approved aggregate, its capture time and query version.
   Check that Growth reads the same total and window and that the same
   file delivered twice leaves one version.

## Not asked

No new paid link service or SaaS: native links are enough, and paid link tooling would be an owner decision. No change to the shows, the AI Pundits or the release bar.
