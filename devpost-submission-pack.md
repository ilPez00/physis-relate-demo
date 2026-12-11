# Devpost form fields — paste-ready (Relate by Neo4j, deadline 2026-12-12 03:00 CET)

Generated 2026-12-07 from SUBMISSION.md @ 42994e0. The final submit click
is the operator's; nothing here submits anything.

Note 2026-12-11: the upstream engine is PUBLIC —
https://github.com/ilPez00/physis-engine (Apache-2.0, v1.11.0, contains
`export-relate`, the declare fixture tests, and `demos/world-demo.sh`).
The prior-work paste below says "(private)" — that is stale; use the
updated paste in SUBMISSION.md instead.

Note 2026-12-11 (2): SUBMISSION's scale bullet now leads with the
judge-runnable `code-world.rl` (22,378 nodes / 160,705 edges — the public
engine observing its own source). If you copied the About paste before
this, regenerate it from SUBMISSION.md.

## Project name (300 chars max)
Physis → Relate: the world model that cites its evidence

## Elevator pitch (200 chars max)
An evidence engine exports a world model into Relate: every edge cites
the observations that established it, as-of reads are data, and the
graph cannot fabricate causation.

## About the project (paste SUBMISSION.md sections:
   "What connects to what", "Judges: clone, run, see the graph",
   "Engineering rigor (measured, public record)")

   Note 2026-12-08: the rigor section now ends with the live-world
   demo receipt (v3) — ingest receipts for live USGS/ECB feeds, a
   kind-scoped natural-language quake question answered from the
   ingested world, a projection labelled "PREDICTED, unverified", and
   the abstention on a missing prop. Regenerate the paste if you
   copied it before this date.
   Note 2026-12-08 (judge's pass): the protocol link now points at
   physis-evidence (physis-core's benchmark path 404s — the core repo
   is marked superseded), and the three retrieval fixes are cited via
   the public receipts, not private PR numbers a judge cannot open.
   Regenerate the paste again if you copied before this pass.

## GitHub repo link
https://github.com/ilPezz00/physis-relate-demo
(NB: verify the exact case — ilPez00 — before pasting; the link below
is copied from `git remote -v`:
https://github.com/ilPez00/physis-relate-demo )

## Video link
demo.mp4 is committed in the repo (69 s, narrated, shows verbatim
./run.sh output). Upload to an unlisted YouTube link first; paste that
URL here. (Operator action — no login-free upload path exists.)

## Images
- docs/graph.png (interactive graph visual)
- docs/explorer.png (live WASM explorer screenshot)

## "Does your project use AI?" field (paste)
Developed with AI coding assistants under the author's direction; all
output is verified by running it (transcript.txt). No LLM runs in the
demo's runtime path.

## Prior-work field (paste)
Builds on the author's pre-existing Physis engine, published during the
contest period at github.com/ilPez00/physis-engine (Apache-2.0, v1.11.0).
All Relate work — export-relate emitter, Relate query bridge (2026-11-14),
demo fixture, entry repo, demo video (2026-12-06/07) — was created during
the contest period; only that work is submitted for judging.

## "Is your project open source?" field
Yes — Apache 2.0 (LICENSE in the repo).

## Pre-submit checklist (operator)
- [x] repo link resolves logged-out — verified 2026-12-08 (HTTP 200)
- [x] live explorer loads: https://ilpez00.github.io/physis-relate-demo/ (HTTP 200)
- [x] name 56/300 chars, pitch 172/200 chars, all three pasted
      SUBMISSION.md sections present, both images resolve on the public
      repo, demo.mp4 committed (1.3 MB) — mechanically verified 2026-12-08
- [ ] demo.mp4 uploaded to unlisted YouTube; link plays logged-out
- [ ] the three images upload and render on the Devpost preview
- [ ] submit
