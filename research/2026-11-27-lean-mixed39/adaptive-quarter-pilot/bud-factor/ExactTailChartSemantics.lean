import ExactTailChart

namespace Berstein.ExactTailChart
open HallRay.ContinuedFraction Filter
open scoped Topology

def choice (c : Chart) (i : Nat) (low : Bool) : Nat :=
  if low then c[i]!.loChoice else c[i]!.hiChoice
def child (c : Chart) (i : Nat) (low : Bool) : Nat :=
  (edge c i (choice c i low)).getD 0
noncomputable def endpoint (c : Chart) (i : Nat) (low : Bool) : ℝ :=
  if low then c[i]!.lo.val else c[i]!.hi.val

theorem choices_valid {c : Chart} (hc : check c = true) {i : Nat} (hi : i < c.size) (low : Bool) :
    0 < choice c i low ∧ child c i low < c.size ∧
    edge c i (choice c i low) = some (child c i low) := by
  obtain ⟨j,k,hj,hk,hjc,hkc,hdj,hdk,hl,hu⟩ := choice_sound hc hi
  cases low
  · simpa [choice,child,hk] using And.intro hdk hkc
  · simpa [choice,child,hj] using And.intro hdj hjc

theorem step_exact {c : Chart} (hc : check c = true) {i : Nat} (hi : i < c.size) (low : Bool) :
    endpoint c i low = 1/((choice c i low:ℝ)+endpoint c (child c i low) (!low)) := by
  obtain ⟨j,k,hj,hk,hjc,hkc,hdj,hdk,hl,hu⟩ := choice_sound hc hi
  cases low
  · simpa [endpoint,choice,child,hk] using hu
  · simpa [endpoint,choice,child,hj] using hl

def extremePair (c : Chart) (i : Nat) (low : Bool) : Nat → Nat × Bool
  | 0 => (i,low)
  | n+1 => let p := extremePair c i low n; (child c p.1 p.2,!p.2)

theorem extreme_state {c : Chart} (hc : check c = true) {i : Nat} (hi : i < c.size)
    (low : Bool) (n : Nat) : (extremePair c i low n).1 < c.size := by
  induction n with
  | zero => exact hi
  | succ n ih => exact (choices_valid hc ih (extremePair c i low n).2).2.1

def extremeDigits {c : Chart} (hc : check c = true) {i : Nat} (hi : i < c.size) (low : Bool)
    (n : Nat) : PartialQuotient :=
  ⟨choice c (extremePair c i low n).1 (extremePair c i low n).2,
    (choices_valid hc (extreme_state hc hi low n) (extremePair c i low n).2).1⟩

theorem extreme_legal {c : Chart} (hc : check c = true) {i : Nat} (hi : i < c.size)
    (low : Bool) (n : Nat) :
    edge c (extremePair c i low n).1 (extremeDigits hc hi low n).val =
      some (extremePair c i low (n+1)).1 :=
  (choices_valid hc (extreme_state hc hi low n) (extremePair c i low n).2).2.2

theorem extreme_finite {c : Chart} (hc : check c = true) {i : Nat} (hi : i < c.size)
    (low : Bool) (n : Nat) :
    tailMap ((List.range n).map (extremeDigits hc hi low))
      (endpoint c (extremePair c i low n).1 (extremePair c i low n).2) = endpoint c i low := by
  induction n with
  | zero => rfl
  | succ n ih =>
    rw [List.range_succ, List.map_append, tailMap_append]
    simp only [List.map_singleton,tailMap_cons,tailMap_nil]
    have h := step_exact hc (extreme_state hc hi low n) (extremePair c i low n).2
    change tailMap _ (1/((choice c (extremePair c i low n).1 (extremePair c i low n).2 : ℝ) +
        endpoint c (child c (extremePair c i low n).1 (extremePair c i low n).2) (!(extremePair c i low n).2))) = _
    rw [← h]
    exact ih

theorem endpoint_in_unit {c : Chart} (hc : check c = true) {i : Nat} (hi : i < c.size)
    (low : Bool) : endpoint c i low ∈ Set.Icc (0:ℝ) 1 := by
  have h := endpoint_order hc hi
  cases low
  · exact ⟨h.1.trans h.2.1.le,h.2.2⟩
  · exact ⟨h.1,h.2.1.le.trans h.2.2⟩

