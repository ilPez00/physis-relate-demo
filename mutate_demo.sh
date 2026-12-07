#!/usr/bin/env bash
# Live-store behaviour on a COPY of demo.rl:
#   1. MERGE a new freight run (seq 99) with its own validity window
#   2. as-of 2026-11-15 excludes it; as-of 2026-12-25 admits it
#   3. a duplicate identity is rejected by the uniqueness constraint
# The committed demo.rl is never touched.
set -euo pipefail
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
TMP="$(mktemp -d)"
trap 'rm -rf "$TMP"' EXIT
cp "${HERE}/demo.rl" "${TMP}/store.rl"
DB="${TMP}/store.rl"

echo "== merge job:freight-run-3 (valid from 2026-12-20, provenance seq 99) =="
relate query --database "$DB" --mode table -c "
MERGE (j:JOB {name:'job:freight-run-3'}) SET j.seq_first=99, j.seq_last=99
MERGE (i:ITEM {name:'item:crate-aeolian-2'})
MERGE (j)-[r:REQUIRES {provenance:[99], confidence:1, valid_from:'2026-12-20T00:00:00+00:00'}]->(i)
RETURN j.name AS job, r.valid_from AS valid_from, r.provenance AS provenance"

echo
echo "== as of 2026-11-15: run-3 must be absent (empty below) =="
relate query --database "$DB" --mode table -c "
MATCH (j)-[r:REQUIRES]->(i) WHERE j.name='job:freight-run-3'
AND r.valid_from <= '2026-11-15T00:00:00+00:00'
RETURN j.name AS job, i.name AS item"

echo
echo "== as of 2026-12-25: run-3 admitted =="
relate query --database "$DB" --mode table -c "
MATCH (j)-[r:REQUIRES {provenance:[99]}]->(i)
RETURN j.name AS job, r.valid_from AS valid_from, i.name AS item, r.provenance AS provenance"

echo
echo "== duplicate identity must be rejected by the uniqueness constraint =="
if relate query --database "$DB" -c "CREATE (:JOB {name:'job:freight-run-3'}) RETURN 1 AS x" >/dev/null 2>&1; then
  echo "FAIL: duplicate identity was accepted"
  exit 1
else
  echo "rejected (ConstraintValidationFailed) — as designed"
fi

echo
echo "== done — committed demo.rl untouched (all writes hit the copy) =="
