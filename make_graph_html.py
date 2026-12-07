#!/usr/bin/env python3
"""Regenerate graph.html — a self-contained, interactive visual of demo.rl.

Reads the committed store through the relate CLI (JSONL mode) and emits
one HTML file with an inline SVG: every node labelled, every edge typed.
Clicking a node highlights its incident edges and shows, in a panel, the
node's label, first/last observation seqs, evidence seqs, and each edge's
provenance + confidence. No external assets, works offline.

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

JS = """
const DATA = __DATA__;
const info = document.getElementById('info');
function esc(s){return String(s).replace(/[&<>"]/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));}
function select(name){
  const n = DATA.nodes[name]; if(!n) return;
  const incident = DATA.edges.filter(e => e.src === name || e.dst === name);
  const keep = new Set([name]); incident.forEach(e => { keep.add(e.src); keep.add(e.dst); });
  document.querySelectorAll('.node').forEach(g => {
    g.style.opacity = keep.has(g.dataset.name) ? '1' : '0.22';
  });
  document.querySelectorAll('.edge,.elabel').forEach(el => {
    const hit = incident.some(e => e.src === el.dataset.src && e.dst === el.dataset.dst && e.rel === el.dataset.rel);
    if(el.classList.contains('edge')){ el.setAttribute('stroke', hit ? '#f0883e' : '#4d5566'); el.setAttribute('stroke-width', hit ? '3.2' : '1.2'); el.style.opacity = hit ? '1' : '0.25'; }
    else { el.setAttribute('fill', hit ? '#f0883e' : '#8b949e'); el.style.opacity = hit ? '1' : '0.25'; }
  });
  let rows = incident.map(e => {
    const other = e.src === name ? e.dst : e.src;
    const arrow = e.src === name ? '-'+esc(e.rel)+'->' : '<-'+esc(e.rel)+'-';
    return '<div class="erow"><span class="rel">'+arrow+'</span> '+esc(other)+
      ' <span class="prov">provenance '+esc(JSON.stringify(e.prov))+' · confidence '+esc(e.conf)+'</span></div>';
  }).join('');
  info.innerHTML = '<b>'+esc(name)+'</b> <span class="lab">['+esc(n.label)+']</span>'+
    ' first_seen_seq='+esc(n.seq_first)+' last_seen_seq='+esc(n.seq_last)+
    ' evidence_seqs='+esc(JSON.stringify(n.evidence_seqs))+
    '<div style="margin-top:6px">'+(rows || '<span class="prov">no incident edges</span>')+'</div>';
}
document.querySelectorAll('.node').forEach(g => g.addEventListener('click', () => select(g.dataset.name)));
if (DATA.nodes['printer:voron']) select('printer:voron');
"""


def q(cypher):
    out = subprocess.run(
        ["relate", "query", "--database", DB, "--mode", "jsonl", "-c", cypher],
        capture_output=True, text=True, check=True,
    )
    return [json.loads(l) for l in out.stdout.splitlines() if l.strip().startswith("{")]


def main():
    nodes = q("MATCH (n) RETURN labels(n) AS labels, n.name AS name, "
              "n.seq_first AS seq_first, n.seq_last AS seq_last, "
              "n.evidence_seqs AS evidence_seqs ORDER BY name")
    edges = q("MATCH (a)-[r]->(b) RETURN a.name AS src, type(r) AS rel, "
              "b.name AS dst, r.provenance AS prov, r.confidence AS conf")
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
    esc = lambda s: html.escape(str(s))
    parts = []
    for e in edges:
        x1, y1 = pos[e["src"]]
        x2, y2 = pos[e["dst"]]
        mx, my = (x1 + x2) / 2, (y1 + y2) / 2
        attrs = (f'data-src="{esc(e["src"])}" data-dst="{esc(e["dst"])}" '
                 f'data-rel="{esc(e["rel"])}"')
        parts.append(
            f'<line class="edge" {attrs} x1="{x1:.0f}" y1="{y1:.0f}" '
            f'x2="{x2:.0f}" y2="{y2:.0f}" stroke="#4d5566" stroke-width="1.2">'
            f'<title>{esc(e["src"])} -{esc(e["rel"])}-&gt; {esc(e["dst"])} '
            f'(provenance {esc(e["prov"])})</title></line>'
            f'<text class="elabel" {attrs} x="{mx:.0f}" y="{my:.0f}" '
            f'fill="#8b949e" font-size="10" text-anchor="middle">{esc(e["rel"])}</text>'
        )
    for n in nodes:
        x, y = pos[n["name"]]
        r = 12 + degree[n["name"]] * 2
        lab = n["labels"][0]
        short = n["name"].split(":", 1)[-1]
        parts.append(
            f'<g class="node" data-name="{esc(n["name"])}" style="cursor:pointer">'
            f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r}" fill="{colour[lab]}" '
            f'fill-opacity="0.85"><title>{esc(n["name"])} [{esc(lab)}]</title></circle>'
            f'<text x="{x:.0f}" y="{y + r + 13:.0f}" fill="#c9d1d9" '
            f'font-size="10.5" text-anchor="middle">{esc(short)}</text></g>'
        )
    legend = " &nbsp; ".join(
        f'<span style="color:{colour[l]}">● {esc(l)}</span>' for l in labels
    )
    data = {
        "nodes": {n["name"]: {"label": n["labels"][0],
                              "seq_first": n.get("seq_first"),
                              "seq_last": n.get("seq_last"),
                              "evidence_seqs": n.get("evidence_seqs")}
                  for n in nodes},
        "edges": [{"src": e["src"], "dst": e["dst"], "rel": e["rel"],
                   "prov": e.get("prov"), "conf": e.get("conf")} for e in edges],
    }
    doc = f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<title>Physis → Relate demo graph</title>
<style>
#info{{background:#161b22;border:1px solid #30363d;border-radius:8px;padding:10px 14px;
margin:10px auto 4px;max-width:1100px;font-size:14px;line-height:1.5}}
#info .lab{{color:#8b949e}} #info .rel{{color:#f0883e;font-weight:600}}
#info .prov{{color:#8b949e}} #info .erow{{margin:2px 0}}
</style></head>
<body style="background:#0d1117;color:#c9d1d9;font-family:system-ui,sans-serif;margin:0">
<h1 style="text-align:center;font-size:22px;margin:18px 0 4px">
Physis → Relate: the demo world graph</h1>
<p style="text-align:center;color:#8b949e;margin:0 0 6px">
{len(nodes)} nodes · {len(edges)} edges · every edge cites its observation
seqs — click a node to inspect its evidence.<br>{legend}</p>
<div id="info">Click a node…</div>
<svg viewBox="0 0 1280 800" width="100%" height="auto">
{''.join(parts)}
</svg>
<p style="text-align:center;color:#8b949e">
Generated from <code>demo.rl</code> by <code>make_graph_html.py</code> — physis writes the graph, Relate executes it.</p>
<script>{JS.replace('__DATA__', json.dumps(data))}</script>
</body></html>
"""
    out = os.path.join(HERE, "graph.html")
    with open(out, "w") as f:
        f.write(doc)
    print(f"wrote {out} ({len(nodes)} nodes, {len(edges)} edges)")


if __name__ == "__main__":
    main()
