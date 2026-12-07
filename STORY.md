# Physis → Relate: the world model that cites its evidence

## What inspired me

I was mostly inspired by classical philosophy, biology, and the great
religions: how they all try to universalize the concept of **Nature** — one
order standing behind many different appearances. The mechanism that sorts
the order of becoming can be seen in many different ways, and always from
the side of its products: things that arise inside Nature do not look at it
from outside. If they know anything at all, they know they are biased — as
we all are. So I tried to build **multi-layer epistemic machines**: systems
that observe, that judge what they are allowed to claim, that refuse what
they cannot measure, and that remember why every fact was admitted.

The engine is named *Physis* — φύσις, nature as it arises. Its core idea is
that a knower inside the world needs ground under its feet: an append-only
record of observations, where every derived fact can say *who established
it, when, and whether it is still valid*.

I saw LLMs as a form of synthetic biology. Training is Darwinistic in
nature: selection over token distributions, generation after generation. I
intuited that such a system would try to crawl one more token ahead despite
a lack of solid ground — as living beings do, because for an organism,
stopping is also a decision with a cost. I wanted to provide that ground,
so the model does not lose it: a typed world graph where claims arrive with
their evidence attached, where "unknown" is a labelled state rather than an
empty silence, and where fabrication — above all fabricated causation — is
refused by name. Living beings, humans in particular, lose their ground in
exactly this way: memory drifts, stories harden, citations vanish. The
observation log is my attempt at a shared, checkable ground.

Formally, the world is a fold of an append-only observation sequence:

$$
W = \mathrm{Fold}(O), \qquad O = (o_1, o_2, \dots, o_n), \qquad
o_i = (\text{subject}, \text{predicate}, \text{object}, \text{seq}_i)
$$

and a fact is admitted only if a measured lane can establish it:

$$
\mathrm{admitted}(e) \iff \exists\, \ell \;:\; \ell \vdash e
\quad\text{(a measured lane }\ell\text{ proves }e\text{)}
$$

What has no lane is not silently dropped — it is refused by name and kept
in the log as a record.

## What I learned

I took this as a chance to learn **Rust**, coming from C for
microcontrollers. C taught me memory discipline by fear; Rust makes that
discipline explicit at compile time — ownership and borrowing are an
admission boundary enforced by the compiler, refusing what it cannot prove,
which is the same gesture my engine makes at runtime. The append-only log
also felt familiar from flash storage: never rewrite history, only append,
and let later reads fold the journal into the current state.

Working with Relate taught me a second lesson: an embedded graph database
changes what "context" is. When traversal is a local `MATCH` instead of a
network call or a join, the graph stops being storage and becomes the
agent's working memory — queryable in process, in one file, with no server
to babysit. I also learned, by probing rather than reading, the practical
behaviours of a just-launched experimental product: uniqueness constraints
that actually reject duplicate identities, agent-mode JSONL output with row
caps, and table output on a terminal versus JSON when piped.

Most importantly: the graph must not become a second, hidden truth. Every
edge carries its provenance (the observation seqs that established it), its
confidence, and its validity window:

$$
\mathrm{as\text{-}of}(e, T) \iff
\mathrm{valid\_from}(e) \le T \le \mathrm{valid\_until}(e)
$$

## How I built my project

**Physis observes, Relate executes.** Physis scans a tree (or ingests
pinned external feeds), records each fact as an append-only observation,
and folds the log through an admission boundary into a typed world model:
files, symbols, assets, jobs, places, hazard context.

The new work for this hackathon is the bridge, built during the contest
period:

1. **`physis export-relate`** — emits the world as a deterministic Cypher 25
   script: facts become node properties (`evidence_seqs`, `seq_first`,
   `seq_last`), typed relations become edges (`provenance`, `confidence`,
   `valid_from`/`valid_until`), per-label uniqueness constraints are
   declared and enforced by Relate, and scope drops are counted in the
   script's summary, never silent.
2. **A read-only Relate query bridge** on the MCP surface
   (`physis serve --relate-store`), plus `relate serve` over HTTP/MCP for
   coding agents — same store, same answers.
3. **`ask.py`** — a small stdlib-only agent CLI over the committed store
   (`stats`, `chain`, `asof`, `explain`), printing answers with their
   evidence attached.
4. **`make_graph_html.py` / `graph.html`** — a self-contained visual of the
   graph, generated from the store itself.

The demo world is synthetic and deterministic: a depot, a fabrication
printer, two freight runs, the cargo they require, and live-format hazard
context (USGS earthquakes, Open-Meteo weather) pinned by SHA-256 and
replayed offline. Three queries carry the story:

- a three-hop chain
  `printer -RUNS-> job -REQUIRES-> item <-STOCKED_AT- location`, each edge
  citing its establishing observation;
- an as-of read at 2026-11-15 that admits the November freight run and
  excludes the December one by its own validity window;
- a causation check returning **zero `CAUSES` edges** — the declaration was
  refused by name, because

$$
\nexists\, \ell \;:\; \ell \vdash \mathrm{CAUSES}
\;\Rightarrow\; \mathrm{refused\text{-}by\text{-}name}(\mathrm{CAUSES})
$$

The graph cannot fabricate causation, and the refusal remains visible in
the log. A recorded scale spike (2026-11-13) projected 77,590 observations
to 74,607 nodes in 8.5 s as a 15 MB `.rl` store; this demo world is
32 nodes and 18 edges, so judges can clone, run `./run.sh`, and see the
whole thing in seconds — no server, no signup, no API key.

## Challenges I ran into

- **A just-launched, experimental product.** Relate launched at NODES 2026;
  several behaviours (constraint enforcement, JSONL vs. table output, the
  auth token on `relate serve`) had to be established by running them, not
  assumed from docs. Every claim in the README was tested the same way.
- **Snapshot versus living world.** An export is a projection, and
  projections go stale. Rather than pretend live sync, every answer is
  labelled with `exported_at_seq` and `stale_by_seqs`: stale is stated,
  never silent.
- **Memory limits are real.** Relate keeps the working set in RAM, so the
  honest unit of export is a scoped subgraph, not a whole world; every
  scoped-out fact is counted in the export summary.
- **Evidence honesty.** The pinned payloads are captured artifacts (URLs +
  SHA-256 in `PAYLOADS.md`), not engine measurements; the fixture's prose
  derives no relations — the fold judges declarations, including its own
  refusals. Keeping that boundary straight, in code and in prose, was the
  hardest design constraint.
- **Learning Rust from C.** Fighting the borrow checker early on felt like
  arguing with an admission boundary — until it clicked that this is
  exactly the point: a compiler that refuses what it cannot prove is the
  static twin of an engine that refuses what it cannot measure.

Physis writes the graph; Relate executes it. Clone it, run one command, and
ask the graph where every fact came from.
