import ExactAnnulusEntry

namespace Berstein.RightAnnulus
open HallRay.ContinuedFraction Berstein.GraphCertificate Berstein.TernaryGraphLift
open Berstein.SemanticAtlas Berstein.FixedExceptionSuffix Berstein.GuardCases Berstein.GuardTree
open Berstein.CFPrefixBounds Berstein.ActualShape

theorem two_last_box (u : Word) (a b : PartialQuotient) (ha : a.val ≤ 3) (hb : b.val ≤ 3) :
    (Berstein.UnrestrictedTail.releaseBox).mem (denominatorRatio (u++[a,b])) := by
  have h := denominatorRatio_mem_Icc u
  have a1 : (1 : ℝ) ≤ a.val := by exact_mod_cast a.property
  have b1 : (1 : ℝ) ≤ b.val := by exact_mod_cast b.property
  have a3 : (a.val : ℝ) ≤ 3 := by exact_mod_cast ha
  have b3 : (b.val : ℝ) ≤ 3 := by exact_mod_cast hb
  rw [denomRatio_append]
  change (Berstein.UnrestrictedTail.releaseBox).mem
    (1 / ((b.val : ℝ)+1 / ((a.val : ℝ)+denominatorRatio u)))
  let x := (a.val : ℝ)+denominatorRatio u
  have hx : 0 < x := by dsimp [x]; linarith [h.1]
  have yl : (1/4 : ℝ) ≤ 1/x := by
    apply (le_div_iff₀ hx).2
    dsimp [x]
    linarith [h.2]
  have yh : 1/x ≤ 1 := (div_le_iff₀ hx).mpr (by dsimp [x]; linarith [h.1])
  let y := (b.val : ℝ)+1/x
  have hy : 0 < y := by dsimp [y]; linarith
  change (((1/4 : ℚ) : ℝ) ≤ 1/y ∧ 1/y ≤ ((4/5 : ℚ) : ℝ))
  push_cast
  exact ⟨(le_div_iff₀ hy).mpr (by dsimp [y]; linarith),
    (div_le_iff₀ hy).mpr (by dsimp [y]; linarith)⟩

theorem terminal_shape (pre tail : Word) (B : QBounds)
    (ter : ∀ a ∈ pre, a.val ≤ 3) (enough : 2 ≤ pre.length)
    (gate : Berstein.DirectChart.qSub (enclose tail.reverse Berstein.UnrestrictedTail.releaseBox) B = true) :
    B.mem (denominatorRatio (pre++tail)) := by
  obtain ⟨u,a,b,eq⟩ : ∃ u a b, pre = u++[a,b] := by
    induction pre using List.reverseRecOn with
    | nil => simp at enough
    | append_singleton w b ih =>
      cases w using List.reverseRecOn with
      | nil => simp at enough
      | append_singleton u a => exact ⟨u,a,b,by simp [List.append_assoc]⟩
  have ha : a.val ≤ 3 := ter a (by simp [eq])
  have hb : b.val ≤ 3 := ter b (by simp [eq])
  apply shape_step pre tail Berstein.UnrestrictedTail.releaseBox B
  · rw [eq]; exact two_last_box u a b ha hb
  · norm_num [Berstein.UnrestrictedTail.releaseBox]
  · exact gate

theorem repeatWord_snoc (p : Word) (n : Nat) : repeatWord p (n+1) = repeatWord p n++p := by
  induction n with
  | zero => simp [repeatWord]
  | succ n h =>
    change p++repeatWord p (n+1) = repeatWord p (n+1)++p
    calc
      p++repeatWord p (n+1) = p++(repeatWord p n++p) := congrArg (p++·) h
      _ = (p++repeatWord p n)++p := (List.append_assoc _ _ _).symm
      _ = _ := rfl

/-- A short geometric suffix from the last copy of a positive repeat
suffices for the ratio-of-continuants shape box at every level. -/
theorem period_terminal_shape (h p s a terminal : Word) (n : Nat) (B : QBounds)
    (endEq : p++s = a++terminal) (long : 2 ≤ h.length)
    (digits : ∀ d ∈ h++repeatWord p (n+1)++s, d.val ≤ 3)
    (gate : Berstein.DirectChart.qSub (enclose terminal.reverse Berstein.UnrestrictedTail.releaseBox) B = true) :
    B.mem (denominatorRatio (h++repeatWord p (n+1)++s)) := by
  have eq : h++repeatWord p (n+1)++s = (h++repeatWord p n++a)++terminal := by
    simp only [repeatWord_snoc,List.append_assoc,endEq]
  rw [eq]
  apply terminal_shape _ _ B _ _ gate
  · intro d hd
    exact digits d (by rw [eq]; exact List.mem_append.mpr (Or.inl hd))
  · simp only [List.length_append]
    omega

#print axioms terminal_shape
#print axioms period_terminal_shape
end Berstein.RightAnnulus
