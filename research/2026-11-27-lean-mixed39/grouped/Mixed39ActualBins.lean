import Mixed39ActualTransport

namespace Berstein.Mixed39.Grouped.FullPilot
open Berstein.GraphCertificate HallRay.ContinuedFraction
set_option maxHeartbeats 0
set_option maxRecDepth 32768

def anchorEnclosure (e : Nat) : QBounds :=
  CFPrefixBounds.enclose ((List.range 28).map (attach [] (period e false))) ternaryBox

theorem child_tail_nonneg (e : Nat) : 0 ≤ childTail e false :=
  (value_zero_mem_Icc (attach [] (period e false))).1

theorem anchorEnclosure_sound (e : Nat) (he : e < 5) :
    (anchorEnclosure e).mem (childTail e false) := by
  apply CFPrefixBounds.value_sound
  · decide +kernel
  · apply ternary_mem
    intro n
    have hp : ∀ j : Fin 5, (period j.val false).toList.all (· ≤ 3) = true ∧
        (period j.val false).size = 8 := by decide +kernel
    obtain ⟨h0,h1⟩ := hp ⟨e,he⟩
    simpa [attach, Cell4.periodic, h1] using Cell4.periodic_le (period e false) h0 (28+n)

def denomEnclosure (w : Word) (b : QBounds) : QBounds :=
  QBounds.add (QBounds.point ((mobiusCoeffs w).C : ℚ))
    (QBounds.mul (QBounds.point ((mobiusCoeffs w).D : ℚ)) b)

theorem denomEnclosure_sound (w : Word) (b : QBounds) (x : ℝ) (h : b.mem x) :
    (denomEnclosure w b).mem ((mobiusCoeffs w).C+(mobiusCoeffs w).D*x) := by
  simpa only [denomEnclosure, Rat.cast_natCast] using
    QBounds.add_sound _ _ _ _ (QBounds.point_sound ((mobiusCoeffs w).C : ℚ))
      (QBounds.mul_sound _ _ _ _ (QBounds.point_sound ((mobiusCoeffs w).D : ℚ)) h)

def childDen (e : Nat) : QBounds := denomEnclosure (childWord e) (anchorEnclosure e)
def childD2 (e : Nat) : QBounds := QBounds.mul (childDen e) (childDen e)
def scaleEnclosure (e : Nat) : QBounds := QBounds.invPos (childD2 e)
noncomputable def childScale (e : Nat) : ℝ := Normalization.scale (childWord e) (childTail e false)

theorem scale_pos (e : Nat) : 0 < childScale e :=
  Normalization.scale_pos _ (child_tail_nonneg e)

theorem scaleEnclosure_sound (e : Nat) (he : e < 5) :
    (scaleEnclosure e).mem (childScale e) := by
  have h := denomEnclosure_sound (childWord e) (anchorEnclosure e) (childTail e false) (anchorEnclosure_sound e he)
  have hh := QBounds.mul_sound _ _ _ _ h h
  have hp : ∀ j : Fin 5, 0 < (childD2 j.val).lo := by decide +kernel
  simpa only [scaleEnclosure, childD2, childDen, childScale, Normalization.scale, pow_two] using
    QBounds.invPos_sound _ _ hh (hp ⟨e,he⟩)

noncomputable def childRatio (v : Vertex) : ℝ :=
  let pair := localInput.pairs[v.pair]?.getD default
  childScale pair.right / childScale pair.left

def ratioEnclosure (v : Vertex) : QBounds :=
  let pair := localInput.pairs[v.pair]?.getD default
  if pair.left = pair.right then QBounds.point 1
  else QBounds.divPos (scaleEnclosure pair.right) (scaleEnclosure pair.left)

theorem ratioEnclosure_sound (v : Vertex)
    (hl : (localInput.pairs[v.pair]?.getD default).left < 5)
    (hr : (localInput.pairs[v.pair]?.getD default).right < 5) :
    (ratioEnclosure v).mem (childRatio v) := by
  let pair := localInput.pairs[v.pair]?.getD default
  change (if pair.left = pair.right then QBounds.point 1 else
    QBounds.divPos (scaleEnclosure pair.right) (scaleEnclosure pair.left)).mem
    (childScale pair.right / childScale pair.left)
  split
  · rename_i he
    rw [he, div_self (ne_of_gt (scale_pos pair.right))]
    simpa only [Rat.cast_one] using QBounds.point_sound 1
  · have hp : ∀ j : Fin 5, 0 < (scaleEnclosure j.val).lo := by decide +kernel
    exact QBounds.divPos_sound _ _ _ _ (scaleEnclosure_sound _ hr)
      (scaleEnclosure_sound _ hl) (hp ⟨pair.left,hl⟩)

