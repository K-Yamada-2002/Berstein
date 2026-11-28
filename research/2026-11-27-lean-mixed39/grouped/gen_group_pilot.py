"""Extract one #39 path and exact arithmetic inputs, retaining source-hash binding."""
from pathlib import Path
import hashlib,struct,sys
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
vs=[]; groups=[]; alltypes=[]; old_paths=[]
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
  if k==139:
   alltypes.append(t)
   old_paths.append((t,[V[i] for i in vi],list(ls)))
   if t in (1,4,29):
    ids=list(range(len(vs),len(vs)+count))
    vs.extend(V[i] for i in vi)
    lo,hi={1:(1,2),4:(4,29),29:(29,30)}[t]
    assert V[vi[0]][-2]<=lo<hi<V[vi[-1]][-1]
    groups.append((lo,hi,list(range(lo,hi)),ids,list(ls)))
assert p==len(z) and vs
mask=Path(sys.argv[2]).read_bytes()
assert hashlib.sha256(mask).hexdigest()=="0f86154d2aa6a1986dc32e637b53506e845aac1bcba2aecdafe90aefacd33d93"
assert alltypes==[i for i in range(T) if mask[4448+i]]
assert sum((g[2] for g in groups),[])==alltypes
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


gs=arr(f"⟨⟨{lo}/32,{hi}/32⟩, {lyst(ts)}, {lyst(ix)}, {lyst(ls)}⟩" for lo,hi,ts,ix,ls in groups)
f=f"""import Mixed39GroupCore
namespace Berstein.Mixed39.Grouped.FullPilot
open Berstein.GraphCertificate Berstein
set_option maxRecDepth 15000
set_option maxHeartbeats 0
def rawSide : Side := ⟨{TF(parity)}, {B(shape)}, {fi.index(anchor)},
  {arr(B(tails[i])for i in fi)}, {arr(side_trans(i) for i in ei)}, #[], #[]⟩
def side : Side := (prepareSide rawSide).getD default
def localInput : Input :=
  ⟨26, {len(ei)}, 281, 32, -140, 0, {arr(B(x)for x in bands)}, {gridset}, {arr(pv)}, #[side]⟩
def vertices : Array Vertex := {arr(vtx)}
def parentRatio : QBounds := {B((grid[139][0],grid[140][1]))}
def localKnots : Array ℚ := {arr(R(k[0]) for k in bands)}.push 1
def groups : Array Group := {gs}
def selected : List Nat := {lyst(alltypes)}

theorem all_27_assigned : assignment selected groups.toList = true := by decide +kernel
theorem arithmetic_passes :
    groups.toList.all (checkGroup (endpointLeq side side parentRatio) localInput localKnots vertices) = true := by decide +kernel
def bandOrder (a b : Nat) : Bool := decide
  ((localInput.bands[a]?.getD default).lo ≤ (localInput.bands[b]?.getD default).lo)
def used (v : Vertex) : List Nat := (List.range localInput.types).filter (typeSelected v.typeMask)
def atVertex (k : Fin 8) : Vertex := vertices[k.val]?.getD default

theorem sort_is_identity (k : Fin 8) :
    (used (atVertex k)).mergeSort bandOrder = used (atVertex k) := by
  have h : ∀ j : Fin 8, (used (atVertex j)).Pairwise (fun a b => bandOrder a b = true) := by decide +kernel
  exact List.mergeSort_of_pairwise (h k)

theorem grouped_child_bands (k : Fin 8) : checkMergedBand localInput (atVertex k) = true := by
  let v := atVertex k
  have h : ∀ j : Fin 8, let w := atVertex j
      FiniteCover.check
        (fun t => let b := localInput.bands[t]?.getD default; ⟨b.lo,b.hi⟩)
        (fun a b => decide (a ≤ b)) (typeSelected w.typeMask) w.band.lo w.band.hi (used w)
        = true := by decide +kernel
  unfold checkMergedBand
  change FiniteCover.check
      (fun t => let b := localInput.bands[t]?.getD default; ⟨b.lo,b.hi⟩)
      (fun a b => decide (a ≤ b)) (typeSelected v.typeMask) v.band.lo v.band.hi
      ((used v).mergeSort bandOrder) = true
  rw [sort_is_identity k]
  exact h k

theorem grouped_child_bins :
    vertices.toList.all (fun v =>
      let p := localInput.pairs[v.pair]?.getD default
      let a := side.transitions[p.left]?.getD default
      let b := side.transitions[p.right]?.getD default
      mappedBinsCheck localInput 139 a b v) = true := by decide +kernel
theorem missing_group_rejected : assignment selected (groups.toList.drop 1) = false := by decide +kernel

#print axioms all_27_assigned
#print axioms arithmetic_passes
#print axioms grouped_child_bands
#print axioms grouped_child_bins
#print axioms missing_group_rejected
end Berstein.Mixed39.Grouped.FullPilot
"""
Path("Mixed39GroupFullPilot.lean").write_text(f)
print(f"g0/bin139 assigned {len(alltypes)} types, {len(groups)} groups, {len(vs)} path nodes")


old_rows=[f"⟨{t}, {lyst(vs.index(v) for v in vv)}, {lyst(ls)}⟩" for t,vv,ls in old_paths]
stem="""import Mixed39GroupFullPilot
namespace Berstein.Mixed39.Grouped.FullPilot
open Berstein.GraphCertificate Berstein
set_option maxRecDepth 15000
set_option maxHeartbeats 0
"""
Path("BenchmarkOriginal.lean").write_text(stem+f"""
def originalPaths : List Path := {lyst(old_rows)}
theorem accepted : originalPaths.all (checkPath (endpointLeq side side parentRatio) localInput localKnots vertices) = true := by decide +kernel
#print axioms accepted
end Berstein.Mixed39.Grouped.FullPilot
""")
Path("BenchmarkGrouped.lean").write_text(stem+"""
theorem accepted : groups.toList.all (checkGroup (endpointLeq side side parentRatio) localInput localKnots vertices) = true := by decide +kernel
#print axioms accepted
end Berstein.Mixed39.Grouped.FullPilot
""")
print("old vs grouped path nodes",sum(len(vv) for t,vv,ls in old_paths),len(vs))
