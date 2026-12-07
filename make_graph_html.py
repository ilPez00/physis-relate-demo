#!/usr/bin/env python3
"""Regenerate graph.html — a self-contained visual of demo.rl.

Reads the committed store through the relate CLI (JSONL mode) and emits
one HTML file with an inline SVG: every node labelled, every edge typed,
provenance in the tooltip. No external assets, works offline.

Usage: python3 make_graph_html.py   (writes graph.html next to this file)
"""
import html
import json
import math
import os
import subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
DB = os.path.join(HERE, "demo.rl")
PALETTE = ["#58a6ff", "#bc8cff", "#3fb950", "#f0883e", "#ffa657", "#79c0ff",
           "#d2a8ff", "#56d4dd", "#e3b341", "#ff7b72"]


def q(cypher):
    out = subprocess.run(
        ["relate", "query", "--database", DB, "--mode", "jsonl", "-c", cypher],
        capture_output=True, text=True, check=True,
    )
    return [json.loads(l) for l in out.stdout.splitlines() if l.strip().startswith("{")]


def main():
    nodes = q("MATCH (n) RETURN labels(n) AS labels, n.name AS name ORDER BY name")
    edges = q("MATCH (a)-[r]->(b) RETURN a.name AS src, type(r) AS rel, "
              "b.name AS dst, r.provenance AS prov")
    labels = sorted({n["labels"][0] for n in nodes})
    colour = {lab: PALETTE[i % len(PALETTE)] for i, lab in enumerate(labels)}
    degree = {n["name"]: 0 for n in nodes}
    for e in edges:
        degree[e["src"]] += 1
        degree[e["dst"]] += 1
    cx, cy, rad = 640, 400, 320
    pos = {}
    for i, n in enumerate(nodes):
        a = 2 * math.pi * i / len(nodes) - math.pi / 2
        pos[n["name"]] = (cx + rad * math.cos(a), cy + rad * math.sin(a) * 0.82)
    parts = []
    for e in edges:
        x1, y1 = pos[e["src"]]
        x2, y2 = pos[e["dst"]]
        mx, my = (x1 + x2) / 2, (y1 + y2) / 2
        parts.append(
            f'<line x1="{x1:.0f}" y1="{y1:.0f}" x2="{x2:.0f}" y2="{y2:.0f}" '
            f'stroke="#4d5566" stroke-width="1.2">'
            f'<title>{html.escape(e["src"])} -{html.escape(e["rel"])}-&gt; '
            f'{html.escape(e["dst"])} (provenance {e["prov"]})</title></line>'
            f'<text x="{mx:.0f}" y="{my:.0f}" fill="#8b949e" font-size="10" '
            f'text-anchor="middle">{html.escape(e["rel"])}</text>'
        )
    for n in nodes:
        x, y = pos[n["name"]]
        r = 12 + degree[n["name"]] * 2
        lab = n["labels"][0]
        short = n["name"].split(":", 1)[-1]
        parts.append(
            f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r}" fill="{colour[lab]}" '
            f'fill-opacity="0.85"><title>{html.escape(n["name"])} '
            f'[{html.escape(lab)}]</title></circle>'
            f'<text x="{x:.0f}" y="{y + r + 13:.0f}" fill="#c9d1d9" '
            f'font-size="10.5" text-anchor="middle">{html.escape(short)}</text>'
        )
    legend = " &nbsp; ".join(
        f'<span style="color:{colour[l]}">● {html.escape(l)}</span>' for l in labels
    )
    doc = f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<title>Physis → Relate demo graph</title></head>
<body style="background:#0d1117;color:#c9d1d9;font-family:system-ui,sans-serif;margin:0">
<h1 style="text-align:center;font-size:22px;margin:18px 0 4px">
Physis → Relate: the demo world graph</h1>
<p style="text-align:center;color:#8b949e;margin:0 0 6px">
{len(nodes)} nodes · {len(edges)} edges · every edge cites its observation
seqs — hover for provenance.<br>{legend}</p>
<svg viewBox="0 0 1280 800" width="100%" height="auto">
{''.join(parts)}
</svg>
<p style="text-align:center;color:#8b949e">
Generated from <code>demo.rl</code> by <code>make_graph_html.py</code> — physis writes the graph, Relate executes it.</p>
</body></html>
"""
    out = os.path.join(HERE, "graph.html")
    with open(out, "w") as f:
        f.write(doc)
    print(f"wrote {out} ({len(nodes)} nodes, {len(edges)} edges)")


if __name__ == "__main__":
    main()
