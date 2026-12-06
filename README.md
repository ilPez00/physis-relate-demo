# The world changes. Physis knows why. — a provenance-carrying graph, queryable in Cypher

This repository is the entry for the **Relate by Neo4j Hackathon** ("Context,
connected", deadline 2026-12-11 18:00 PST).

It contains a **projection of an append-only observation log through a fold
with an admission boundary**, exported as a Cypher 25 script that Relate
executes. Every node and edge carries the evidence that established it, so
the graph can answer the question a plain tree import cannot:

> **who established this fact, when, and is it still valid?**

## What connects to what

A synthetic, deterministic demo world (committed fixture — no real business
data): a depot, a fabrication printer, two freight runs, the cargo they
require, and live-format hazard context.

- `printer -RUNS-> job -REQUIRES-> item <-STOCKED_AT- location` — a
  **three-hop cross-domain chain**, each edge citing the observation seq
  that established it (`provenance`).
- Declared temporal windows ride the export as `valid_from` / `valid_until`:
  a query at 2026-11-15 admits the November freight run and excludes the
  December one.
- **Refusals are records, not silence**: declarations with no measured lane
  stay in the log as named contradictions. The graph holds zero `CAUSES`
  edges — causation cannot be fabricated, and the transcript shows the
  engine refusing exactly that.

## Zero to first graph

```sh
./run.sh            # installs Relate if missing, loads world.cypher, runs the demo queries
```

What you will see (also recorded in `transcript.txt`):

- every node carrying `evidence_seqs`, `seq_first`, `seq_last`;
- every edge carrying `confidence` and `provenance` (the citing seqs);
- the multi-hop query with per-hop provenance;
- an as-of read that splits November from December freight;
- zero CAUSES edges, with the refusal visible in the log.

## Related

- [physis-evidence](https://github.com/ilPez00/physis-evidence) — the
  evidence log that never rewrites history: the append-only core these
  world exports come from (Rust, Apache-2.0, 172 tests).

## How the graph was made (and why that matters)

The upstream engine (Physis — private repository) observes a file tree,
replays pinned external payloads, and declares cross-domain facts through a
single canonical surface. An admission boundary judges each declaration:
measured lanes are admitted, unmeasured ones are refused **by name**. The
resulting world — entities, typed relations, evidence windows — is exported
by `physis export-relate` as deterministic Cypher 25. Physis writes the
graph; **Relate executes it**. There is no hidden coupling, no server to
run, no signup.

Judges need only this repository and [Relate](https://relatedb.ai):
clone, `./run.sh`, and the queries in the transcript run against the
committed `world.cypher` byte-for-byte.

## Honest limits

- Relate keeps the working set in RAM: export a subgraph, not a whole
  world. Scope drops are counted in the export summary, never silent.
- The projection is a snapshot: it carries `exported_at_seq` and answers
  taken later are labelled `stale_by_seqs`, never silently fresh. There is
  no live sync, and this demo does not pretend one.
- The pinned payloads are captured artifacts (URLs + sha256 in
  `PAYLOADS.md`); the capture itself is not an engine measurement.
- The fixture's prose does not derive relations: the chain is declared and
  judged by the fold — the transcript shows exactly what was admitted and
  what was refused.

## Regeneration

`world.cypher` and `transcript.txt` are recorded from the committed fixture
and verified byte-for-byte against an expected transcript in the upstream
repo's CI-style check. Editing them to make a check pass is how a demo rots;
regeneration is a single deterministic command upstream.
