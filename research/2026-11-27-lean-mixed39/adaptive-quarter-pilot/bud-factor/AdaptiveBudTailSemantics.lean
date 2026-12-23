import AdaptiveBudBellman

namespace Berstein.AdaptiveBudPacket
open Berstein.AdaptiveWidthGeometry
open HallRay.ContinuedFraction
open Filter
open scoped Topology

def StateEnclosure (i : Nat) : Bool :=
  0 ≤ sides[i]!.m.1 && sides[i]!.m.2 ≤ sides[i]!.M.1 && sides[i]!.M.2 ≤ 1

theorem state_enclosures : (List.range 15).all StateEnclosure = true := by decide +kernel

theorem endpoint_order {i : Nat} (hi : i < 15) :
    0 ≤ exactLo i ∧ exactLo i ≤ exactHi i ∧ exactHi i ≤ 1 := by
  have H := List.all_eq_true.mp state_enclosures i (List.mem_range.mpr hi)
  simp only [StateEnclosure, Bool.and_eq_true, decide_eq_true_eq] at H
  obtain ⟨⟨h0,h1⟩,h2⟩ := H
  obtain ⟨hm,hM⟩ := exact_data_enclosed i hi
  have h0' : (0:ℝ) ≤ sides[i]!.m.1 := by exact_mod_cast h0
  have h1' : (sides[i]!.m.2:ℝ) ≤ sides[i]!.M.1 := by exact_mod_cast h1
  have h2' : (sides[i]!.M.2:ℝ) ≤ 1 := by exact_mod_cast h2
  exact ⟨h0'.trans hm.1, hm.2.trans (h1'.trans hM.1), hM.2.trans h2'⟩

theorem edge_maps_hull {i j : Nat} {d : PartialQuotient}
    (hi : i < 15) (hj : j < 15) (he : edge i d.val = some j)
    {x : ℝ} (hx : exactLo j ≤ x ∧ x ≤ exactHi j) :
    exactLo i ≤ 1/((d.val : ℝ)+x) ∧ 1/((d.val : ℝ)+x) ≤ exactHi i := by
  have hh := edge_hull he
  unfold LegalHull actualChild exactData at hh
  simp only [List.length_cons, List.length_nil, Nat.zero_add, Nat.reduceMod, Nat.reduceEqDiff,
    if_false, wordImage] at hh
  have hd : (0 : ℝ) < d.val := by exact_mod_cast d.property
  have hl := endpoint_order hj
  have h0 := hl.1.trans hx.1
  have hhi := hl.1.trans hl.2.1
  exact ⟨hh.1.trans (one_div_le_one_div_of_le (by positivity) (add_le_add_right hx.2 _)),
    (one_div_le_one_div_of_le (add_pos_of_pos_of_nonneg hd hl.1) (add_le_add_right hx.1 _)).trans hh.2.2⟩

theorem finite_path_hull (n : Nat) (u : Nat → PartialQuotient) (s : Nat → Nat)
    (hs : ∀ k, s k < 15) (he : ∀ k, edge (s k) (u k).val = some (s (k+1))) :
    let x := tailMap ((List.range n).map u) (exactLo (s n))
    exactLo (s 0) ≤ x ∧ x ≤ exactHi (s 0) := by
  induction n generalizing u s with
  | zero =>
    exact ⟨le_rfl,(endpoint_order (hs 0)).2.1⟩
  | succ n ih =>
    have ht := ih (fun k => u (k+1)) (fun k => s (k+1)) (fun k => hs (k+1)) (fun k => he (k+1))
    simp only [List.range_succ_eq_map,List.map_cons,List.map_map,Function.comp_def,Nat.succ_eq_add_one,
      tailMap_cons]
    exact edge_maps_hull (hs 0) (hs 1) (he 0) ht

theorem infinite_path_hull (u : Nat → PartialQuotient) (s : Nat → Nat)
    (hs : ∀ k, s k < 15) (he : ∀ k, edge (s k) (u k).val = some (s (k+1))) :
    exactLo (s 0) ≤ value 0 u ∧ value 0 u ≤ exactHi (s 0) := by
  have H (k : Nat) :=
    abs_value_zero_sub_tailMap_prefix_le u (2*k)
      (t := exactLo (s (2*k))) ⟨(endpoint_order (hs (2*k))).1,
        (endpoint_order (hs (2*k))).2.1.trans (endpoint_order (hs (2*k))).2.2⟩
  have hz : Tendsto (fun k : Nat => (1:ℝ)/4^k) atTop (𝓝 0) := by
    simpa [one_div, inv_pow] using
      tendsto_pow_atTop_nhds_zero_of_lt_one (show (0:ℝ) ≤ 1/4 by norm_num) (show (1:ℝ)/4 < 1 by norm_num)
  have hl (k : Nat) : exactLo (s 0) - value 0 u ≤ 1/4^k := by
    have hh := H k
    rw [show 2*k/2=k by omega] at hh
    have hg := finite_path_hull (2*k) u s hs he
    have hab := (abs_le.mp hh).1
    linarith [hg.1]
  have hu (k : Nat) : value 0 u - exactHi (s 0) ≤ 1/4^k := by
    have hh := H k
    rw [show 2*k/2=k by omega] at hh
    have hg := finite_path_hull (2*k) u s hs he
    have hab := (abs_le.mp hh).2
    linarith [hg.2]
  constructor
  · have hh := ge_of_tendsto hz (Eventually.of_forall hl)
    linarith
  · have hh := ge_of_tendsto hz (Eventually.of_forall hu)
    linarith

