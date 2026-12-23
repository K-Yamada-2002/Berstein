import Mixed39GroupActual
import Mixed39GroupedGeometry

namespace Berstein.Mixed39.Grouped.FullPilot
open Berstein.GraphCertificate HallRay.ContinuedFraction
set_option maxHeartbeats 0
set_option maxRecDepth 32768

noncomputable def edgeLo (e : Nat) : ℝ :=
  tailMap root (raw (side.transitions[e]?.getD default).lowerId)
noncomputable def edgeHi (e : Nat) : ℝ :=
  tailMap root (raw (side.transitions[e]?.getD default).upperId)

theorem edge_width_pos (e : Nat) (he : e < side.transitions.size) :
    edgeLo e < edgeHi e := by
  have all :
      ∀ k : Fin 5, let tr := side.transitions[k.val]?.getD default
      tr.lowerId < side.tails.size ∧ tr.upperId < side.tails.size ∧
        (folded tr.lowerId).hi < (folded tr.upperId).lo := by decide +kernel
  have size : side.transitions.size = 5 := by decide +kernel
  have e5 : e < 5 := size ▸ he
  let tr := side.transitions[e]?.getD default
  obtain ⟨lo,hi,sep⟩ := all ⟨e,e5⟩
  have a := folded_mem tr.lowerId lo
  have b := folded_mem tr.upperId hi
  have hs : (↑(folded tr.lowerId).hi : ℝ) < ↑(folded tr.upperId).lo := by exact_mod_cast sep
  exact a.2.trans_lt (hs.trans_le b.1)

noncomputable def stepValue (v : Vertex) (p : ℝ) : ℝ :=
  let pair := localInput.pairs[v.pair]?.getD default
  3 + edgeLo pair.left + edgeLo pair.right +
    p * ((edgeHi pair.left-edgeLo pair.left) + (edgeHi pair.right-edgeLo pair.right))

theorem stepValue_eq_physical (v : Vertex) (p : ℚ) :
    stepValue v p = physicalValue
      ⟨(localInput.pairs[v.pair]?.getD default).left,
        (localInput.pairs[v.pair]?.getD default).right,p⟩ := by
  rw [physical_eq]
  unfold stepValue actualSide edgeLo edgeHi
  dsimp only
  ring

theorem point_parameter (v : Vertex) (x : ℝ)
    (hl : (localInput.pairs[v.pair]?.getD default).left < side.transitions.size)
    (hr : (localInput.pairs[v.pair]?.getD default).right < side.transitions.size)
    (hx : x ∈ Set.Icc (physicalValue (vertexLower localInput v))
      (physicalValue (vertexUpper localInput v))) :
    ∃ p ∈ Set.Icc (v.band.lo : ℝ) (v.band.hi : ℝ), x = stepValue v p := by
  have eqLo : physicalValue (vertexLower localInput v) = stepValue v v.band.lo :=
    (stepValue_eq_physical v v.band.lo).symm
  have eqHi : physicalValue (vertexUpper localInput v) = stepValue v v.band.hi :=
    (stepValue_eq_physical v v.band.hi).symm
  rw [eqLo,eqHi] at hx
  let pair := localInput.pairs[v.pair]?.getD default
  let a := 3 + edgeLo pair.left + edgeLo pair.right
  let width := (edgeHi pair.left-edgeLo pair.left) + (edgeHi pair.right-edgeLo pair.right)
  have hw : 0 < width := add_pos (sub_pos.mpr (edge_width_pos pair.left hl))
    (sub_pos.mpr (edge_width_pos pair.right hr))
  change a+(v.band.lo : ℝ)*width ≤ x ∧ x ≤ a+(v.band.hi : ℝ)*width at hx
  refine ⟨(x-a)/width, ⟨?_,?_⟩, ?_⟩
  · apply (le_div_iff₀ hw).mpr
    linarith [hx.1]
  · apply (div_le_iff₀ hw).mpr
    linarith [hx.2]
  · change x = a+(x-a)/width*width
    rw [div_mul_cancel₀ _ (ne_of_gt hw)]
    ring

/-- One actual grouped step at the archived physical cell. The common
proportion lies in an adopted destination atom in every recorded destination
bin. The actual scale-ratio transport selects one of those bins separately. -/
theorem actual_grouped_child_atom (alive : ByteArray)
    (hrows : rows.all (checkMaskRow localInput alive) = true) :
    ∀ t < localInput.types, adopted localInput alive 0 139 t = true →
    ∀ x ∈ Set.Icc (physicalValue (parentEndpoint (localInput.bands[t]?.getD default).lo))
      (physicalValue (parentEndpoint (localInput.bands[t]?.getD default).hi)),
    ∃ i, i < vertices.size ∧
      let v := vertices[i]?.getD default
      let pair := localInput.pairs[v.pair]?.getD default
      let l := side.transitions[pair.left]?.getD default
      let r := side.transitions[pair.right]?.getD default
      checkVertex localInput alive 0 139 v = true ∧
      ∃ p : ℝ, x = stepValue v p ∧ ∃ child < localInput.types,
        p ∈ Set.Icc ((localInput.bands[child]?.getD default).lo : ℝ)
          ((localInput.bands[child]?.getD default).hi : ℝ) ∧
        ∀ k, v.first ≤ k → k ≤ v.last →
          adopted localInput alive (l.state.toNat*localInput.states+r.state.toNat) k child = true := by
  intro t ht ha x hx
  obtain ⟨i,hi,hv,hmem⟩ := physical_grouped_coverage alive hrows t ht ha x hx
  let v := vertices[i]?.getD default
  obtain ⟨_,_,_,hl,hr,_,_,_,_,_,_,hm⟩ := checkVertex_structure localInput alive 0 139 v hv
  obtain ⟨p,hp,he⟩ := point_parameter v x hl hr hmem
  obtain ⟨child,hc,hs,ha⟩ := checkMergedBand_sound localInput v hm p hp
  exact ⟨i,hi,hv,p,he,child,hc,ha,checkVertex_destinations localInput alive 0 139 v hv child hc hs⟩

#print axioms actual_grouped_child_atom
end Berstein.Mixed39.Grouped.FullPilot
