import Mixed39GroupFullPilot
import Mixed39GroupRows

namespace Berstein.Mixed39.Grouped.FullPilot
open Berstein.GraphCertificate
set_option maxRecDepth 32768
set_option maxHeartbeats 0

def rows : List MaskRow := [⟨0,41,1610096634⟩, ⟨0,42,1610096634⟩, ⟨0,43,1610096638⟩, ⟨0,139,1073741810⟩, ⟨1,65,536870904⟩, ⟨1,66,536870904⟩, ⟨1,67,536870910⟩, ⟨3,5,2096635790⟩, ⟨3,6,2095587214⟩, ⟨9,30,2147237886⟩, ⟨9,31,2147237886⟩, ⟨9,32,2147237886⟩, ⟨27,137,1342177276⟩, ⟨27,138,1342177276⟩, ⟨27,139,1342177276⟩, ⟨27,140,1342177276⟩, ⟨27,141,1342177276⟩]
def originalPairs : Array Nat := #[0, 1, 2, 3, 121]
def originalExtensions : Array Nat := #[0, 1, 2, 3, 4]
def originalTails : Array Nat := #[0, 1, 2, 3, 4, 5, 6]
def originalGridCuts : List Nat := [5, 7, 30, 33, 41, 44, 65, 68, 137, 139, 140, 142]
def parentControlOffset : Nat := 4449
def childControlOffset : Nat := 27137
def expectedBits : List Nat := (List.range localInput.types).filter (maskAt rows 0 139)
theorem parent_bits : expectedBits = selected := by decide +kernel

theorem parent_row_present : ∃ r, rows.find? (fun z => z.geometry == 0 && z.bin == 139) = some r := by
  refine ⟨⟨0,139,1073741810⟩,?_⟩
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
    { r with mask := r.mask ^^^ (1 <<< t.toUInt32) } else r

theorem absent_parent_rejected :
    assignment ((List.range localInput.types).filter (maskAt (flipBit rows 0 139 1) 0 139)) groups.toList = false := by
  decide +kernel

theorem absent_child_rejected :
    vertexAgainst localInput (maskAt (flipBit rows 3 5 1)) 0 139 (atVertex 0) = false := by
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
