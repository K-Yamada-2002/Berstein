#!/usr/bin/env python3
"""Render a deterministic SVG from exact decimal/rational interval records (stdlib only)."""
import argparse
import datetime
from fractions import Fraction
from html import escape
import json
from pathlib import Path
import re
import textwrap

ROOT = Path(__file__).resolve().parents[1]
STATUSES = {"upstream-reported": "#b7791f", "verified": "#12836b"}


def number(value):
    if not isinstance(value, str):
        raise ValueError("Endpoints must be exact decimal/rational strings, not floats")
    return Fraction(value)


def validate(data):
    if data.get("schema_version") != 1:
        raise ValueError("Unsupported schema_version")
    lo, hi = map(number, data["target"])
    if lo >= hi:
        raise ValueError("Target must have positive width")
    ids = set()
    for row in data["intervals"]:
        if row["id"] in ids:
            raise ValueError("Duplicate interval ID")
        ids.add(row["id"])
        a, b = number(row["lower"]), number(row["upper"])
        if not lo <= a < b <= hi:
            raise ValueError("Interval must be nonempty and inside the target")
        datetime.date.fromisoformat(row["date"])
        if row["date_kind"] not in ("source-record", "verification"):
            raise ValueError("Unknown date kind")
        if row["status"] not in STATUSES:
            raise ValueError("Candidates must not be plotted as established intervals")
        if not row["forbidden_words"] or any(not re.fullmatch(r"[1-9]+", w) for w in row["forbidden_words"]):
            raise ValueError("Invalid forbidden word set")
        if not row["source_url"].startswith("https://") or not re.fullmatch(r"[0-9a-f]{40}", row["source_commit"]):
            raise ValueError("Pinned source URL and full commit required")
        if not row["proof_path"]:
            raise ValueError("Proof reference required")
        if row["status"] == "verified":
            evidence = row.get("verification", {})
            for key in ("report_path", "command", "date", "code_commit"):
                if not evidence.get(key):
                    raise ValueError("Verified record lacks " + key)
    return lo, hi


def merged_length(rows):
    merged = []
    for a, b in sorted((number(r["lower"]), number(r["upper"])) for r in rows):
        if merged and a <= merged[-1][1]:
            merged[-1][1] = max(b, merged[-1][1])
        else:
            merged.append([a, b])
    return sum((b-a for a,b in merged), Fraction(0))


def render(data):
    lo, hi = validate(data)
    rows = sorted(data["intervals"], key=lambda r: (number(r["lower"]), r["date"], r["id"]))
    labels = []
    for row in rows:
        label = f'{row["date"]} ({row["date_kind"]}) · forbidden ' + '{' + ', '.join(row['forbidden_words']) + '}'
        # Only break at spaces, so a forbidden word always stays intact.
        labels.append(textwrap.wrap(label, width=88, break_long_words=False, break_on_hyphens=False))
    extra = sum(len(lines)-1 for lines in labels) * 24
    height = 300 + max(1, len(rows)) * 86 + extra
    parts = [f'<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="{height}" viewBox="0 0 1200 {height}" role="img" aria-labelledby="title desc">',
             '<title id="title">Berstein interval atlas: Markov spectrum</title>',
             '<desc id="desc">The target is [4.1,4.52]. Colored segments are recorded interval inclusions; uncolored regions are not classified. Amber means upstream-reported, green means locally verified.</desc>',
             f'<rect width="1200" height="{height}" fill="#f8fafc"/>',
             '<g font-family="sans-serif" fill="#17263b">']
    def text(x,y,s,size=18,color=None):
        parts.append(f'<text x="{x}" y="{y}" font-size="{size}"'+(f' fill="{color}"' if color else '')+f'>{escape(str(s))}</text>')
    def x(v):
        return 80 + float((v-lo)/(hi-lo))*1040
    text(60,50,"Berstein conjecture · recorded intervals in M",30)
    text(60,84,"Target [4.1, 4.52] · uncolored = unclassified, not excluded from M",18)
    parts.append('<line x1="80" y1="150" x2="1120" y2="150" stroke="#9aa8b7" stroke-width="8"/>')
    for tick in [lo]+[Fraction(42,10),Fraction(43,10),Fraction(44,10),Fraction(45,10)]+[hi]:
        if lo <= tick <= hi:
            p=x(tick)
            parts.append(f'<line x1="{p:.3f}" y1="140" x2="{p:.3f}" y2="164" stroke="#56687c"/>')
            text(f'{p-17:.3f}',190,f'{float(tick):g}',16)
    # A verified inclusion can cover a prior upstream-only segment.
    # Keep the full provenance list below in its usual endpoint order.
    for row in sorted(rows, key=lambda r: r['status']=='verified'):
        a,b=map(number,(row['lower'],row['upper']))
        color=STATUSES[row['status']]
        parts.append(f'<line x1="{x(a):.6f}" y1="150" x2="{x(b):.6f}" y2="150" stroke="{color}" stroke-width="12"><title>{escape(row["id"])}</title></line>')
    text(60,231,f'Recorded union: {float(merged_length(rows)/(hi-lo)*100):.4f}% of target length (overlaps counted once)',17)
    if not rows:
        text(60,285,"No established interval records yet.")
    y=282
    for row,lines in zip(rows,labels):
        color=STATUSES[row['status']]
        for i,line in enumerate(lines):
            if i:
                y += 24
            text(60,y,line,19,color)
        text(60,y+27,f'[{row["lower"]}, {row["upper"]}] ⊂ M · {row["status"]}',19)
        text(60,y+51,f'Source {row["source_commit"][:12]} · '+row['id'],14)
        y += 86
    text(60,height-25,"Amber: upstream proof record, not rerun here. Green: full verification record attached.",16)
    parts.append('</g></svg>')
    return '\n'.join(parts)+'\n'


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--input',type=Path,default=ROOT/'data/intervals.json')
    p.add_argument('--output',type=Path,default=ROOT/'docs/intervals.svg')
    p.add_argument('--check',action='store_true',help='Fail if committed SVG is stale')
    args=p.parse_args()
    result=render(json.loads(args.input.read_text()))
    if args.check:
        if not args.output.exists() or args.output.read_text()!=result:
            raise SystemExit('SVG is stale; run scripts/render_intervals.py')
    else:
        args.output.parent.mkdir(parents=True,exist_ok=True)
        args.output.write_text(result)

if __name__=='__main__':
    main()
