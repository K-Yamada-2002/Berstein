import ExactTailChartSemantics

namespace Berstein.ExactTailChart
open HallRay.ContinuedFraction

def Encl (b : Box) (x : ℝ) : Prop := (b.1:ℝ) ≤ x ∧ x ≤ (b.2:ℝ)

def Quad.sameCheck (a b : Quad) : Bool :=
  decide (a.rad = b.rad ∧ a.a = b.a ∧ a.b = b.b)
theorem Quad.same_sound {a b : Quad} (h : a.sameCheck b = true) : a.val = b.val := by
  have H := of_decide_eq_true h
  simp [Quad.val,H.1,H.2.1,H.2.2]

def shapeStepCheck (c : Chart) (i d : Nat) : Bool :=
  match edge c i d with
  | none => true
  | some j => decide (j < c.size ∧
      c[j]!.shape.1 ≤ 1/((d:Rat)+c[i]!.shape.2) ∧
      1/((d:Rat)+c[i]!.shape.1) ≤ c[j]!.shape.2)

def restrictCheck (c : Chart) (i : Nat) : Bool :=
  match c[i]!.restrictTo with
  | none => true
  | some j => decide (j < c.size ∧ c[j]!.restrictTo = none ∧
      c[j]!.shape.1 ≤ c[i]!.shape.1 ∧ c[i]!.shape.2 ≤ c[j]!.shape.2) &&
      (decide (c[i]!.loBox.2 ≤ c[j]!.loBox.1) || c[i]!.lo.sameCheck c[j]!.lo) &&
      (decide (c[j]!.hiBox.2 ≤ c[i]!.hiBox.1) || c[i]!.hi.sameCheck c[j]!.hi) &&
      ([1,2,3] : List Nat).all (fun d => match edge c j d with
        | none => true
        | some k => edge c i d == some k)

def shapesCheck (c : Chart) : Bool :=
  (List.range c.size).all (fun i =>
    decide (0 ≤ c[i]!.shape.1 ∧ c[i]!.shape.1 ≤ c[i]!.shape.2 ∧ c[i]!.shape.2 ≤ 1) &&
    ([1,2,3] : List Nat).all (shapeStepCheck c i) && restrictCheck c i)

theorem shape_unit {c : Chart} (hc : shapesCheck c = true) {i : Nat} (hi : i < c.size) :
    0 ≤ c[i]!.shape.1 ∧ c[i]!.shape.1 ≤ c[i]!.shape.2 ∧ c[i]!.shape.2 ≤ 1 := by
  have H := List.all_eq_true.mp hc i (List.mem_range.mpr hi)
  exact of_decide_eq_true (Bool.and_eq_true_iff.mp (Bool.and_eq_true_iff.mp H).1).1

theorem shape_step {c : Chart} (hc : shapesCheck c = true) {i j d : Nat}
    (hi : i < c.size) (he : edge c i d = some j) {x : ℝ} (hx : Encl c[i]!.shape x) :
    Encl c[j]!.shape (1/((d:ℝ)+x)) := by
  have hd : d ∈ ([1,2,3] : List Nat) := by
    unfold edge at he
    split at he
    · rename_i h; simp; omega
    · contradiction
  have hd' : (0:ℝ) < d := by
    have : 0 < d := by simp at hd; omega
    exact_mod_cast this
  have H := List.all_eq_true.mp hc i (List.mem_range.mpr hi)
  have H' := List.all_eq_true.mp (Bool.and_eq_true_iff.mp (Bool.and_eq_true_iff.mp H).1).2 d hd
  unfold shapeStepCheck at H'
  rw [he] at H'
  have hb := of_decide_eq_true H'
  have h0 : (0:ℝ) ≤ c[i]!.shape.1 := by exact_mod_cast (shape_unit hc hi).1
  have hx0 := h0.trans hx.1
  have hl : (c[j]!.shape.1:ℝ) ≤ 1/((d:ℝ)+c[i]!.shape.2) := by exact_mod_cast hb.2.1
  have hh : (1:ℝ)/((d:ℝ)+c[i]!.shape.1) ≤ (c[j]!.shape.2:ℝ) := by exact_mod_cast hb.2.2
  exact ⟨hl.trans (one_div_le_one_div_of_le (by positivity) (by linarith [hx.2])),
    (one_div_le_one_div_of_le (by positivity) (by linarith [hx.1])).trans hh⟩

/-- A zero-digit restriction is a genuine sublanguage with nested hull and
a common shape; it cannot be iterated indefinitely without consuming a digit. -/
theorem restriction_sound {c : Chart} (hc : check c = true) (hs : shapesCheck c = true)
    {i j : Nat} (hi : i < c.size) (hij : c[i]!.restrictTo = some j) :
    j < c.size ∧ c[j]!.restrictTo = none ∧
    (∀ x, Encl c[i]!.shape x → Encl c[j]!.shape x) ∧
    c[i]!.lo.val ≤ c[j]!.lo.val ∧ c[j]!.hi.val ≤ c[i]!.hi.val ∧
    (∀ d k, edge c j d = some k → edge c i d = some k) := by
  have H := (Bool.and_eq_true_iff.mp (List.all_eq_true.mp hs i (List.mem_range.mpr hi))).2
  unfold restrictCheck at H
  rw [hij] at H
  simp only [Bool.and_eq_true, Bool.or_eq_true, decide_eq_true_eq] at H
  obtain ⟨⟨⟨⟨hj,hn,hlo,hhi⟩,hL⟩,hU⟩,hE⟩ := H
  have A := (Bool.and_eq_true_iff.mp (Bool.and_eq_true_iff.mp (local_checked hc hi).1).1).2
  have B := (Bool.and_eq_true_iff.mp (local_checked hc hi).1).2
  have C := (Bool.and_eq_true_iff.mp (Bool.and_eq_true_iff.mp (local_checked hc hj).1).1).2
  have D := (Bool.and_eq_true_iff.mp (local_checked hc hj).1).2
  refine ⟨hj,hn,?_,?_,?_,?_⟩
  · intro x hx
    exact ⟨(by exact_mod_cast hlo : (c[j]!.shape.1:ℝ) ≤ _).trans hx.1,
      hx.2.trans (by exact_mod_cast hhi)⟩
  · rcases hL with hL|hL
    · exact (Quad.encl_sound _ _ A).2.trans ((by exact_mod_cast hL : (c[i]!.loBox.2:ℝ) ≤ _).trans (Quad.encl_sound _ _ C).1)
    · exact (Quad.same_sound hL).le
  · rcases hU with hU|hU
    · exact (Quad.encl_sound _ _ D).2.trans ((by exact_mod_cast hU : (c[j]!.hiBox.2:ℝ) ≤ _).trans (Quad.encl_sound _ _ B).1)
    · exact (Quad.same_sound hU).symm.le
  · intro d k he
    have hd : d ∈ ([1,2,3] : List Nat) := by
      unfold edge at he
      split at he
      · rename_i h; simp; omega
      · contradiction
    have h := List.all_eq_true.mp hE d hd
    rw [he] at h
    simpa using h

#print axioms shape_step
#print axioms restriction_sound
end Berstein.ExactTailChart
