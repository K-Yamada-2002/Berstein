import AdaptiveLiteralRows
import AdaptiveProgress

namespace Berstein.AdaptiveQuarter
open HallRay.ContinuedFraction
set_option maxRecDepth 50000
set_option maxHeartbeats 16000000

/-- Translate one selected successor into an actual next state for a
    height. Store the bound for each overlapping ratio bin, not merely
    the mask bits from a hard-coded nominal ratio. -/
structure LiteralSuccessor (b c : LiteralBox) (left right : List Nat)
    (low high : Int) (a d : Nat) (z : ℝ) : Prop where
  legality : exactStepCheck b c left right = true
  literal : literalBindingCheck c = true
  extrema : literalExtremaCheck c = true
  height : z ∈ Set.Icc (literalHeight c a) (literalHeight c d)
  ratio : literalRatio c ∈ Set.Icc (rho ^ (4*low)) (rho ^ (4*(high+1)))
  bits : ∀ k : Int, low ≤ k → k ≤ high → bytesAdmit literalBytes c k a d = true

theorem literalStep_sound {b c : LiteralBox} {l r : List Nat}
    (h : exactStepCheck b c l r = true) :
    b.l ++ l = c.l ∧ b.r ++ r = c.r ∧
    0 < l.length + r.length ∧
    chartFollow b.sl l = some c.sl ∧ chartFollow b.sr r = some c.sr := by
  simp only [exactStepCheck,Bool.and_eq_true,decide_eq_true_eq] at h
  exact ⟨h.1.1.1,h.1.1.2.1,h.1.1.2.2,h.1.2,h.2⟩

/-- A checked label refers to the actual forbidden-word history and
    correct parity, not only to a table address. -/
theorem wordLabel_sound {w : List Nat} {s : Nat} (ck : wordLabelCheck w s = true) :
    ∃ lab, chartLabels[s]? = some lab ∧ hasContext w lab.context ∧
      (w.length % 2 == 1) = lab.odd ∧ w.drop (w.length-2) = lab.recent := by
  cases h : chartLabels[s]? with
  | none => simp [wordLabelCheck,h] at ck
  | some lab =>
    have h' : nextContext w = lab.context ∧ (w.length % 2 == 1) = lab.odd ∧
        w.drop (w.length-2) = lab.recent := by simpa [wordLabelCheck,h] using ck
    exact ⟨lab,rfl,context_checked h'.1,h'.2⟩

/-- The orientation-tagged anchors are the actual extrema of the
    corresponding legal tails. For an odd prefix the fractional-tail
    order is the reverse of the physical order. -/
theorem literal_tail_extrema {w : List Nat} {s : Nat} {lab : ShapeLabel}
    {a b : PeriodDigits} (hh : chartLabels[s]? = some lab)
    (hc : hasContext w lab.context) (hw : Avoids w)
    (ha : loopCheck a s (!lab.odd) = true) (hb : loopCheck b s lab.odd = true)
    (u : Nat → PartialQuotient) (hu : ∀ i, (u i).val ≤ 3)
    (hv : ∀ n, Avoids (w ++ wordAt u n)) :
    if lab.odd then periodValue b ≤ value 0 u ∧ value 0 u ≤ periodValue a
    else periodValue a ≤ value 0 u ∧ value 0 u ≤ periodValue b := by
  obtain ⟨st,h0,hs⟩ := (infinite_language hh hc hw u hu).mpr hv
  have h1 := greedy_is_extreme (loopCheck_sound ha) u st h0 hs hu
  have h2 := greedy_is_extreme (loopCheck_sound hb) u st h0 hs hu
  cases t : lab.odd
  · exact ⟨by simpa [t,periodValue] using h1,by simpa [t,periodValue] using h2⟩
  · exact ⟨by simpa [t,periodValue] using h2,by simpa [t,periodValue] using h1⟩

theorem bytesAdmit_sound {input : Nat → Option (List Nat)} {b : LiteralBox}
    {k : Int} {a z : Nat} (h : bytesAdmit input b k a z = true) :
    ∃ m, readMask input b.sl b.sr k = some m ∧
      ∀ j, a ≤ j → j < z → m.testBit j = true := by
  cases hM : readMask input b.sl b.sr k with
  | none => simp [bytesAdmit,hM] at h
  | some m =>
    refine ⟨m,rfl,?_⟩
    intro j h1 h2
    have H : (List.range (z-a)).all (fun i => m.testBit (a+i)) = true := by
      simpa [bytesAdmit,hM] using h
    have H' := List.all_eq_true.mp H (j-a) (List.mem_range.mpr (by omega))
    simpa only [Nat.add_sub_of_le h1] using H'

