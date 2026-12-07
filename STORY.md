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

## What it does

`physis-relate-demo` is the contest entry: a **provenance-carrying world
graph, queryable in Cypher**, where Physis writes the graph and Relate
executes it.

Physis observes a world — a code tree, a machine, a feed — and records
every fact as an append-only observation with a sequence number. It folds
that log into a typed world model. `physis export-relate` then projects the
world into a deterministic Cypher 25 script that Relate runs in process, in
a single `.rl` file: no server, no signup, no account. Facts become node
properties (`evidence_seqs`, `seq_first`, `seq_last`); typed relations
become edges carrying `provenance`, `confidence`, and a declared validity
window; per-label uniqueness constraints are enforced by Relate itself.

What makes it different from a plain graph import is that the graph carries
its own epistemology:

- every edge cites the observation seqs that established it;
- time is data, not a disclaimer — an as-of query admits only facts whose
  validity window covers the asked date:
  $\mathrm{as\text{-}of}(e, T) \iff \mathrm{valid\_from}(e) \le T \le \mathrm{valid\_until}(e)$;
- refusals are records: with no measured lane for causation, the graph
  holds **zero `CAUSES` edges**, and the refusal stays in the log:
  $\nexists\, \ell : \ell \vdash \mathrm{CAUSES} \Rightarrow \mathrm{refused\text{-}by\text{-}name}(\mathrm{CAUSES})$;
- staleness is labelled (`exported_at_seq`, `stale_by_seqs`), never silent.

On top of the store sit three small tools: `./run.sh` (clone → load → run
the three demo queries), `ask.py` (an agent-style CLI answering
`stats`/`chain`/`asof`/`explain` with evidence attached), and
`make_graph_html.py` (a self-contained visual of the graph). The same
store can be served read-only to a coding agent over HTTP/MCP
(`relate serve --database demo.rl --read-only`).

Context is compiled under a hard budget: only objects with receipts —
score, strategy, keep/drop reason — make the cut,

$$
\sum_{x \in S} \mathrm{cost}(x) \;\le\; B
\qquad (S = \text{selected packet},\; B = \text{hard budget})
$$

so an agent receives a small, cited packet instead of a raw dump.

## How I built it

My research was deliberately wide: **arXiv** papers on world models,
retrieval, and agent memory; **Git** histories and source trees, read as
primary evidence rather than summaries; builder notes and failure reports
on **X.com** and **Reddit**; and **Aristotle** — on *physis*, on form and
matter, and on what it means for a conclusion to actually follow from
premises. Twenty-four centuries later, the question is still the same: what
may legitimately be derived, and from what?

The architecture that came out of it has one pipeline:

1. **Observe.** Scan a tree or ingest a pinned feed into an append-only
   observation log. History is never rewritten; corrections append.
2. **Fold with an admission boundary.** The log is folded into a typed
   world. Measured lanes are admitted; unmeasured declarations are refused
   by name and kept as records.
3. **Export.** `physis export-relate` emits the world as deterministic
   Cypher 25 — properties, typed edges, provenance, validity windows,
   uniqueness constraints. Scope drops are counted in the summary comment,
   never silent.
4. **Execute in Relate.** `relate query --database demo.rl` loads the
   script in process. Traversal, temporal filtering, and constraint checks
   are plain Cypher from there.

The Relate bridge (export emitter + read-only MCP query surface) was built
during the contest period, from 2026-11-14. The demo world is synthetic and
deterministic — a depot, a fabrication printer, two freight runs, the cargo
they require, plus live-format hazard context (USGS earthquakes, Open-Meteo
weather) pinned by SHA-256 in `PAYLOADS.md` and replayed offline. A
recorded scale spike (2026-11-13) projected 77,590 observations to 74,607
nodes in 8.5 s as a 15 MB `.rl` store; the demo itself is 32 nodes and
18 edges, so a judge can clone, run `./run.sh`, and interrogate the whole
graph in seconds.

## Challenges I ran into

**Learning Rust** was the big one. I come from C for microcontrollers,
where memory discipline is enforced by fear and convention. Rust makes it
explicit: ownership, borrowing, lifetimes. Fighting the borrow checker
early on felt like arguing with an admission boundary — until it clicked
that this is exactly the point. A compiler that refuses what it cannot
prove is the static twin of an engine that refuses what it cannot measure.
The append-only log helped too: it is the same shape as journaling on
flash — never rewrite, only append, fold on read.

Around that core difficulty, three practical ones:

- **A just-launched, experimental product.** Relate launched at NODES 2026.
  Constraint enforcement, JSONL-versus-table output, the auth token on
  `relate serve` — none of it could be assumed; everything in the README
  was established by running it.
- **Snapshot versus living world.** An export is a projection, and
  projections go stale. Instead of pretending live sync, answers are
  labelled with how far the world has moved since the export.
- **Evidence honesty.** The pinned payloads are captured artifacts, not
  engine measurements, and the fixture's prose derives no relations — the
  fold judges declarations, including its own refusals. Keeping that
  boundary straight, in code and in prose, was the hardest design
  constraint.

## Accomplishments that I'm proud of

First, **it works** — plainly, boringly, verifiably. A fresh clone plus one
command loads the graph and answers all three demo queries; the agent CLI
answers over the same committed store with no setup. The uniqueness
constraints reject duplicate identities instead of silently merging them,
and the causation check returns exactly the designed result: zero edges,
refusal on record.

Second, and the one I am proudest of: **Physis helps its own development.**
It observes this very repository with the same machinery it offers to
anyone else, and its context packets are compiled under a hard token
budget with receipts — small, stable, cited prompts instead of ever-growing
dumps. That economy is what made the project sustainable at student scale:
I developed it while unemployed, on free and cheap tiers, on the order of
**ten euros a month**. Not because the tooling is magic, but because every
token spent arrives with a reason attached.

## What I learned

I don't do things because they are easy. I do them because they are very
interesting — and because I think they're easy. Then comes the awe and the
marvel of arriving, honestly, at *"I do not know."* That sentence is not a
failure state; it is the beginning of knowledge. Physis does exactly that:
it abstains rather than guesses, labels its unknowns instead of papering
over them, and treats "no evidence" as a different answer from "false".
"Unknown is not empty" might be the single most valuable sentence I learned
to build by.

Technically: when traversal is a local `MATCH` instead of a network call or
a join, a graph database stops being storage and becomes an agent's working
memory. And a graph that carries its evidence — provenance, validity,
staleness, refusals — is one an agent can stand on without losing its
ground.

## What's next for Physis-Relate

The immediate next step for `physis-relate` is improvement **inside the
broader Physis ecosystem**: deepening the Relate projection so the shared
graph memory serves every Physis surface — CLI, HUD, MCP — from one store.

Beyond that, Physis is becoming an **overlay for managing fleets of
machines and their processes**: computers and servers, but also industrial
machinery — printers, controllers, sensors — all observed by the same loop:
observe → world → lens → context → action → delta. A fleet is exactly the
kind of world where ground matters: every machine's state changes
independently, every fact needs a seq and a source, and no agent should
have to guess which version of reality it is acting on. The Relate store is
the natural shared memory for that overlay — one file per world, queryable
in Cypher, carrying its evidence with it.

Clone it, run one command, and ask the graph where every fact came from.
Physis writes the graph; Relate executes it.
