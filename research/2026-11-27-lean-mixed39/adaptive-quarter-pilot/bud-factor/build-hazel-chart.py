"""Literal chart and symbolic quadratic extrema from the pinned generator.

The generated Lean file is independently checked by ExactTailChart; the
cycle choice, algebraic identities and rounded boxes are not trusted.
"""
import json
from fractions import Fraction as F
from hashlib import sha256
from math import isqrt
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

sys.dont_write_bytecode = True
main = Path(sys.argv[1]).resolve()
work = main / "research/2026-12-20-width"
sys.path.insert(0, str(work))
from chart import Chart, cf_matrix, ratio_cuts, UNIT

cfg = json.loads((work / "hazel.json").read_text())
chart = Chart(tuple(cfg["bans"]), cfg["width"], cfg["grid"], cfg["scale"],
              split=tuple(cfg.get("split", ())), memory=cfg.get("memory", 2),
              group=cfg.get("group", ""))
def mobius(w, z):
    a, b, r = z
    p, u, q, v = cf_matrix(w)
    A,B,C,D = p+u*a,u*b,q+v*a,v*b
    norm = C*C-D*D*r
    assert norm
    return (F(A*C-B*D*r,norm),F(B*C-A*D,norm),r)

def endpoint(t):
    p,u,q,v = cf_matrix(t.period)
    disc=(q-u)**2+4*v*p
    [(rad,k)] = [(rad,isqrt(disc//rad)) for rad in (10,165) if isqrt(disc//rad)**2*rad == disc]
    return mobius(t.prefix,(F(u-q,2*v),F(k,2*v),rad))

ext=[]
for w in chart.reps:
    p=chart.lg.scan(w)
    ext.append(tuple(endpoint(chart.lg.extremal_tail(p,low)) for low in (True,False)))
choices=[]
for nexts in chart.edges:
    allowed=[d for d,i in enumerate(nexts,1) if i>=0]
    choices.append((max(allowed),min(allowed)))
for i in range(len(ext),chart.n):
    a,b=choices[i]
    ext.append((mobius([a],ext[chart.edges[i][a-1]][1]),
                mobius([b],ext[chart.edges[i][b-1]][0])))
for i in range(chart.n):
    lo,hi=ext[i]
    a,b=choices[i]
    assert lo == mobius([a],ext[chart.edges[i][a-1]][1])
    assert hi == mobius([b],ext[chart.edges[i][b-1]][0])

def rat(q): return '('+str(q)+')'
def quad(z):
    a,b,r=z
    den=10**30
    s=isqrt(r*den*den)
    return '⟨'+', '.join([rat(a),rat(b),str(r),rat(F(s,den)),rat(F(s+1,den))])+'⟩'
def box(a,b): return f'({rat(F(a,UNIT))}, {rat(F(b,UNIT))})'
def opt(i): return f'some {i}' if i>=0 else 'none'
with TemporaryDirectory() as t:
    p=Path(t)/"chart"
    chart.write(p,cfg["ratio_parts"])
    digest=sha256(p.read_bytes()).hexdigest()

print('''import ExactTailChart
namespace Berstein.HazelChart
open Berstein.ExactTailChart
set_option maxRecDepth 100000
set_option maxHeartbeats 2000000
/-- Literal data; no theorem is inferred from the generation script. -/
''')
print(f'-- Chart SHA256: {digest}')
print('def data : Chart := #[')
for i in range(chart.n):
    nxt='['+', '.join(map(opt,chart.edges[i]))+']'
    lo,hi=ext[i]
    a,b,c,d=chart.ends[i]
    l,h=choices[i]
    print('  ⟨'+', '.join([nxt,box(*chart.shapes[i]),box(a,b),box(c,d),quad(lo),quad(hi),str(l),str(h),opt(chart.partial[i])])+'⟩,')
print(']')
print('def bans : List (List Nat) := ['+', '.join('['+', '.join(w)+']' for w in cfg["bans"])+']')
print('def cuts : List Rat := ['+', '.join(rat(F(x,UNIT)) for x in ratio_cuts(chart.width,1,chart.scale))+']')
print('''theorem checked : check data = true := by decide +kernel
theorem n_states : data.size = 42 := by decide +kernel
#print axioms checked
end Berstein.HazelChart''')