def cutQ (k : Nat) : ℚ := (51/50 : ℚ)^((k : ℤ)-140)
def chosenBin (i : Nat) : Nat := (#[6,6,32,6,43,67,67,139] : Array Nat)[i]?.getD 0

theorem actual_child_bin (i : Nat) (hi : i < vertices.size) :
    let v := vertices[i]?.getD default
    let k := chosenBin i
    v.first ≤ k ∧ k ≤ v.last ∧
      (cutQ k : ℝ) ≤ childRatio v ∧ childRatio v ≤ (cutQ (k+1) : ℝ) := by
  let v := vertices[i]?.getD default
  have size : vertices.size = 8 := by decide +kernel
  have hi8 : i < 8 := size ▸ hi
  have h : ∀ j : Fin 8, let w := atVertex j
      let k := chosenBin j.val
      let pair := localInput.pairs[w.pair]?.getD default
      pair.left < 5 ∧ pair.right < 5 ∧ w.first ≤ k ∧ k ≤ w.last ∧
        cutQ k ≤ (ratioEnclosure w).lo ∧ (ratioEnclosure w).hi ≤ cutQ (k+1) := by
    decide +kernel
  obtain ⟨hl,hr,hk0,hk1,hbound0,hbound1⟩ := h ⟨i,hi8⟩
  have hratio := ratioEnclosure_sound v hl hr
  change v.first ≤ chosenBin i ∧ chosenBin i ≤ v.last ∧ _ ∧ _
  exact ⟨hk0,hk1,(Rat.cast_mono hbound0).trans hratio.1,
    hratio.2.trans (Rat.cast_mono hbound1)⟩

/-- A complete physical successor step on the pilot cell: real transported
child endpoints, actual ratio in the explicit destination bin, and an
original adopted destination atom. Bitmap matching remains a separately
checked input, and this theorem does not assert a second step. -/
theorem actual_grouped_successor (alive : ByteArray)
    (hrows : rows.all (checkMaskRow localInput alive) = true) :
    ∀ t < localInput.types, adopted localInput alive 0 139 t = true →
    ∀ x ∈ Set.Icc (physicalValue (parentEndpoint (localInput.bands[t]?.getD default).lo))
      (physicalValue (parentEndpoint (localInput.bands[t]?.getD default).hi)),
    ∃ i, i < vertices.size ∧
      let v := vertices[i]?.getD default
      let pair := localInput.pairs[v.pair]?.getD default
      let l := side.transitions[pair.left]?.getD default
      let r := side.transitions[pair.right]?.getD default
      let k := chosenBin i
      ((cutQ k : ℝ) ≤ childRatio v ∧ childRatio v ≤ (cutQ (k+1) : ℝ)) ∧
      ∃ p : ℝ, x = 3 + childInterp pair.left p + childInterp pair.right p ∧
        ∃ child < localInput.types,
          adopted localInput alive (l.state.toNat*localInput.states+r.state.toNat) k child = true ∧
          p ∈ Set.Icc ((localInput.bands[child]?.getD default).lo : ℝ)
            ((localInput.bands[child]?.getD default).hi : ℝ) := by
  intro t ht ha x hx
  obtain ⟨i,hi,hv,p,hx',child,hchild,hp,hbits⟩ :=
    actual_grouped_child_atom alive hrows t ht ha x hx
  have hratio := actual_child_bin i hi
  let v := vertices[i]?.getD default
  obtain ⟨_,_,_,hl,hr,_,_,_,_,_,_,_⟩ := checkVertex_structure localInput alive 0 139 v hv
  refine ⟨i,hi,⟨⟨hratio.2.2.1,hratio.2.2.2⟩,p,?_,child,hchild,?_,hp⟩⟩
  · exact hx'.trans (stepValue_actual_child v p hl hr)
  · exact hbits _ hratio.1 hratio.2.1

#print axioms actual_child_bin
#print axioms actual_grouped_successor
end Berstein.Mixed39.Grouped.FullPilot
