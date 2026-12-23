"""Extract one #39 path and exact arithmetic inputs, retaining source-hash binding."""
from pathlib import Path
import hashlib,struct,sys
Type=int(sys.argv[4]) if len(sys.argv)>4 else 4
assert 0<=Type<32
Name=f"Type{Type}" if len(sys.argv)>4 else "Cell4"
from fractions import Fraction
source=Path(sys.argv[1]).read_bytes()
assert hashlib.sha256(source).hexdigest()=="30c9ab07fc65114f4291227fa6fa4351ff5aee9263e9c2df3d7fcf8fdc426bf2"
s=iter(source.decode().split())
assert next(s)=="FREIMAN_DYADIC_GRAPH_V1"
def ints(k): return tuple(int(next(s)) for _ in range(k))
S,E,L,H,T,P,_=ints(7)
assert (S,L,H,T)==(26,-140,140,32)
bands=[ints(2) for _ in range(T)]
assert bands==[(i*2**43,(i+1)*2**43) for i in range(32)]
pairs=[ints(3) for _ in range(P)]
grid=[ints(2) for _ in range(H-L+2)]
width=ints(2); parity,*shape,anchor,F=ints(5)
tails=[ints(2) for _ in range(F)]
trans=[]
for _ in range(E):
 st=ints(1)[0]
 if st<0:trans.append(None);continue
 spine,tag,dl,dh,_,_,_,_,ll,uu=ints(10)
 trans.append((st,spine,tag,(dl,dh),ll,uu))
# The selected parent is geometry 0, so the same side and arguments apply twice.
z=Path(sys.argv[3]).read_bytes()
p=0
def read(fmt):
 global p
 f=struct.Struct("<"+fmt)
 v=f.unpack_from(z,p);p+=f.size
 return v
assert read("II")== (0x3143474c,0)
vs=[]; links=[]; path=[]
while True:
 (k,)=read("I")
 if k==0xffffffff:break
 (m,)=read("I")
 V=[read("IQQIIIII") for _ in range(m)]
 (n,)=read("I")
 for _ in range(n):
  t,count=read("II")
  vi=read(f"{count}I")
  ls=read(f"{count-1}I")
  if (k,t)==(139,Type):path=list(range(count));vs=[V[i] for i in vi];links=list(ls)
assert p==len(z) and vs
mask=Path(sys.argv[2]).read_bytes()
assert hashlib.sha256(mask).hexdigest()=="0f86154d2aa6a1986dc32e637b53506e845aac1bcba2aecdafe90aefacd33d93"
assert mask[4448+Type]==1
pi=sorted(set(v[0] for v in vs))
ei=sorted({0}|{j for k in pi for j in pairs[k][:2]})
fi=sorted({anchor}|{j for i in ei for j in trans[i][-2:]})
for k,_,_,a,b,ms,_,_ in vs:
 i,j,_=pairs[k]; g=trans[i][0]*26+trans[j][0]
 assert all(mask[(g*281+h)*32+t]==1 for h in range(a,b+1) for t in range(32) if ms&(1<<t))
gidx=sorted({139,140}|{j for v in vs for j in (v[3],v[4]+1)})
Q=2**48
def R(n):
 q=Fraction(n,Q);return f"({q.numerator} / {q.denominator})"
def B(i):return "⟨"+", ".join(map(R,i))+"⟩"
def TF(i):return ("true" if i else "false")
def arr(xs):return "#["+", ".join(xs)+"]"
def lyst(xs): return "["+", ".join(map(str,xs))+"]"
def side_trans(i):
 st,sp,tag,d,lo,hi=trans[i]
 return f"⟨{st}, {TF(sp)}, {tag}, {B(d)}, {fi.index(lo)}, {fi.index(hi)}⟩"
vtx=[f"⟨{pi.index(k)}, {B((lo,hi))}, {f}, {l}, {m}, {a}, {b}⟩"for k,lo,hi,f,l,m,a,b in vs]
pv=[f"⟨{ei.index(pairs[i][0])}, {ei.index(pairs[i][1])}, {TF(pairs[i][2])}⟩"for i in pi]
gridset="(Array.replicate 282 (default : QBounds))"
for i in gidx:
    gridset=f"({gridset}.set! {i} {B(grid[i])})"

