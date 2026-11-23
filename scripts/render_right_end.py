#!/usr/bin/env python3
"""Deterministic right-end SVG (stdlib only); exact CF data, approximate pixel locations."""
import argparse
from decimal import Decimal, localcontext
from fractions import Fraction as Q
from html import escape
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "data/right-end.json"
TARGET = ROOT / "docs/right-end.svg"
GREEN, RED, GRAY, INK = "#12836b", "#a33a3a", "#e3e7eb", "#233344"


def tail_bounds(prefix, period):
    assert period and all(c in "1234" for c in prefix + period)
    a, b = Q(0), Q(1)
    for digit in reversed(prefix + period * 32):
        a, b = 1 / (int(digit) + b), 1 / (int(digit) + a)
    return a, b


def fmt_fraction(q, digits):
    with localcontext() as ctx:
        ctx.prec = 40
        return f"{Decimal(q.numerator)/Decimal(q.denominator):.{digits}f}"


def render(data):
    pts = {"4.52": Q("4.52")}
    bounds = {"4.52": (pts["4.52"], pts["4.52"])}
    for name, e in data["endpoints"].items():
        a, b = zip(*(tail_bounds(*t) for t in e["tails"]))
        lo, hi = e["center"] + sum(a), e["center"] + sum(b)
        assert hi - lo < Q("1e-28")
        bounds[name] = (lo, hi)
        pts[name] = (lo + hi) / 2
    names = ["4.52", "alpha", "beta", "gamma", "delta"]
    assert all(bounds[a][1] < bounds[b][0] for a, b in zip(names,names[1:]))
    included = tuple(pts[name] for name in data["interval"])
    gaps = [tuple(pts[name] for name in g) for g in data["gaps"]]
    assert data["interval"] == ["4.52", "alpha"]
    assert data["gaps"] == [["alpha","beta"],["gamma","delta"]]
    svg = ['<svg xmlns="http://www.w3.org/2000/svg" width="940" height="420" viewBox="0 0 940 420" role="img" aria-labelledby="title desc">',
           '<title id="title">The verified right endpoint and two neighboring gaps</title>',
           '<desc id="desc">Three separate linear scales. Green denotes proved inclusion in both spectra, red denotes open maximal gaps in both, and gray is not classified here.</desc>',
           '<rect width="940" height="420" fill="white"/>',
           '<g font-family="DejaVu Sans, sans-serif" fill="#233344">']
    def label(x,y,txt,size=14,anchor="start",bold=False):
        svg.append(f'<text x="{x}" y="{y}" font-size="{size}" text-anchor="{anchor}"'+(' font-weight="bold"' if bold else '')+f'>{escape(txt)}</text>')
    def rect(x,y,w,h,c):
        svg.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{c}"/>')
    def line(x,y,u,v,c=INK):
        svg.append(f'<line x1="{x}" y1="{y}" x2="{u}" y2="{v}" stroke="{c}"/>')
    def panel(y,title,a,b,ticks,markers,gaplabels):
        label(48,y-5,title,16,bold=True)
        def x(q): return round(48+(q-a)*Q(844)/(b-a),3)
        def band(lo,hi,c):
            lo,hi=max(lo,a),min(hi,b)
            if lo < hi:
                w=x(hi)-x(lo)
                if w:
                    rect(float(x(lo)),y+11,float(w),22,c)
        rect(48,y+11,844,22,GRAY)
        band(*included,GREEN)
        for g in gaps: band(*g,RED)
        for q,s in ticks:
            xx=float(x(q)); line(xx,y+33,xx,y+38); label(xx,y+54,s,12,"middle")
        for name,s,dx,dy in markers:
            xx=float(x(pts[name]))
            line(xx,y+11,xx,y+33)
            label(xx+dx,y+dy,s,15,"middle",True)
        for idx,s in gaplabels:
            g=gaps[idx]
            xx=float(x((g[0]+g[1])/2))
            svg.append(f'<text x="{xx}" y="{y+27}" font-size="13" fill="white" text-anchor="middle">{escape(s)}</text>')
    label(48,32,"Right of 4.52: verified component and nearby gaps",24,bold=True)
    for x,col,txt in [(48,GREEN,"Proved in L ∩ M"),(261,RED,"Open gap in both"),(475,GRAY,"Not classified here")]:
        rect(x,48,16,12,col); label(x+23,59,txt)
    panel(95,"1. Attachment from 4.52",Q("4.52"),Q("4.52086"),
          [(Q(t),t) for t in ("4.52","4.5202","4.5204","4.5206","4.5208")],
          [("alpha","α",0,9)],[])
    panel(183,"2. Zoom near α (horizontal unit: 10⁻⁹ above 4.52079422)",
          Q("4.52079422"),Q("4.52079434"),
          [(Q("4.52079422")+n*Q("1e-9"),str(n)) for n in range(0,121,20)],
          [("alpha","α",0,9),("gamma","γ",0,9),("delta","δ",0,9)],[(1,"Gap 2")])
    panel(271,"3. Zoom on Gap 1 (horizontal unit: 10⁻¹¹ above 4.52079422588)",
          Q("4.52079422588"),Q("4.52079422599"),
          [(Q("4.52079422588")+n*Q("1e-11"),str(n)) for n in range(0,12,2)],
          [("alpha","α",0,9),("beta","β",0,9)],[(0,"Gap 1")])
    label(48,349,"α ≈ "+fmt_fraction(pts["alpha"],18)+"  ·  β ≈ "+fmt_fraction(pts["beta"],18),13)
    label(48,370,"γ ≈ "+fmt_fraction(pts["gamma"],18)+"  ·  δ ≈ "+fmt_fraction(pts["delta"],18),13)
    label(48,399,"The gaps are (α, β) and (γ, δ); all labeled endpoints belong to both spectra. Each panel has its own linear scale.",13)
    return "\n".join(svg+["</g>","</svg>",""])


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--check", action="store_true")
    args = p.parse_args()
    output = render(json.loads(SOURCE.read_text(encoding="utf-8")))
    if args.check:
        if not TARGET.exists() or TARGET.read_bytes() != output.encode("utf-8"):
            p.error("docs/right-end.svg is not up to date")
    else:
        TARGET.write_bytes(output.encode("utf-8"))