theorem literal9_step {z : ℝ}
    (hz : z ∈ Set.Icc (literalHeight box9_0 21) (literalHeight box9_0 22)) :
    LiteralSuccessor box9_0 box9_1 [2] [] (-35) (-34) 37 47 z := by
  rcases literal9_data with ⟨_,_,_,he,hb,ha,hc,hs⟩
  obtain ⟨_,hl,hr⟩ := literal9_knots
  refine ⟨hs,hb,he,⟨hl.trans hz.1,hz.2.trans hr⟩,ratiobox9_1,?_⟩
  intro k u v
  have hk : k = -35 ∨ k = -34 := by omega
  rcases hk with h | h <;> subst k <;> assumption

theorem literal175_step {z : ℝ}
    (hz : z ∈ Set.Icc (literalHeight box175_0 2) (literalHeight box175_0 3)) :
    LiteralSuccessor box175_0 box175_1 [1,3,2] [1,1,2] 24 25 6 61 z ∨
    LiteralSuccessor box175_0 box175_2 [1,3] [1] 75 76 33 63 z := by
  rcases literal175_data with ⟨_,_,_,he1,hb1,mb24,mb25,hs1,he2,hb2,mb75,mb76,hs2⟩
  obtain ⟨_,hl,hm,hr,_,_⟩ := literal175_knots
  by_cases h : z ≤ literalHeight box175_1 61
  · left
    refine ⟨hs1,hb1,he1,⟨hl.trans hz.1,h⟩,ratiobox175_1,?_⟩
    intro k u v
    have hk : k = 24 ∨ k = 25 := by omega
    rcases hk with h | h <;> subst k <;> assumption
  · right
    refine ⟨hs2,hb2,he2,⟨hm.trans (le_of_not_ge h),hz.2.trans hr⟩,ratiobox175_2,?_⟩
    intro k u v
    have hk : k = 75 ∨ k = 76 := by omega
    rcases hk with h | h <;> subst k <;> assumption

/-- Both donors are necessary for this concrete parent: removing the
    spine loses the left endpoint, removing the ordinary donor loses the
    right endpoint. This is not a redundant two-hop demonstration. -/
theorem literal175_nonredundant :
    literalHeight box175_0 2 ∈ Set.Icc (literalHeight box175_0 2) (literalHeight box175_0 3) ∧
    literalHeight box175_0 3 ∈ Set.Icc (literalHeight box175_0 2) (literalHeight box175_0 3) ∧
    literalHeight box175_0 2 ∉ Set.Icc (literalHeight box175_2 33) (literalHeight box175_2 63) ∧
    literalHeight box175_0 3 ∉ Set.Icc (literalHeight box175_1 6) (literalHeight box175_1 61) := by
  obtain ⟨h,_,_,_,hR,hL⟩ := literal175_knots
  exact ⟨⟨le_rfl,h.le⟩,⟨h.le,le_rfl⟩,fun hm => (not_le_of_gt hL) hm.1,
    fun hm => (not_le_of_gt hR) hm.2⟩

theorem literal175_spine :
    spineAdmits 3 19 false spineL [1,3,2] = true ∧
    spineAdmits 7 2 false spineR [1,1,2] = true ∧
    exactStepCheck box175_0 box175_1 [1,3,2] [1,1,2] = true := by
  decide +kernel

def damagedLiteralBytes (o : Nat) : Option (List Nat) :=
  if o = 220440 then
    (literalBytes o).map (fun bs => bs.set 4 192)
  else literalBytes o

/-- On a little-endian word bit 37 is bit 5 of byte 4. It is required
    even though admission of the parent and the other child bin is unchanged. -/
theorem damaged_literal9_reject :
    bytesAdmit damagedLiteralBytes box9_0 (-155) 21 22 = true ∧
    bytesAdmit damagedLiteralBytes box9_1 (-35) 37 47 = false ∧
    bytesAdmit damagedLiteralBytes box9_1 (-34) 37 47 = true := by
  decide +kernel

theorem wrong_literal_spine_reject :
    exactStepCheck box175_0 box175_1 [1,1,2] [1,1,2] = false := by decide +kernel

#print axioms literalStep_sound
#print axioms wordLabel_sound
#print axioms literal_tail_extrema
#print axioms bytesAdmit_sound
#print axioms literal9_step
#print axioms literal175_step
#print axioms literal175_nonredundant
#print axioms literal175_spine
#print axioms damaged_literal9_reject
#print axioms wrong_literal_spine_reject
end Berstein.AdaptiveQuarter
