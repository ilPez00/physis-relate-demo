#!/usr/bin/env bash
# Load the committed world into Relate and run the demo queries.
# Exit 0 = every query ran; compare the output with transcript.txt.
set -euo pipefail
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
DB="${HERE}/demo.rl"

if ! command -v relate >/dev/null 2>&1; then
  echo "relate not found — installing (https://relatedb.ai)"
  curl -sSfL https://relatedb.ai/install.sh | bash
fi
relate --version

echo "== loading world.cypher =="
rm -rf "$DB"
relate query --database "$DB" < "${HERE}/world.cypher"

echo
echo "== query 1: the three-hop chain, per-hop provenance =="
relate query --database "$DB" -c "
MATCH (p)-[r1:RUNS]->(j)-[r2:REQUIRES]->(i)<-[r3:STOCKED_AT]-(l)
RETURN p.name, r1.provenance, j.name, r2.provenance, i.name, l.name, r3.provenance"

echo
echo "== query 2: as-of 2026-11-15 — November freight admitted, December excluded =="
echo "   (valid_from is an ISO-8601 UTC string in the export; string order is date order)"
relate query --database "$DB" -c "
MATCH (j)-[r:REQUIRES]->(i)
WHERE r.valid_from IS NULL OR r.valid_from <= '2026-11-15T00:00:00+00:00'
RETURN j.name, r.valid_from, i.name"

echo
echo "== query 3: refusals are records — the graph holds zero CAUSES edges =="
relate query --database "$DB" -c "
MATCH ()-[r:CAUSES]->() RETURN r LIMIT 1"
echo "(empty result above is the expected one: no CAUSES edge exists)"

echo
echo "== done — compare with transcript.txt =="
