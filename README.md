# The world changes. Physis knows why. — a provenance-carrying graph, queryable in Cypher

[![demo-check](https://github.com/ilPez00/physis-relate-demo/actions/workflows/demo-check.yml/badge.svg)](https://github.com/ilPez00/physis-relate-demo/actions/workflows/demo-check.yml)

This repository is the entry for the **Relate by Neo4j Hackathon** ("Context,
connected", deadline 2026-12-11 18:00 PST).

It contains a **projection of an append-only observation log through a fold
with an admission boundary**, exported as a Cypher 25 script that Relate
executes. Every node and edge carries the evidence that established it, so
the graph can answer the question a plain tree import cannot:

> **who established this fact, when, and is it still valid?**

> Full story — inspiration, what it does, how it was built, challenges,
> accomplishments, what's next: [STORY.md](STORY.md)

## For judges — the checklist

- **Clone, run, see the graph — no questions asked.** The repo is public;
  `./run.sh` installs Relate if missing, rebuilds the store from
  `world.cypher`, and answers all three demo queries. No signup, no server,
  no account.
- **Relate mode: single file.** The persistent store is committed at the
  repo root — [`demo.rl`](demo.rl) (73 KB) — and `world.cypher` is the
  source script that rebuilds it: the rebuilt store answers byte-identical
  queries, which CI checks on every push. Why this mode fits:
  [How it uses Relate](#how-it-uses-relate).
- **Relate actually runs here — this is not a prompt-only entry.**
  `./run.sh` executes the Relate CLI in process (`relate query --database
  demo.rl`), `ask.py` and `mutate_demo.sh` query and mutate the same
  committed store, and CI (`demo-check`) reruns the rebuild and checks the
  answers byte-for-byte on every push. No LLM is in the demo's runtime path.
- **Demo video: 69 seconds** (within the 1–2 minute guideline) —
  [`demo.mp4`](demo.mp4), narrated, showing the verbatim output of
  `./run.sh`; direct MP4 for embedding:
  <https://ilpez00.github.io/physis-relate-demo/demo.mp4>.
- **Scale, for real:** [`code-world.rl`](code-world.rl) — the engine's
  world model of its own source: 22,378 nodes, 160,705 relations, the
  same provenance on every edge, regenerable from the public engine.

- **The engine itself is public.**
  [physis-engine](https://github.com/ilPez00/physis-engine) — Apache-2.0,
  v1.11.0, the exact version that produced this store — carries
  `physis export-relate`, the declare tests behind this fixture, and
  [`demos/world-demo.sh`](https://github.com/ilPez00/physis-engine/blob/main/demos/world-demo.sh),
  the live-feed harness from the rigor receipts.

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

## How it uses Relate

- Mode: **single file** — `demo.rl` (a Relate `.rl` store committed in this
  repo); `world.cypher` is the source script `./run.sh` loads to rebuild it.
- Why this mode: one file travels with the repo — judges clone, run, and
  inspect the exact graph with no server, signup, or account. In-memory
  would vanish at exit; a directory adds moving parts for zero gain here.
- What the graph models: entities observed by Physis (files, symbols,
  assets, jobs, places, external hazard feeds) and typed relations between
  them; every node and edge carries the observation seqs that established it.

## Where the data lives

`demo.rl` in the repo root — the committed persistent store. `./run.sh`
recreates it from `world.cypher`; compare with `transcript.txt`.
`graph.html` is a visual rendering of the same store (regenerate with
`python3 make_graph_html.py`); click a node there to inspect its edges and
provenance.

Measured here (2026-12-07, Relate v1.5.0): individual demo queries answer
in ~1–2 ms (`relate --timings`).

## A second world: the engine observing itself

`demo.rl` is the synthetic fixture. This one is real:

- [`code-world.rl`](code-world.rl) (11 MB, built with Relate v1.5.0) is the
  world model of [physis-engine](https://github.com/ilPez00/physis-engine)
  itself, at commit `996bdc8`: 917 files observed → **22,378 nodes,
  160,705 relations, 0 scope drops** — `MAY_CALL` 107,645 · `CALLS` 24,845 ·
  `DEFINES` 15,105 · `IMPORTS` 5,285 · `DERIVED_FROM` 4,301 ·
  `DEPENDS_ON` 480.
- Same provenance discipline, on the tool's own code — the export module
  that produced this store describes itself:

```sh
relate query --database code-world.rl -c \
  "MATCH (f:FILE)-[d:DEFINES]->(s:SYMBOL) WHERE s.name CONTAINS 'export_relate'
   RETURN f.name, s.name, d.provenance LIMIT 3"
# → file:apps/physis-cli/src/export_relate.rs, symbol:…::ExportOpts,
#   provenance [186094]
```

- Regenerate it from the public engine (v1.11.0, Apache-2.0):

```sh
git clone https://github.com/ilPez00/physis-engine && cd physis-engine
cargo build --release -p physis-cli
./target/release/physis observe . --exclude vendor --exclude .git
./target/release/physis export-relate --out code-world.cypher
relate query --database code-world.rl < code-world.cypher
```

  The script is deterministic for the same tree and commit (world revision
  `d2a70c50cc3d1356`); the `.rl` embeds a per-build store id, as with the
  demo. Load takes ~2 min on a weak 4-core box; queries answer in ~1 s
  there.

## Ask it like an agent

```sh
python3 ask.py stats                      # 32 nodes · 18 edges · 0 CAUSES
python3 ask.py chain                      # 3-hop chain with per-hop provenance
python3 ask.py asof 2026-11-15            # temporal read
python3 ask.py explain "printer:voron"    # one node + its edges + evidence
```

Or serve the same store read-only to a coding agent over HTTP/MCP:
`relate serve --database demo.rl --http 8899 --read-only` (first start
prints an auth token), or `--mcp stdio`. Tested 2026-12-07: the MCP
surface answers `initialize` and lists the read-only tools `read_cypher`
and `get_schema`.

Live-store behaviour on a copy — MERGE a new fact, watch the as-of window
admit it late, and see a duplicate identity rejected:
`./mutate_demo.sh` (the committed `demo.rl` is never touched).

In your browser, no install: [`docs/index.html`](docs/index.html) loads
Relate v1.5.0 as WebAssembly (from jsDelivr), seeds an in-memory database
with `world.cypher`, and runs the demo queries — preset buttons plus an
editable Cypher box. Serve locally with
`python3 -m http.server --directory . 8000` and open `/docs/`, or use
the live deployment: <https://ilpez00.github.io/physis-relate-demo/>

Demo video: `demo.mp4` (69 s, narrated) — also linked from the Devpost entry.

## Why this is not just a graph import

- **Refusals are data.** Most imports show what was loaded; this graph also
  shows what was refused, by name, and why (zero `CAUSES` edges).
- **Time is on the edges.** Validity windows make as-of answers a query,
  not a disclaimer.
- **Staleness is labelled.** A snapshot that hides its age is a liability;
  every answer here carries `exported_at_seq`.
- **Constraints bite at write time.** Duplicate identities are rejected by
  Relate, not papered over at read time (`./mutate_demo.sh` proves it).
- **Deterministic rebuild.** The committed `world.cypher` regenerates a
  store whose query answers are byte-identical to `transcript.txt` — CI
  (`demo-check`) runs exactly that on every push. The `.rl` file itself
  embeds a per-build store id (180 bytes, three places) that varies between
  builds; the graph content does not.

## Contest disclosures

- **Prior work:** builds on the author's pre-existing Physis engine,
  published during the contest period at
  [ilPez00/physis-engine](https://github.com/ilPez00/physis-engine)
  (Apache-2.0, v1.11.0). All Relate work submitted here — the
  `export-relate` emitter, the Relate query bridge, this demo fixture and
  repo — was created during the contest period (from 2026-11-14). Only
  that work is entered for judging.
- **AI use:** developed with AI coding assistants under the author's
  direction; every command in this repo was run and verified by the author
  (see `transcript.txt`). No LLM is in the runtime path of the demo.
- **License:** Apache-2.0 (see `LICENSE`). Relate itself is Apache-2.0 (Neo4j).

## Related

- [physis-engine](https://github.com/ilPez00/physis-engine) — the engine
  itself: observe → append-only log → fold with admission boundary →
  `export-relate`. Public, Apache-2.0, v1.11.0.
- [physis-evidence](https://github.com/ilPez00/physis-evidence) — the
  evidence log that never rewrites history: the append-only core these
  world exports come from (Rust, Apache-2.0, 172 tests).

## How the graph was made (and why that matters)

The upstream engine — [Physis](https://github.com/ilPez00/physis-engine),
public and Apache-2.0 (v1.11.0, the version that produced this store) —
observes a file tree, replays pinned external payloads, and declares
cross-domain facts through a single canonical surface. An admission boundary judges each declaration:
measured lanes are admitted, unmeasured ones are refused **by name**. The
resulting world — entities, typed relations, evidence windows — is exported
by `physis export-relate` as deterministic Cypher 25. Physis writes the
graph; **Relate executes it**. There is no hidden coupling, no server to
run, no signup.

Judges need only this repository and [Relate](https://relatedb.ai):
clone, `./run.sh`, and the queries answer exactly as recorded in
`transcript.txt` (the rebuilt `.rl` embeds a per-build store id; the
answers do not change).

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
and verified against an expected transcript in the upstream repo's
CI-style check (the answers match byte-for-byte; the `.rl` store id does
not and need not). Editing them to make a check pass is how a demo rots;
regeneration is a single deterministic command upstream.
