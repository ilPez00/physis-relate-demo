#!/usr/bin/env python3
"""Ask the Physis -> Relate demo graph the way an agent would.

Stdlib only. Shells out to the `relate` CLI in JSONL mode and prints
answers *with their provenance* — that is the point of the demo:
an agent should be able to cite where each fact came from.

Usage:
  python3 ask.py stats
  python3 ask.py chain
  python3 ask.py asof 2026-11-15
  python3 ask.py causes
  python3 ask.py explain "printer:voron"

Database: ./demo.rl next to this file, or $RELATE_DB.
"""
import json
import os
import re
import subprocess
import sys

DB = os.environ.get("RELATE_DB") or os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "demo.rl"
)


def q(cypher):
    out = subprocess.run(
        ["relate", "query", "--database", DB, "--mode", "jsonl", "-c", cypher],
        capture_output=True, text=True,
    )
    if out.returncode != 0:
        raise SystemExit((out.stderr or out.stdout).strip())
    rows = []
    for line in out.stdout.splitlines():
        line = line.strip()
        if line.startswith("{"):
            try:
                rows.append(json.loads(line))
            except json.JSONDecodeError:
                pass
    return rows


def stats():
    nodes = q("MATCH (n) RETURN count(n) AS nodes")[0]["nodes"]
    edges = q("MATCH ()-[r]->() RETURN count(r) AS edges")[0]["edges"]
    causes = q("MATCH ()-[r:CAUSES]->() RETURN count(r) AS n")[0]["n"]
    print(f"nodes={nodes} edges={edges} causes_edges={causes}")


def chain():
    rows = q(
        "MATCH (p)-[r1:RUNS]->(j)-[r2:REQUIRES]->(i)<-[r3:STOCKED_AT]-(l) "
        "RETURN p.name AS printer, r1.provenance AS p1, j.name AS job, "
        "r2.provenance AS p2, i.name AS item, l.name AS location, "
        "r3.provenance AS p3"
    )
    for r in rows:
        print(f"{r['printer']} -RUNS(prov={r['p1']})-> {r['job']} "
              f"-REQUIRES(prov={r['p2']})-> {r['item']} "
              f"<-STOCKED_AT(prov={r['p3']})- {r['location']}")


def asof(date):
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", date):
        raise SystemExit("date must be YYYY-MM-DD")
    rows = q(
        "MATCH (j)-[r:REQUIRES]->(i) "
        f"WHERE r.valid_from IS NULL OR r.valid_from <= '{date}T00:00:00+00:00' "
        "RETURN j.name AS job, r.valid_from AS valid_from, i.name AS item, "
        "r.provenance AS provenance ORDER BY job"
    )
    for r in rows:
        print(f"[{date}] {r['job']} requires {r['item']} "
              f"(valid_from={r['valid_from']}, provenance={r['provenance']})")
    if not rows:
        print(f"[{date}] nothing admitted")


def causes():
    n = q("MATCH ()-[r:CAUSES]->() RETURN count(r) AS n")[0]["n"]
    print(f"CAUSES edges: {n}")
    print("The engine has no measured lane for causation; the declaration "
          "was refused by name and the refusal is kept in the log.")


def explain(name):
    if "'" in name:
        raise SystemExit("name must not contain a quote")
    props = q(f"MATCH (n) WHERE n.name = '{name}' "
              "RETURN labels(n) AS labels, n.name AS name, "
              "n.seq_first AS seq_first, n.seq_last AS seq_last LIMIT 1")
    if not props:
        print(f"unknown node: {name} (absence is stated, not guessed)")
        return
    p = props[0]
    print(f"{p['name']} labels={p['labels']} "
          f"first_seen_seq={p.get('seq_first')} last_seen_seq={p.get('seq_last')}")
    for r in q(f"MATCH (a)-[r]->(b) WHERE a.name = '{name}' "
               "RETURN type(r) AS rel, b.name AS other, r.provenance AS prov, "
               "r.confidence AS conf"):
        print(f"  -{r['rel']}-> {r['other']} (provenance={r['prov']}, confidence={r['conf']})")
    for r in q(f"MATCH (a)-[r]->(b) WHERE b.name = '{name}' "
               "RETURN type(r) AS rel, a.name AS other, r.provenance AS prov, "
               "r.confidence AS conf"):
        print(f"  <-{r['rel']}- {r['other']} (provenance={r['prov']}, confidence={r['conf']})")


CMDS = {"stats": stats, "chain": chain, "asof": asof, "causes": causes, "explain": explain}

if __name__ == "__main__":
    if len(sys.argv) < 2 or sys.argv[1] not in CMDS:
        print(__doc__)
        raise SystemExit(2)
    cmd, args = sys.argv[1], sys.argv[2:]
    if cmd in ("asof", "explain") and len(args) != 1:
        print(__doc__)
        raise SystemExit(2)
    CMDS[cmd](*args)
