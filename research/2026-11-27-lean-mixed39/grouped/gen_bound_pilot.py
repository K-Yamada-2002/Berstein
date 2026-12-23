"""Bind the grouped sample to original physical bitmap addresses."""
from pathlib import Path
import runpy, sys
x=runpy.run_path('gen_group_pilot.py')
mask=x['mask']; pairs=x['pairs']; trans=x['trans']; vs=x['vs']
keys={(0,139)}
for k,_,_,a,b,_,_,_ in vs:
    i,j,_=pairs[k];g=trans[i][0]*26+trans[j][0]
    keys.update((g,o) for o in range(a,b+1))
keys=sorted(keys)
def row(g,b):
    off=(g*281+b)*32
    z=mask[off:off+32];assert len(z)==32 and set(z)<={0,1}
    return sum(v<<j for j,v in enumerate(z))
entries=[(g,b,row(g,b)) for g,b in keys]
print('required mask rows',len(entries),'payload bytes',len(entries)*32)
Path('pilot-mask-rows.raw').write_bytes(b''.join(mask[(g*281+b)*32:(g*281+b+1)*32] for g,b in keys))
txt='['+', '.join(f'⟨{g},{b},{m}⟩' for g,b,m in entries)+']'
k,_,_,a,b,m,_,_=vs[0]; i,j,_=pairs[k]; cg=trans[i][0]*26+trans[j][0]
assert (cg,a)!=(0,139)
ck=next(t for t in range(32)if m>>t&1)
assert row(cg,a)>>ck&1 and row(0,139)>>1&1
print('parent control',0,139,1,'child control',cg,a,ck)
Path('Mixed39BoundPilot.lean').write_text(f"""import Mixed39GroupFullPilot
import Mixed39GroupRows

namespace Berstein.Mixed39.Grouped.FullPilot
open Berstein.GraphCertificate
set_option maxRecDepth 32768
set_option maxHeartbeats 0

def rows : List MaskRow := {txt}
def originalPairs : Array Nat := {x['arr'](str(i) for i in x['pi'])}
def originalExtensions : Array Nat := {x['arr'](str(i) for i in x['ei'])}
def originalTails : Array Nat := {x['arr'](str(i) for i in x['fi'])}
def originalGridCuts : List Nat := {x['lyst'](x['gidx'])}
def parentControlOffset : Nat := 4449
def childControlOffset : Nat := {(cg*281+a)*32+ck}
def expectedBits : List Nat := (List.range localInput.types).filter (maskAt rows 0 139)
theorem parent_bits : expectedBits = selected := by decide +kernel

theorem parent_row_present : ∃ r, rows.find? (fun z => z.geometry == 0 && z.bin == 139) = some r := by
  refine ⟨⟨0,139,{row(0,139)}⟩,?_⟩
  decide +kernel

theorem vertex_passes (k : Fin 8) : vertexAgainst localInput (maskAt rows) 0 139 (atVertex k) = true := by
  rw [vertexAgainst_certifiedBand _ _ _ _ _ (grouped_child_bands k)]
  have h : ∀ j : Fin 8, vertexAgainstWith localInput (fun _ => true) (maskAt rows) 0 139 (atVertex j) = true := by
    decide +kernel
  exact h k

theorem vertices_pass : vertices.toList.all (vertexAgainst localInput (maskAt rows) 0 139) = true := by
  apply List.all_eq_true.mpr
  intro v hv
  have hvm : v ∈ vertices := by simpa using hv
  obtain ⟨i,hi,he⟩ := Array.getElem_of_mem hvm
  have hh : i < 8 := by simpa [vertices] using hi
  have H := vertex_passes ⟨i,hh⟩
  simp only [atVertex, Array.getElem?_eq_getElem hi, Option.getD_some, he] at H
  exact H

theorem accepted : checkWindow (endpointLeq side side parentRatio) localInput rows 0 139
    localKnots vertices groups.toList = true := by
  unfold checkWindow
  change (decide (139 < localInput.bins) && assignment expectedBits groups.toList && _ && _) = true
  simp only [parent_bits, all_27_assigned, vertices_pass,
    arithmetic_passes, Bool.and_true]
  decide +kernel

def flipBit (rows : List MaskRow) (g b t : Nat) : List MaskRow :=
  rows.map fun r => if r.geometry == g && r.bin == b then
    {{ r with mask := r.mask ^^^ (1 <<< t.toUInt32) }} else r

theorem absent_parent_rejected :
    assignment ((List.range localInput.types).filter (maskAt (flipBit rows 0 139 1) 0 139)) groups.toList = false := by
  decide +kernel

theorem absent_child_rejected :
    vertexAgainst localInput (maskAt (flipBit rows {cg} {a} {ck})) 0 139 (atVertex 0) = false := by
  rw [vertexAgainst_certifiedBand _ _ _ _ _ (grouped_child_bands 0)]
  decide +kernel

theorem real_parent_coverage (alive : ByteArray) (hrows : rows.all (checkMaskRow localInput alive) = true)
    (ev : Endpoint → ℝ)
    (hcmp : ∀ a b, endpointLeq side side parentRatio a b = true → ev a ≤ ev b)
    (hmono : Monotone (fun q : ℚ => ev (parentEndpoint q))) :
    ∀ t < localInput.types, adopted localInput alive 0 139 t = true →
    ∀ x ∈ Set.Icc (ev (parentEndpoint (localInput.bands[t]?.getD default).lo))
      (ev (parentEndpoint (localInput.bands[t]?.getD default).hi)),
    ∃ i, i < vertices.size ∧ checkVertex localInput alive 0 139 (vertices[i]?.getD default) = true ∧
      x ∈ Set.Icc (ev (vertexLower localInput (vertices[i]?.getD default)))
        (ev (vertexUpper localInput (vertices[i]?.getD default))) :=
  checkWindow_coverage (endpointLeq side side parentRatio) localInput alive rows 0 139
    localKnots vertices groups.toList ev hcmp hmono hrows parent_row_present accepted

#print axioms real_parent_coverage
#print axioms absent_parent_rejected
#print axioms absent_child_rejected
end Berstein.Mixed39.Grouped.FullPilot
""")
