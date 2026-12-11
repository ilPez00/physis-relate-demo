# Devpost submission — ready to paste

Devpost project name: **Physis → Relate: the world model that cites its evidence**

## Elevator pitch (short)

Physis is an evidence engine: it observes a world (files, machines, feeds),
records every fact as an append-only observation with provenance, and folds
that log into a world model through an admission boundary that refuses what
it cannot measure. `physis export-relate` projects that world into a Cypher
25 script that Relate executes — so the graph that AI agents query carries
its own evidence: who established each fact, when, and whether it is still
valid.

## What connects to what

A synthetic, deterministic demo world: a depot, a fabrication printer, two
freight runs, the cargo they require, and live-format hazard context
(USGS earthquakes + Open-Meteo weather, pinned by sha256, replayed offline).

- `printer -RUNS-> job -REQUIRES-> item <-STOCKED_AT- location` — a
  three-hop cross-domain chain; every edge cites the observation seqs that
  established it (`provenance`), carries `confidence`, and declared edges
  carry `valid_from` / `valid_until`.
- As-of reads: at 2026-11-15 the November freight run is admitted and the
  December one excluded — temporality is data, not a disclaimer.
- Zero `CAUSES` edges: the engine's admission boundary has no measured lane
  for causation, so the declaration is refused **by name** and the refusal
  is kept in the log. The graph cannot fabricate causation.
- Every answer labels how far the world has moved since the export
  (`exported_at_seq`, `stale_by_seqs`) — stale is stated, never silent.

## Judges: clone, run, see the graph

```sh
git clone https://github.com/ilPez00/physis-relate-demo
cd physis-relate-demo
./run.sh
```

`run.sh` installs Relate if missing, loads `world.cypher`, and runs the
three demo queries (three-hop chain with per-hop provenance, the as-of
split, and the zero-CAUSES refusal check). `transcript.txt` records the
expected output. No signup, no server, no account — Relate runs in process.

## Links

- Repo: https://github.com/ilPez00/physis-relate-demo (topic: `relate`)
- Live browser explorer (Relate WASM, no install):
  https://ilpez00.github.io/physis-relate-demo/
- Demo video (69 s walkthrough; direct MP4 for Devpost embedding):
  https://ilpez00.github.io/physis-relate-demo/demo.mp4
- Relate: https://relatedb.ai — physis writes the graph, Relate executes it.

## Checklist mapping

- [x] Project description: use case + what connects to what (above / README)
- [x] Public GitHub repo with README (clone → run → graph, no questions)
- [x] Repo tagged `relate` (+ `relatedb`, `relate-neo4j-hackathon`)
- [x] Demo video: `demo.mp4` (69 s, narrated; slides show verbatim output of
      `./run.sh` and the three queries) committed in the repo. Upload to a
      login-free link (e.g. unlisted YouTube) for the Devpost field.
- [ ] Devpost form fields — paste the sections above; add the prior-work and
      AI-use disclosure lines (below). Final submit click is the operator's.
- [ ] Images for the Devpost images field: `docs/graph.png` (interactive graph
      visual) and `docs/explorer.png` (live WASM explorer screenshot) in repo.


## Engineering rigor (measured, public record)

The engine behind the export is benchmarked, not asserted. The four-arm
protocol ([physis-evidence](https://github.com/ilPez00/physis-evidence),
`benchmark/PROTOCOL.md`) measures
architecture-discovery question answering over the same repo and revision:

- LLM agent loop: 2/2 full answers (~5–9 min, dozens of tool calls)
- structural-graph arm: 1 full / 2 partial / 5 miss, never abstaining
- **Physis pipeline: 4 full / 3 partial / 2 miss, 0 abstentions, ~43 s,
  2 tool calls** (mxbai-embed-large, body-content world, weighted fusion,
  semantic lead)
- combined arm: inherits the structural arm's misses

Five negative controls (questions about subsystems that do not exist,
absence-proven before any run) all abstain after the absence lane — the
pipeline refuses to guess about what it cannot see, and the one recorded
failure mode (confident answers about absent subsystems) was measured,
replicated independently, and fixed inside the contest period. Every claim
above is scored by a mechanical scorer from raw run artifacts, with the
ground truth pre-registered before any run.

The same engine ingests live public feeds with honest receipts — the
demo run of 2026-12-08 (receipt: `physis-evidence/benchmark/launch/
world-demo-receipt3.txt`) ingested USGS earthquakes and ECB exchange
rates while two other feeds were down; the degraded run prints the
down source and completes with what was actually measured. Over that
world: a natural-language question answers from the ingested data
("which earthquakes were recorded near california" with a geo scope
returns live USGS quakes), a steady-state projection is emitted with
its epistemic label ("held steady over 24h — PREDICTED, unverified"),
and a projection over a property no observation carries abstains
instead of guessing. Three retrieval bugs found by that run were each
fixed with a measured test inside the same day; the receipts (v3–v5)
and the fixed search behavior are part of this submission's public
record in physis-evidence.

## Honest notes for the submission form

- The upstream engine (Physis) is public —
  [ilPez00/physis-engine](https://github.com/ilPez00/physis-engine),
  Apache-2.0, v1.11.0, the exact version that produced this store. It
  carries `physis export-relate`, the declare tests behind this fixture,
  and `demos/world-demo.sh` (the live-feed harness). The entry ships the
  exported graph + loader, which is the artifact judges need; the pipeline
  that produced `world.cypher` is deterministic and re-runnable upstream.
- Prior work (paste into form): "Builds on the author's pre-existing Physis
  engine, published during the contest period at
  github.com/ilPez00/physis-engine (Apache-2.0, v1.11.0). All Relate work —
  export-relate emitter, Relate query bridge (2026-11-14), demo fixture,
  entry repo (2026-12-06) — was created during the contest period; only
  that work is submitted for judging."
- AI use (paste into form): "Developed with AI coding assistants under the
  author's direction; all output verified by running it (transcript.txt).
  No LLM in the demo's runtime path."
- Judge-runnable scale (this entry): `code-world.rl` — the public engine
  observing its own source: 917 files → 22,378 nodes, 160,705 relations,
  0 scope drops; queries ~1 s on a weak 4-core box. Earlier recorded spike
  (2026-11-13, private session notes — not re-run): 77,590 observations →
  74,607 nodes in 8.5 s. This demo world — the artifact judges run — is 32 nodes,
  18 edges, 0 scope drops, 15 per-label uniqueness constraints (verified
  enforced by Relate v1.5.0 — a duplicate identity is rejected, not
  silently merged).
