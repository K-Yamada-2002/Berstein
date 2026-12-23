"""Generate instantiated transport proofs from independent rational transport replay."""
import runpy
d=runpy.run_path('audit-transport.py')
parity,shape,anchor,tails,moves,B=[d[k] for k in 'parity shape anchor tails moves B'.split()]
assert parity == 0 and anchor == 0
ix=list(dict.fromkeys((a,n) for a,n,_ in B))
Bs={(a,n):c for a,n,c in B}
moveIDs=sorted({i for (l,_,r,_),_ in ix for i in (l,r)})
tailIDs=sorted({j for i in moveIDs for j in moves[i][4:]}|{anchor})
print('''import AdaptiveSample
import AdaptiveTransport

namespace Berstein.AdaptiveQuarter
open Berstein QBounds
set_option maxRecDepth 50000
set_option maxHeartbeats 3000000
set_option linter.unnecessarySeqFocus false
''')
print(f'def sampleShape : QBounds := ⟨dy {shape[0]}, dy {shape[1]}⟩')
print('def sampleTails : Nat → QBounds')
for i in tailIDs:
    l,u=tails[i]
    print(f'  | {i} => ⟨dy {l}, dy {u}⟩')
print('  | _ => ⟨0, 1⟩')
print('def sampleMoves : Nat → (Nat × Nat)')
for i in moveIDs:
    l,u=moves[i][4:]
    print(f'  | {i} => ({l}, {u})')
print('  | _ => (0, 0)')
print('''
theorem sampleTails_lower (i : Nat) : 0 ≤ (sampleTails i).lo := by
  unfold sampleTails
  split <;> norm_num [dy, unit]

noncomputable def interp (F : Nat → ℝ) (i k : Nat) : ℝ :=
  let m := sampleMoves i
  (1-(k:ℝ)/64)*F m.1 + ((k:ℝ)/64)*F m.2

noncomputable def evalState0 (r : ℝ) (F G : Nat → ℝ) (l q k : Nat) : ℝ :=
  interp F l k + r * interp G q k

theorem eval_diff {r p q : ℝ} {F G : Nat → ℝ}
    {a b k c d j : Nat} (hr : 0 ≤ r)
    (hl : p ≤ interp F a k - interp F c j)
    (hq : q ≤ interp G b k - interp G d j) :
    p+r*q ≤ evalState0 r F G a b k - evalState0 r F G c d j := by
  unfold evalState0
  linarith [mul_le_mul_of_nonneg_left hq hr]

noncomputable def modelCoords (r : ℝ) (t : Nat → ℝ) : Nat → ℝ :=
  coord false r (t 0) ∘ t
''')
for idx, (a,n) in enumerate(ix):
    l,k,r,j=a
    terms=Bs[(a,n)]
    ls='['+', '.join(f'⟨{x}, {y}, {v}⟩' for x,y,v,_ in terms)+']'
    print(f'''private def term{idx} : List TransportTerm := {ls}

private theorem t{idx} {{r : ℝ}} {{t : Nat → ℝ}} (hr : sampleShape.mem r)
    (ht : ∀ i, (sampleTails i).mem (t i)) :
    (dy ({n}) : ℝ) ≤ interp (modelCoords r t) {l} {k} - interp (modelCoords r t) {r} {j} := by''')
    # Use a different binder name for the shape, not the right move index.
    # The bound and transport arithmetic are witnessed solely by rationals.
    print(f'''  have hv : dy ({n}) ≤ transportLower false sampleShape 0 sampleTails term{idx} := by decide +kernel
  have hw : ∀ k ∈ term{idx}, 0 ≤ k.weight := by
    simp [term{idx}]{(" <;> norm_num" if terms else "")}
  have hs := transport_sound (parity := false) (a := 0) hr
    (by decide +kernel) ht sampleTails_lower hw
  change (_ : ℝ) ≤ transportEval (modelCoords r t) term{idx} at hs
  have hlin (F : Nat → ℝ) : transportEval F term{idx} =
      interp F {l} {k} - interp F {r} {j} := by
    norm_num [term{idx}, transportEval, interp, sampleMoves] <;> ring
  rw [hlin] at hs
  exact (by exact_mod_cast hv : (dy ({n}) : ℝ) ≤ _).trans hs
''')
print('theorem sampleState0_local (p : Piece) (hp : p ∈ samples) {lambda l r : ℝ}')
print('    (hRatio : 0 ≤ lambda) (hl : sampleShape.mem l) (hr : sampleShape.mem r)')
print('    {X Y : Nat → ℝ} (hX : ∀ i, (sampleTails i).mem (X i))')
print('    (hY : ∀ i, (sampleTails i).mem (Y i)) :')
print('    let f := evalState0 lambda (modelCoords l X) (modelCoords r Y)')
print('    localBounds (f 0 0 28) (f 0 0 29) (p.hops.map (fun h => h.interval f)) p.bounds lambda := by')
print('  have h : p = sample0 ∨ p = sample1 ∨ p = sample2 ∨ p = sample3 := by simpa [samples] using hp')
print('  rcases h with rfl | rfl | rfl | rfl')
bs=enumerate(B[::2])
for n,size in enumerate([4,9,8,5]):
    print('  · refine '+('⟨?_, '*(size-1))+'?_ '+('⟩'*(size-1)))
    for _,(i,b) in zip(range(size),bs):
        a,c=B[2*i],B[2*i+1]
        u,v=[ix.index((x,y)) for x,y,_ in [a,c]]
        print(f'    · exact eval_diff hRatio (t{u} hl hX) (t{v} hr hY)')
print('\n#print axioms sampleState0_local\nend Berstein.AdaptiveQuarter')