def extremePair (i : Nat) (low : Bool) : Nat → Nat × Bool
  | 0 => (i,low)
  | n+1 => let p := extremePair i low n; (child p.1 p.2,!p.2)

theorem extreme_state {i : Nat} (hi : i < 15) (low : Bool) (n : Nat) :
    (extremePair i low n).1 < 15 := by
  induction n with
  | zero => exact hi
  | succ n ih => exact (choices_valid ih (extremePair i low n).2).2.1

def extremeDigits {i : Nat} (hi : i < 15) (low : Bool) (n : Nat) : PartialQuotient :=
  ⟨choice (extremePair i low n).1 (extremePair i low n).2,
    (choices_valid (extreme_state hi low n) (extremePair i low n).2).1⟩

theorem extreme_legal {i : Nat} (hi : i < 15) (low : Bool) (n : Nat) :
    edge (extremePair i low n).1 (extremeDigits hi low n).val =
      some (extremePair i low (n+1)).1 :=
  (choices_valid (extreme_state hi low n) (extremePair i low n).2).2.2

theorem extreme_finite {i : Nat} (hi : i < 15) (low : Bool) (n : Nat) :
    tailMap ((List.range n).map (extremeDigits hi low))
      (endpoint (extremePair i low n).1 (extremePair i low n).2) = endpoint i low := by
  induction n with
  | zero => rfl
  | succ n ih =>
    rw [List.range_succ, List.map_append, tailMap_append]
    simp only [List.map_singleton,tailMap_cons,tailMap_nil]
    have h := step_exact (extreme_state hi low n) (extremePair i low n).2
    change tailMap _ (1/((choice (extremePair i low n).1 (extremePair i low n).2 : ℝ) +
        endpoint (child (extremePair i low n).1 (extremePair i low n).2) (!(extremePair i low n).2))) = _
    rw [← h]
    exact ih

theorem endpoint_in_unit {i : Nat} (hi : i < 15) (low : Bool) :
    endpoint i low ∈ Set.Icc (0:ℝ) 1 := by
  have h := endpoint_order hi
  cases low
  · exact ⟨h.1.trans h.2.1,h.2.2⟩
  · exact ⟨h.1,h.2.1.trans h.2.2⟩

theorem extreme_attained {i : Nat} (hi : i < 15) (low : Bool) :
    value 0 (extremeDigits hi low) = endpoint i low := by
  have H (k : Nat) :=
    abs_value_zero_sub_tailMap_prefix_le (extremeDigits hi low) (2*k)
      (endpoint_in_unit (extreme_state hi low (2*k)) (extremePair i low (2*k)).2)
  have hz : Tendsto (fun k : Nat => (1:ℝ)/4^k) atTop (𝓝 0) := by
    simpa [one_div, inv_pow] using
      tendsto_pow_atTop_nhds_zero_of_lt_one (show (0:ℝ) ≤ 1/4 by norm_num) (show (1:ℝ)/4 < 1 by norm_num)
  have h (k : Nat) : |value 0 (extremeDigits hi low) - endpoint i low| ≤ 1/4^k := by
    have hh := H k
    rw [extreme_finite hi low, show 2*k/2=k by omega] at hh
    exact hh
  have hp := ge_of_tendsto hz (Eventually.of_forall h)
  exact sub_eq_zero.mp (abs_eq_zero.mp (le_antisymm hp (abs_nonneg _)))

/-- The quadratic formulas really are the extreme values of all infinite
paths in the literal 15-state Bud chart; the finite-table shift-label
binding and recursive certificate closure are separate obligations. -/
theorem chart_extrema_actual {i : Nat} (hi : i < 15) :
    (∀ (u : Nat → PartialQuotient) (s : Nat → Nat),
      s 0 = i → (∀ k, s k < 15) →
      (∀ k, edge (s k) (u k).val = some (s (k+1))) →
      exactLo i ≤ value 0 u ∧ value 0 u ≤ exactHi i) ∧
    (∀ low, ∃ (u : Nat → PartialQuotient) (s : Nat → Nat),
      s 0 = i ∧ (∀ k, s k < 15) ∧
      (∀ k, edge (s k) (u k).val = some (s (k+1))) ∧ value 0 u = endpoint i low) := by
  constructor
  · intro u s h0 hs he
    simpa only [h0] using infinite_path_hull u s hs he
  · intro low
    exact ⟨extremeDigits hi low,fun n => (extremePair i low n).1,rfl,
      extreme_state hi low,extreme_legal hi low,extreme_attained hi low⟩

#print axioms chart_extrema_actual
#print axioms infinite_path_hull
end Berstein.AdaptiveBudPacket
