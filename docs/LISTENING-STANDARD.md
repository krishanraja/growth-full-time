# Listening quality before growth production

Ruling (Krish, 2026-10-22): the Reporter audition B is the reference for a faster, natural and opinionated product delivery. Apply this learning to both the product and growth repositories. This is a direction for production, not a claim that an unheard full episode passed.

The product owns the canonical [spoken production and listening standard](https://github.com/krishanraja/full-time/blob/main/docs/24-listening-standard.md). Read it there: it is in force and it changes. Since 28 December 2026 The Reporter tells one match as one story in one to three minutes, and Krish has said the published 19 October show is hard to enjoy and follow.

## What changes in this engine

- Choose a take a fan would argue with or send on. Formal accuracy alone does not make a clip enjoyable. Do not ask a caption to rescue dull audio.
- Reuse the exact published performance and transcript. A fast, expressive advertisement linked to a stiff product edition overpromises the first listen.
- Listen to the whole source edition before selecting excerpts. Judge its opening, natural wording, point of view, pace, emphasis and ending. Technical decode, transcript fidelity and loudness checks are necessary but do not certify enjoyment.
- Record a human listening verdict separately from technical checks. A short audition marked closer does not approve a full episode, a new persona or a promotional release.
- In private creative review evidence, name the actual source edition/audio version, exact quote, in/out times, listening verdict and unresolved holds. If listening evidence is missing, hold the creative review rather than call it ready. The engine reads the record below; without it, no verdict on the clip counts toward ready.
- Share the persona's own take. Reporter is brisk and wry; Gaffer clipped and candid; Numbers Guy curious and animated; Romantic emotionally invested; Doomer conversational deadpan; Wind-Up gleeful and teasing. These are separate performances, not one host with changed labels.

## The listening record

One private file per audio file: `local/listening/<audio SHA-256>.json`. The SHA-256 is the edition's `audio_sha256` in the clip's render receipt, so one record covers every clip cut from that edition. For a match ad it is the finished ad's own SHA-256. A synthetic example:

```json
{
  "schema_version": 1,
  "audio_sha256": "aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa",
  "edition": "synthetic-drop, The Reporter",
  "listener": "person",
  "heard": "whole",
  "heard_on": "2026-11-01",
  "verdict": "pass",
  "words": "What the listener said, in their own words.",
  "holds": []
}
```

`listener` is `owner` (Krish) or `person`; a model or a technical check never counts. Anything but `whole`, `pass` and an empty `holds` keeps the check unpassed, and a pack that claims it anyway is refused (`engine/listening.py`). Write a record only from what a person actually said after listening. The file says who listened; it cannot prove it.

## Boundaries that still apply

No new paid generation, video or channel publication follows from this standard. Keep release, verified brand identity, consent, exact edition links and the gate that applies: the per-take gate for one AI Pundit's clip, four published AI Pundits for a whole match (AGENTS.md). A single improved Reporter cannot be sold as a ready six-persona experience.

Locked fictional advertising dialogue and casting remain protected. The prior remote-switch concept must retain its separately approved text, characters and performance-review sequence. Product uncertainty rules do not retroactively rewrite fictional satire; satire is not evidence that the live product already performs that scene.

## Execution order

The product goes first: a Reporter show under the 28 December brief that Krish approves, then the other five voices. When enough editions genuinely pass and existing growth gates are satisfied, extract exact published clips. Compare two honest hooks and track completed listens, return listens and voluntary sharing. No invented audience proof or public quality guarantee.
