// physis export-relate — the world model as Cypher 25
// physis writes the graph; `relate query --database <out.rl>` with this
// file on stdin executes it. Deterministic: same world snapshot, same
// script. Every node carries its evidence (seq span); entities that
// more than one source collapsed into carry merged: true — the merge
// is visible, never hidden. Edge valid_from is when the triple was
         // first observed; absent temporal props mean no recorded bound.
// summary: 32 nodes, 18 edges, 0 edges dropped by scope, 0 entities out of scope, revision 4b2e904e49c176ef

CREATE CONSTRAINT physis_identity_0_ADAPTER FOR (n:ADAPTER) REQUIRE n.name IS UNIQUE;
CREATE CONSTRAINT physis_identity_1_ASSET FOR (n:ASSET) REQUIRE n.name IS UNIQUE;
CREATE CONSTRAINT physis_identity_2_BRANCH FOR (n:BRANCH) REQUIRE n.name IS UNIQUE;
CREATE CONSTRAINT physis_identity_3_DIR FOR (n:DIR) REQUIRE n.name IS UNIQUE;
CREATE CONSTRAINT physis_identity_4_DOCUMENT FOR (n:DOCUMENT) REQUIRE n.name IS UNIQUE;
CREATE CONSTRAINT physis_identity_5_EXT FOR (n:EXT) REQUIRE n.name IS UNIQUE;
CREATE CONSTRAINT physis_identity_6_FILE FOR (n:FILE) REQUIRE n.name IS UNIQUE;
CREATE CONSTRAINT physis_identity_7_GEO FOR (n:GEO) REQUIRE n.name IS UNIQUE;
CREATE CONSTRAINT physis_identity_8_ITEM FOR (n:ITEM) REQUIRE n.name IS UNIQUE;
CREATE CONSTRAINT physis_identity_9_JOB FOR (n:JOB) REQUIRE n.name IS UNIQUE;
CREATE CONSTRAINT physis_identity_10_LOCATION FOR (n:LOCATION) REQUIRE n.name IS UNIQUE;
CREATE CONSTRAINT physis_identity_11_PLACE FOR (n:PLACE) REQUIRE n.name IS UNIQUE;
CREATE CONSTRAINT physis_identity_12_PRINTER FOR (n:PRINTER) REQUIRE n.name IS UNIQUE;
CREATE CONSTRAINT physis_identity_13_SYMBOL FOR (n:SYMBOL) REQUIRE n.name IS UNIQUE;
CREATE CONSTRAINT physis_identity_14_TEST FOR (n:TEST) REQUIRE n.name IS UNIQUE;
CREATE (:ADAPTER {name: 'adapter:hermes', label: 'hermes', evidence_seqs: 1, seq_first: 25, seq_last: 25});
CREATE (:ADAPTER {name: 'adapter:jev-review', label: 'jev-review', evidence_seqs: 1, seq_first: 24, seq_last: 24});
CREATE (:ADAPTER {name: 'adapter:opencode', label: 'opencode', evidence_seqs: 1, seq_first: 26, seq_last: 26});
CREATE (:ASSET {name: 'asset:depot-milazzo', label: 'depot-milazzo', evidence_seqs: 1, seq_first: 37, seq_last: 37});
CREATE (:BRANCH {name: 'branch:master', label: 'master', evidence_seqs: 1, seq_first: 22, seq_last: 22});
CREATE (:DIR {name: 'dir:src', label: 'src', evidence_seqs: 1, seq_first: 0, seq_last: 0});
CREATE (:DOCUMENT {name: 'document:README.md::3', label: 'A content-shape fixture for the M1 Relate entry: one depot, one fabrication printer, two freight runs and the cargo they require. Nothing here is real business data.', evidence_seqs: 1, seq_first: 20, seq_last: 20});
CREATE (:DOCUMENT {name: 'document:README.md::7', label: 'The depot at Milazzo stocks crate-aeolian-1. The voron printer runs the fabrication job for freight-run-1; freight-run-2 is the December window. The relations themselves are declared through `physis declare` in the demo script — prose does not derive them, and this fixture does not pretend it does.', evidence_seqs: 1, seq_first: 21, seq_last: 21});
CREATE (:DOCUMENT {name: 'document:README.md::h1', label: 'Tyrrhenian freight — depot operations sketch', evidence_seqs: 1, seq_first: 19, seq_last: 19});
CREATE (:DOCUMENT {name: 'document:depot.md::3', label: 'The depot receives fabricated cargo from the print farm and stages it for the freight runs. crate-aeolian-1 is the current lot; crate-aeolian-2 is scheduled for the December window.', evidence_seqs: 1, seq_first: 16, seq_last: 16});
CREATE (:DOCUMENT {name: 'document:depot.md::7', label: 'Hazard context for the depot comes from the live-format USGS and open-meteo feeds replayed in the demo (pinned payloads, no network at record time). The fold admits no causation from hazard to operation: CAUSES has no measured lane, and the refusal is a named contradiction, not a silence.', evidence_seqs: 1, seq_first: 17, seq_last: 17});
CREATE (:DOCUMENT {name: 'document:depot.md::h1', label: 'Depot Milazzo', evidence_seqs: 1, seq_first: 15, seq_last: 15});
CREATE (:DOCUMENT {name: 'document:src/freight.rs::1', label: 'Freight planning for the depot sketch.', evidence_seqs: 1, seq_first: 13, seq_last: 13});
CREATE (:EXT {name: 'ext:open-meteo:weather:38.2200,15.2400', label: '38.2200,15.2400', evidence_seqs: 1, seq_first: 31, seq_last: 31});
CREATE (:FILE {name: 'file:README.md', label: 'README.md', evidence_seqs: 4, seq_first: 18, seq_last: 21});
CREATE (:FILE {name: 'file:depot.md', label: 'depot.md', evidence_seqs: 4, seq_first: 14, seq_last: 17});
CREATE (:FILE {name: 'file:src/freight.rs', label: 'src/freight.rs', evidence_seqs: 5, seq_first: 5, seq_last: 13});
CREATE (:FILE {name: 'file:src/main.rs', label: 'src/main.rs', evidence_seqs: 3, seq_first: 1, seq_last: 3});
CREATE (:GEO {name: 'geo:usgs:quakes:usgs:us7000txgq', label: 'M4.6 54 km WNW of Malfa, Italy', evidence_seqs: 2, seq_first: 30, seq_last: 38});
CREATE (:GEO {name: 'geo:usgs:quakes:usgs:us7000tyrc', label: 'M4.2 58 km WNW of Malfa, Italy', evidence_seqs: 1, seq_first: 29, seq_last: 29});
CREATE (:ITEM {name: 'item:crate-aeolian-1', label: 'crate-aeolian-1', evidence_seqs: 3, seq_first: 33, seq_last: 35});
CREATE (:ITEM {name: 'item:crate-aeolian-2', label: 'crate-aeolian-2', evidence_seqs: 1, seq_first: 36, seq_last: 36});
CREATE (:JOB {name: 'job:freight-run-1', label: 'freight-run-1', evidence_seqs: 3, seq_first: 32, seq_last: 38});
CREATE (:JOB {name: 'job:freight-run-2', label: 'freight-run-2', evidence_seqs: 1, seq_first: 36, seq_last: 36});
CREATE (:LOCATION {name: 'location:depot-milazzo', label: 'depot-milazzo', evidence_seqs: 2, seq_first: 34, seq_last: 35});
CREATE (:PLACE {name: 'place:milazzo', label: 'milazzo', evidence_seqs: 1, seq_first: 37, seq_last: 37});
CREATE (:PRINTER {name: 'printer:voron', label: 'voron', evidence_seqs: 1, seq_first: 32, seq_last: 32});
CREATE (:SYMBOL {name: 'symbol:src/freight.rs::plan', label: 'fn plan', evidence_seqs: 1, seq_first: 6, seq_last: 6});
CREATE (:SYMBOL {name: 'symbol:src/freight.rs::plan_names_the_item', label: 'test plan_names_the_item', evidence_seqs: 5, seq_first: 7, seq_last: 11});
CREATE (:SYMBOL {name: 'symbol:src/main.rs::freight', label: 'mod freight', evidence_seqs: 1, seq_first: 2, seq_last: 2});
CREATE (:SYMBOL {name: 'symbol:src/main.rs::main', label: 'fn main', evidence_seqs: 1, seq_first: 3, seq_last: 3});
CREATE (:TEST {name: 'test:src/freight.rs::plan_names_the_item', label: 'src/freight.rs::plan_names_the_item', evidence_seqs: 1, seq_first: 7, seq_last: 7});
MATCH (a:FILE {name: 'file:src/main.rs'}), (b:SYMBOL {name: 'symbol:src/main.rs::freight'}) CREATE (a)-[:DEFINES {confidence: 1, provenance: [2], valid_from: '2026-12-06T11:38:24.312972251+00:00'}]->(b);
MATCH (a:FILE {name: 'file:src/main.rs'}), (b:SYMBOL {name: 'symbol:src/main.rs::main'}) CREATE (a)-[:DEFINES {confidence: 1, provenance: [3], valid_from: '2026-12-06T11:38:24.312973804+00:00'}]->(b);
MATCH (a:FILE {name: 'file:src/freight.rs'}), (b:SYMBOL {name: 'symbol:src/freight.rs::plan'}) CREATE (a)-[:DEFINES {confidence: 1, provenance: [6], valid_from: '2026-12-06T11:38:24.313198025+00:00'}]->(b);
MATCH (a:FILE {name: 'file:src/freight.rs'}), (b:SYMBOL {name: 'symbol:src/freight.rs::plan_names_the_item'}) CREATE (a)-[:DEFINES {confidence: 1, provenance: [7, 8], valid_from: '2026-12-06T11:38:24.313199568+00:00'}]->(b);
MATCH (a:TEST {name: 'test:src/freight.rs::plan_names_the_item'}), (b:FILE {name: 'file:src/freight.rs'}) CREATE (a)-[:DERIVED_FROM {confidence: 1, provenance: [7], valid_from: '2026-12-06T11:38:24.313199568+00:00'}]->(b);
MATCH (a:FILE {name: 'file:src/freight.rs'}), (b:DOCUMENT {name: 'document:src/freight.rs::1'}) CREATE (a)-[:DEFINES {confidence: 1, provenance: [13], valid_from: '2026-12-06T11:38:24.313266745+00:00'}]->(b);
MATCH (a:FILE {name: 'file:depot.md'}), (b:DOCUMENT {name: 'document:depot.md::h1'}) CREATE (a)-[:DEFINES {confidence: 1, provenance: [15], valid_from: '2026-12-06T11:38:24.313332929+00:00'}]->(b);
MATCH (a:FILE {name: 'file:depot.md'}), (b:DOCUMENT {name: 'document:depot.md::3'}) CREATE (a)-[:DEFINES {confidence: 1, provenance: [16], valid_from: '2026-12-06T11:38:24.313333520+00:00'}]->(b);
MATCH (a:FILE {name: 'file:depot.md'}), (b:DOCUMENT {name: 'document:depot.md::7'}) CREATE (a)-[:DEFINES {confidence: 1, provenance: [17], valid_from: '2026-12-06T11:38:24.313333951+00:00'}]->(b);
MATCH (a:FILE {name: 'file:README.md'}), (b:DOCUMENT {name: 'document:README.md::h1'}) CREATE (a)-[:DEFINES {confidence: 1, provenance: [19], valid_from: '2026-12-06T11:38:24.313376491+00:00'}]->(b);
MATCH (a:FILE {name: 'file:README.md'}), (b:DOCUMENT {name: 'document:README.md::3'}) CREATE (a)-[:DEFINES {confidence: 1, provenance: [20], valid_from: '2026-12-06T11:38:24.313377132+00:00'}]->(b);
MATCH (a:FILE {name: 'file:README.md'}), (b:DOCUMENT {name: 'document:README.md::7'}) CREATE (a)-[:DEFINES {confidence: 1, provenance: [21], valid_from: '2026-12-06T11:38:24.313377713+00:00'}]->(b);
MATCH (a:PRINTER {name: 'printer:voron'}), (b:JOB {name: 'job:freight-run-1'}) CREATE (a)-[:RUNS {confidence: 1, provenance: [32], valid_from: '2026-12-06T11:38:25.584388539+00:00'}]->(b);
MATCH (a:JOB {name: 'job:freight-run-1'}), (b:ITEM {name: 'item:crate-aeolian-1'}) CREATE (a)-[:REQUIRES {confidence: 1, provenance: [33], valid_from: '2026-11-01T00:00:00+00:00'}]->(b);
MATCH (a:ITEM {name: 'item:crate-aeolian-1'}), (b:LOCATION {name: 'location:depot-milazzo'}) CREATE (a)-[:MOVED_TO {confidence: 1, provenance: [34], valid_from: '2026-12-06T11:38:25.654453815+00:00'}]->(b);
MATCH (a:LOCATION {name: 'location:depot-milazzo'}), (b:ITEM {name: 'item:crate-aeolian-1'}) CREATE (a)-[:STOCKED_AT {confidence: 1, provenance: [35], valid_from: '2026-12-06T11:38:25.690267024+00:00'}]->(b);
MATCH (a:JOB {name: 'job:freight-run-2'}), (b:ITEM {name: 'item:crate-aeolian-2'}) CREATE (a)-[:REQUIRES {confidence: 1, provenance: [36], valid_from: '2026-12-01T00:00:00+00:00'}]->(b);
MATCH (a:SYMBOL {name: 'symbol:src/freight.rs::plan_names_the_item'}), (b:SYMBOL {name: 'symbol:src/freight.rs::plan'}) CREATE (a)-[:CALLS {confidence: 1, provenance: [10, 11], valid_from: '2026-12-06T11:38:24.313258639+00:00'}]->(b);
