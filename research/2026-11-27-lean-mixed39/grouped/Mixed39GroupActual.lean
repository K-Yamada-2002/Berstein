import Mixed39BoundPilot
import Mixed39Cell4Actual

namespace Berstein.Mixed39.Grouped.FullPilot
open GraphCertificate HallRay.ContinuedFraction
set_option maxRecDepth 32768
set_option maxHeartbeats 0

abbrev ternaryBox := Cell4.box
abbrev pq := Cell4.pq
abbrev ternary_mem := Cell4.ternary_mem

def profiles : Array (Array Nat × Array Nat) := #[(#[],#[3, 1, 2, 1, 3, 1, 1, 1]), (#[],#[1, 3, 1, 2, 1, 3, 1, 1]), (#[],#[1, 1, 3, 1, 2, 1, 3, 1]), (#[],#[2, 1, 3, 1, 1, 1, 3, 1]), (#[],#[2, 3, 1, 3]), (#[3],#[3, 1, 3, 2]), (#[],#[1, 1, 1, 3, 1, 2, 1, 3])]

def digits (i n : Nat) : PartialQuotient :=
  let (p,c) := profiles[i]?.getD (#[],#[1])
  pq (if n < p.size then p[n]?.getD 1 else c[(n-p.size)%c.size]?.getD 1)

/-- The old one-path pilot and this grouped pilot share the same seven
attained endpoints, shape and orientation, but use different successor
lists. Reuse the actual values and the earlier proof, not their calculation. -/
theorem shared_tails : side.tails = Cell4.side.tails := rfl
theorem shared_anchor : side.anchor = Cell4.side.anchor := rfl
theorem shared_delta (i j : Nat) : side.delta i j = Cell4.side.delta i j := rfl

noncomputable abbrev raw := Cell4.raw
abbrev root := Cell4.root
noncomputable abbrev z := Cell4.z
theorem raw_nonneg (i : Nat) : 0 ≤ raw i := Cell4.raw_nonneg i

theorem real_deltas : ∀ i < side.tails.size, ∀ j < side.tails.size,
    (side.delta i j).mem (z i - z j) := by
  simpa only [shared_tails,shared_delta] using Cell4.real_deltas

/-- Reconcile the convenient prefix/period representation in the transport
certificates with the existing seven actual values. -/
theorem digits_legacy (i n : Nat) (hi : i < 7) : digits i n = Cell4.digits i n := by
  have h : i = 0 ∨ i = 1 ∨ i = 2 ∨ i = 3 ∨ i = 4 ∨ i = 5 ∨ i = 6 := by omega
  rcases h with h|h|h|h|h|h|h <;> subst i
  all_goals try rfl
  all_goals by_cases hn : n = 0
  all_goals try subst n; rfl
  all_goals have hlt : ¬ n < 1 := by omega
  all_goals simp [digits,profiles,Cell4.digits,Cell4.periodic,hn,hlt]

def rootLower : Nat := (side.transitions[0]?.getD default).lowerId
def rootUpper : Nat := (side.transitions[0]?.getD default).upperId
abbrev folded := Cell4.folded
theorem folded_mem (i : Nat) (hi : i < side.tails.size) :
    (folded i).mem (tailMap root (raw i)) := Cell4.folded_mem i (by simpa only [shared_tails] using hi)

theorem root_order : z rootLower ≤ z rootUpper := by
  have a := folded_mem rootLower (by decide +kernel)
  have b := folded_mem rootUpper (by decide +kernel)
  have h : (folded rootLower).hi ≤ (folded rootUpper).lo := by decide +kernel
  have h' : (↑(folded rootLower).hi : ℝ) ≤ ↑(folded rootUpper).lo := by exact_mod_cast h
  exact div_le_div_of_nonneg_right (a.2.trans (h'.trans b.1))
    (Normalization.scale_pos root (raw_nonneg side.anchor)).le

noncomputable def realEndpoint : Endpoint → ℝ :=
  endpointValue side side z z 1

theorem real_cmp (a b : Endpoint) (h : endpointLeq side side parentRatio a b = true) :
    realEndpoint a ≤ realEndpoint b := by
  have hr : parentRatio.lo ≤ 1 ∧ (1 : ℚ) ≤ parentRatio.hi := by decide +kernel
  exact endpointLeq_sound side side parentRatio z z 1 real_deltas real_deltas
    ⟨by exact_mod_cast hr.1, by exact_mod_cast hr.2⟩ _ _ h

theorem real_parent_mono : Monotone (fun q : ℚ => realEndpoint (parentEndpoint q)) :=
  parent_mono side side z z (by norm_num : (0 : ℝ) ≤ 1) root_order root_order

noncomputable def physicalValue (e : Endpoint) : ℝ :=
  3 + Normalization.scale root (raw side.anchor) * realEndpoint e

noncomputable def actualSide (t : Transition) (p : ℚ) : ℝ :=
  (1-(p : ℝ))*tailMap root (raw t.lowerId) + (p : ℝ)*tailMap root (raw t.upperId)

theorem physical_eq (e : Endpoint) :
    physicalValue e =
      3 + actualSide (side.transitions[e.left]?.getD default) e.proportion +
          actualSide (side.transitions[e.right]?.getD default) e.proportion := by
  have hC := (Normalization.scale_pos root (raw_nonneg side.anchor)).ne'
  unfold physicalValue realEndpoint endpointValue sideEndpointValue actualSide z Cell4.z
  rw [shared_anchor] at hC ⊢
  dsimp only
  field_simp [hC]
  ring

/-- All actual adopted parent atoms at this cell, not just a representative
path. The raw bitmap agreement hypothesis is exercised against the full
original file by CheckActualPilot. No recursive closure is asserted. -/
theorem physical_grouped_coverage (alive : ByteArray)
    (hrows : rows.all (checkMaskRow localInput alive) = true) :
    ∀ t < localInput.types, adopted localInput alive 0 139 t = true →
    ∀ x ∈ Set.Icc (physicalValue (parentEndpoint (localInput.bands[t]?.getD default).lo))
      (physicalValue (parentEndpoint (localInput.bands[t]?.getD default).hi)),
    ∃ i, i < vertices.size ∧ checkVertex localInput alive 0 139 (vertices[i]?.getD default) = true ∧
      x ∈ Set.Icc (physicalValue (vertexLower localInput (vertices[i]?.getD default)))
        (physicalValue (vertexUpper localInput (vertices[i]?.getD default))) := by
  intro t ht ha x hx
  let C := Normalization.scale root (raw side.anchor)
  have hC : 0 < C := Normalization.scale_pos _ (raw_nonneg _)
  change 3 + C * _ ≤ x ∧ x ≤ 3 + C * _ at hx
  obtain ⟨i,hi,hv,hh⟩ :=
    real_parent_coverage alive hrows realEndpoint real_cmp real_parent_mono t ht ha ((x-3)/C)
      ⟨(le_div_iff₀ hC).2 (by linarith [hx.1]), (div_le_iff₀ hC).2 (by linarith [hx.2])⟩
  refine ⟨i,hi,hv,?_,?_⟩
  · change 3 + C * _ ≤ x
    have h := (le_div_iff₀ hC).1 hh.1
    linarith
  · change x ≤ 3 + C * _
    have h := (div_le_iff₀ hC).1 hh.2
    linarith

#print axioms real_deltas
#print axioms physical_grouped_coverage
end Berstein.Mixed39.Grouped.FullPilot