# Parent ratio, boxes and transition quantities below are genuine local data;
# number only those tails, extensions and successor pairs used by this path.
f=f"""import Berstein.GraphCertificateFacts
namespace Berstein.Mixed39.{Name}
open Berstein.GraphCertificate Berstein
set_option maxRecDepth 8192
set_option maxHeartbeats 6000000

def rawSide : Side := ⟨{TF(parity)}, {B(shape)}, {fi.index(anchor)},
  {arr(B(tails[i])for i in fi)}, {arr(side_trans(i) for i in ei)}, #[], #[]⟩

def side : Side := (prepareSide rawSide).getD default

def localInput : Input :=
  ⟨26, {len(ei)}, 281, 32, -140, 0, {arr(B(x)for x in bands)},
   {gridset}, {arr(pv)}, #[side]⟩

def vertices : Array Vertex := {arr(vtx)}
def witnessPath : Path := ⟨{Type}, {lyst(path)}, {lyst(links)}⟩
def selectedTypes : List (List Nat) := {lyst(lyst(i for i in range(32) if row[5]&(1<<i)) for row in vs)}
def parentRatio : QBounds := {B((grid[139][0],grid[140][1]))}
def localKnots : Array ℚ := {arr(R(k[0]) for k in bands)}.push 1

/-- Kernel check of the endpoint-order/overlap part of one actual #39 path.
Does not assert mask admission, normalized analytic semantics or closedness. -/
theorem path_accepted :
    checkPath (endpointLeq side side parentRatio) localInput
      localKnots vertices witnessPath = true := by decide +kernel

theorem chosenRatioImagesFit :
    vertices.toList.all (fun v =>
      let p := localInput.pairs[v.pair]?.getD default
      let a := side.transitions[p.left]?.getD default
      let b := side.transitions[p.right]?.getD default
      mappedBinsCheck localInput 139 a b v) = true := by decide +kernel

private def ratLe (a b : ℚ) : Bool := decide (a ≤ b)

theorem selected_types_match :
    ((vertices.toList.zip selectedTypes).all fun (v, ts) =>
      ts == ((List.range 32).filter (typeSelected v.typeMask))) = true := by decide +kernel

theorem chosenChildBandsCover :
    ((vertices.toList.zip selectedTypes).all fun (v, ts) =>
      FiniteCover.check
        (fun t => let b := localInput.bands[t]?.getD default; ⟨b.lo,b.hi⟩)
        ratLe (typeSelected v.typeMask) v.band.lo v.band.hi ts) = true := by decide +kernel

/-- Conditional real coverage from the actual accepted finite successor path.
The delta and ratio hypotheses are the remaining analytic semantics here. -/
theorem path_covers_of_deltas (zl zr : Nat → ℝ) (ratio : ℝ)
    (hl : ∀ i < side.tails.size, ∀ j < side.tails.size,
      (side.delta i j).mem (zl i - zl j))
    (hr : ∀ i < side.tails.size, ∀ j < side.tails.size,
      (side.delta i j).mem (zr i - zr j))
    (hs : parentRatio.mem ratio) :
    let ev := endpointValue side side zl zr ratio
    ∀ x ∈ Set.Icc (ev (parentEndpoint ((localInput.bands[{Type}]?.getD default).lo)))
        (ev (parentEndpoint ((localInput.bands[{Type}]?.getD default).hi))),
      ∃ i ∈ witnessPath.vertices, i < vertices.size ∧
        x ∈ Set.Icc (ev (vertexLower localInput (vertices[i]?.getD default)))
          (ev (vertexUpper localInput (vertices[i]?.getD default))) := by
  exact checkPath_sound (endpointLeq side side parentRatio) localInput localKnots vertices
    (endpointValue side side zl zr ratio) (endpointLeq_sound side side parentRatio zl zr ratio hl hr hs)
    witnessPath path_accepted

theorem reject_no_path :
    checkPath (endpointLeq side side parentRatio) localInput
      localKnots vertices {{ witnessPath with vertices := [] }} = false := by decide +kernel

end Berstein.Mixed39.{Name}
#print axioms Berstein.Mixed39.{Name}.selected_types_match
#print axioms Berstein.Mixed39.{Name}.chosenChildBandsCover
#print axioms Berstein.Mixed39.{Name}.path_accepted
#print axioms Berstein.Mixed39.{Name}.chosenRatioImagesFit
#print axioms Berstein.Mixed39.{Name}.path_covers_of_deltas
"""
Path(f"Mixed39{Name}.lean").write_text(f)
print('datum',len(vs),'vertices',len(ei),'transitions',len(fi),'tail boxes, source witness SHA',hashlib.sha256(z).hexdigest())