theorem extreme_attained {c : Chart} (hc : check c = true) {i : Nat} (hi : i < c.size)
    (low : Bool) : value 0 (extremeDigits hc hi low) = endpoint c i low := by
  have H (k : Nat) :=
    abs_value_zero_sub_tailMap_prefix_le (extremeDigits hc hi low) (2*k)
      (endpoint_in_unit hc (extreme_state hc hi low (2*k)) (extremePair c i low (2*k)).2)
  have hz : Tendsto (fun k : Nat => (1:ℝ)/4^k) atTop (𝓝 0) := by
    simpa [one_div, inv_pow] using
      tendsto_pow_atTop_nhds_zero_of_lt_one (show (0:ℝ) ≤ 1/4 by norm_num) (show (1:ℝ)/4 < 1 by norm_num)
  have h (k : Nat) : |value 0 (extremeDigits hc hi low) - endpoint c i low| ≤ 1/4^k := by
    have hh := H k
    rw [extreme_finite hc hi low, show 2*k/2=k by omega] at hh
    exact hh
  have hp := ge_of_tendsto hz (Eventually.of_forall h)
  exact sub_eq_zero.mp (abs_eq_zero.mp (le_antisymm hp (abs_nonneg _)))

/-- The endpoints are attained, not merely enclosures for hypothetical
continued fractions. -/
theorem chart_extrema_actual {c : Chart} (hc : check c = true) {i : Nat} (hi : i < c.size) :
    (∀ (u : Nat → PartialQuotient) (s : Nat → Nat),
      s 0 = i → (∀ k, s k < c.size) →
      (∀ k, edge c (s k) (u k).val = some (s (k+1))) →
      c[i]!.lo.val ≤ value 0 u ∧ value 0 u ≤ c[i]!.hi.val) ∧
    (∀ low, ∃ (u : Nat → PartialQuotient) (s : Nat → Nat),
      s 0 = i ∧ (∀ k, s k < c.size) ∧
      (∀ k, edge c (s k) (u k).val = some (s (k+1))) ∧ value 0 u = endpoint c i low) := by
  constructor
  · intro u s h0 hs he
    simpa only [h0] using infinite_path_hull hc u s hs he
  · intro low
    exact ⟨extremeDigits hc hi low,fun n => (extremePair c i low n).1,rfl,
      extreme_state hc hi low,extreme_legal hc hi low,extreme_attained hc hi low⟩

def walk (c : Chart) (i : Nat) : List Nat → Option Nat
  | [] => some i
  | d::ds => (edge c i d).bind (fun j => walk c j ds)

def noBansCheck (c : Chart) (bans : List (List Nat)) : Bool :=
  (List.range c.size).all (fun i => bans.all (fun w => (walk c i w).isNone))

theorem walk_edge {c : Chart} {s : Nat → Nat} {u : Nat → PartialQuotient}
    (he : ∀ k, edge c (s k) (u k).val = some (s (k+1))) (n k : Nat) :
    walk c (s k) ((List.range n).map (fun j => (u (k+j)).val)) = some (s (k+n)) := by
  induction n generalizing k with
  | zero => simp [walk]
  | succ n ih =>
    simp only [List.range_succ_eq_map,List.map_cons,List.map_map,Function.comp_def,Nat.add_zero,walk]
    rw [he k]
    simpa [Nat.add_assoc,Nat.add_comm,Nat.add_left_comm,Nat.succ_eq_add_one] using ih (k+1)

theorem paths_avoid_bans {c : Chart} {bans : List (List Nat)}
    (hc : noBansCheck c bans = true) (u : Nat → PartialQuotient) (s : Nat → Nat)
    (hs : ∀ k, s k < c.size) (he : ∀ k, edge c (s k) (u k).val = some (s (k+1))) :
    ∀ k w, w ∈ bans → ((List.range w.length).map (fun j => (u (k+j)).val)) ≠ w := by
  intro k w hw h
  have hno := List.all_eq_true.mp (List.all_eq_true.mp hc (s k)
    (List.mem_range.mpr (hs k))) w hw
  have hsome := walk_edge he w.length k
  rw [h] at hsome
  rw [hsome] at hno
  contradiction

#print axioms chart_extrema_actual
#print axioms paths_avoid_bans
end Berstein.ExactTailChart
