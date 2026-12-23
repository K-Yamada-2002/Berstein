import AdaptiveLanguageBinding

namespace Berstein.AdaptiveQuarter
open List HallRay.ContinuedFraction
set_option maxRecDepth 50000
set_option maxHeartbeats 14000000

/-- When the parent anchor is the image of the child anchor, the derivative
quotient drops all dependence on the incoming continuant shape. -/
theorem derivative_at_fixed_anchor {m : DerivMove} {r y : ℝ}
    (hr : 0 ≤ r) (hy : 0 ≤ y) (hd : 0 < m.d) :
    normalizedDerivative m r ((m.a*y+m.b)/(m.c*y+m.d)) y =
      (1/(m.c*y+m.d))^2 := by
  have dpos : (0 : ℝ) < m.d := by exact_mod_cast hd
  have hden : 0 < (m.c : ℝ)*y+m.d := by positivity
  have hsum : 0 < (m.c : ℝ)*y+m.d+(m.a*y+m.b)*r := by positivity
  unfold normalizedDerivative
  congr 1
  field_simp [hden.ne',hsum.ne']

/-- In particular equal continuant denominators suffice; no generator tag
is a hypothesis of this ratio rule. -/
theorem equal_fixed_denominators {l m : DerivMove} {r s y z t : ℝ}
    (hr : 0 ≤ r) (hs : 0 ≤ s) (hy : 0 ≤ y) (hz : 0 ≤ z)
    (hl : 0 < l.d) (hm : 0 < m.d)
    (he : (l.c : ℝ)*y+l.d = m.c*z+m.d) :
    t * (normalizedDerivative m s ((m.a*z+m.b)/(m.c*z+m.d)) z /
         normalizedDerivative l r ((l.a*y+l.b)/(l.c*y+l.d)) y) = t := by
  rw [derivative_at_fixed_anchor hs hz hm,derivative_at_fixed_anchor hr hy hl, ← he]
  have hd : (0 : ℝ) < l.d := by exact_mod_cast hl
  have h : (0 : ℝ) < (l.c : ℝ)*y+l.d := by positivity
  have nz : (1/((l.c : ℝ)*y+l.d))^2 ≠ 0 := by positivity
  rw [div_self nz,mul_one]

def eParentLo : PeriodDigits := ⟨[1,3,1,2,1,3,1,1,1,1],[1,3,1,2,1,3,1,1,1,1]⟩
def eParentLHi : PeriodDigits := ⟨[1,1,1,1,3,1,2,1,3,1],[1,1,1,1,3,1,2,1,3,1]⟩
def eParentRHi : PeriodDigits := ⟨[1,1,3,1,2,1,3,1,1,1],[1,1,3,1,2,1,3,1,1,1]⟩
def eChildLo : PeriodDigits := ⟨[3,1,2,1,3,1,1,1,1,1],[3,1,2,1,3,1,1,1,1,1]⟩
def eChildLHi : PeriodDigits := ⟨[1,1,1,3,1,2,1,3,1,1],[1,1,1,3,1,2,1,3,1,1]⟩
def eChildRHi : PeriodDigits := ⟨[1,3,1,2,1,3,1,1,1,1],[1,3,1,2,1,3,1,1,1,1]⟩

theorem prepend_one_anchor {child parent : PeriodDigits}
    (ck : sameStreamCheck (child.prepend [1]) parent = true) :
    periodValue parent = prefixValue [1] (periodValue child) := by
  have h := sameStreamCheck_sound ck
  rw [← periodValue_prepend (by simp)]
  exact congrArg (value 0) h.symm

theorem equal_anchor_min :
    periodValue eParentLo = prefixValue [1] (periodValue eChildLo) := prepend_one_anchor (by decide +kernel)
theorem equal_anchor_max_left :
    periodValue eParentLHi = prefixValue [1] (periodValue eChildLHi) := prepend_one_anchor (by decide +kernel)
theorem equal_anchor_max_right :
    periodValue eParentRHi = prefixValue [1] (periodValue eChildRHi) := prepend_one_anchor (by decide +kernel)

theorem prefixValue_append (u v : List Nat) (x : ℝ) :
    prefixValue (u++v) x = prefixValue u (prefixValue v x) := by
  induction u with
  | nil => rfl
  | cons d w ih => simp only [List.cons_append,prefixValue,ih]

noncomputable def bandHeight (l r : List Nat) (a b c d : ℝ) (j : Nat) : ℝ :=
  3 + prefixValue l a + prefixValue r c +
  (j : ℝ)/64 * (prefixValue l b - prefixValue l a + (prefixValue r d - prefixValue r c))

noncomputable def equalParent (l r : List Nat) (j : Nat) :=
  bandHeight l r (periodValue eParentLo) (periodValue eParentLHi)
    (periodValue eParentLo) (periodValue eParentRHi) j

noncomputable def equalChild (l r : List Nat) (j : Nat) :=
  bandHeight (l++[1]) (r++[1]) (periodValue eChildLo) (periodValue eChildLHi)
    (periodValue eChildLo) (periodValue eChildRHi) j

theorem equal_band_identity (l r : List Nat) (j : Nat) :
    equalParent l r j = equalChild l r j := by
  simp only [equalParent,equalChild,bandHeight,prefixValue_append,
    equal_anchor_min,equal_anchor_max_left,equal_anchor_max_right]

theorem equal_row_extrema :
    loopCheck eParentLo 9 false = true ∧ loopCheck eParentLo 13 false = true ∧
    loopCheck eParentLHi 9 true = true ∧ loopCheck eParentRHi 13 true = true ∧
    loopCheck eChildLo 10 true = true ∧ loopCheck eChildLo 0 true = true ∧
    loopCheck eChildLHi 10 false = true ∧ loopCheck eChildRHi 0 false = true := by
  decide +kernel

def equalMove : DerivMove := ⟨0,1,1,1,eChildLo⟩

theorem actual_equal_ratio (r s t : ℝ) (hr : 0 ≤ r) (hs : 0 ≤ s) :
    t * (normalizedDerivative equalMove s (periodValue eParentLo) (periodValue eChildLo) /
         normalizedDerivative equalMove r (periodValue eParentLo) (periodValue eChildLo)) = t := by
  have hy := (HallRay.ContinuedFraction.value_zero_mem_Icc (periodStream eChildLo)).1
  rw [equal_anchor_min]
  simpa [equalMove,prefixValue,periodValue,add_comm] using
    equal_fixed_denominators (l := equalMove) (m := equalMove) hr hs hy hy
      (by decide) (by decide) (t := t) rfl

def equalByteSource (o : Nat) : Option (List Nat) :=
  if o = 641360 ∨ o = 694680 then some [252,127,255,255,15,160,255,127] else none

theorem equal_mask_bytes :
    readMask equalByteSource 9 13 (-120) = some 9223266552457953276 ∧
    readMask equalByteSource 10 0 (-120) = some 9223266552457953276 ∧
    (9223266552457953276 : Nat).testBit 45 = true := by
  decide +kernel

theorem equal_unary_transitions :
    digitEdge 9 1 = some 10 ∧ digitEdge 13 1 = some 0 ∧
    digitEdge 9 2 = none ∧ digitEdge 9 3 = none ∧
    digitEdge 13 2 = none ∧ digitEdge 13 3 = none := by
  decide +kernel

/-- The whole physical atom for g517/−120/45 lies in its actual adopted
child atom. No real-valued ratio/coverage inequalities are input. This
is a single step, not the closure of the new child table. -/
theorem actual_equal_row (l r : List Nat) {x y t z : ℝ} (hx : 0 ≤ x) (hy : 0 ≤ y)
    (ht : t ∈ Set.Icc (rho ^ (-480 : ℤ)) (rho ^ (-476 : ℤ)))
    (hz : z ∈ Set.Icc (equalParent l r 45) (equalParent l r 46)) :
    z ∈ Set.Icc (equalChild l r 45) (equalChild l r 46) ∧
    t * (normalizedDerivative equalMove y (periodValue eParentLo) (periodValue eChildLo) /
         normalizedDerivative equalMove x (periodValue eParentLo) (periodValue eChildLo))
      ∈ Set.Icc (rho ^ (-480 : ℤ)) (rho ^ (-476 : ℤ)) ∧
    readMask equalByteSource 10 0 (-120) = some 9223266552457953276 ∧
    (9223266552457953276 : Nat).testBit 45 = true := by
  exact ⟨by simpa only [← equal_band_identity] using hz,
    by simpa only [actual_equal_ratio x y t hx hy] using ht,equal_mask_bytes.2⟩

theorem corrupted_equal_anchor_reject :
    sameStreamCheck (eChildLo.prepend [2]) eParentLo = false := by decide +kernel

def spineAdmits (s t : Nat) (low : Bool) (anchor : PeriodDigits) (w : List Nat) : Bool :=
  decide (0 < w.length ∧ w.length ≤ 10) &&
  decide ((chartLabels[s]?).map (fun t => !t.odd) = some low) &&
  loopCheck anchor s low &&
  decide (w.take (w.length-1) =
    (List.range (w.length-1)).map (fun n => (periodStream anchor n).val)) &&
  decide (chartFollow s w = some t)

theorem spine_checked {s t : Nat} {low : Bool} {a : PeriodDigits} {w : List Nat}
    (ck : spineAdmits s t low a w = true) :
    0 < w.length ∧ w.length ≤ 10 ∧
    Nonempty (GreedyPath digitEdge s low (periodStream a)) ∧
    w.take (w.length-1) = (List.range (w.length-1)).map (fun n => (periodStream a n).val) ∧
    chartFollow s w = some t := by
  simp only [spineAdmits,Bool.and_eq_true,decide_eq_true_eq] at ck
  exact ⟨ck.1.1.1.1.1,ck.1.1.1.1.2,⟨loopCheck_sound ck.1.1.2⟩,ck.1.2,ck.2⟩

def spineL : PeriodDigits := ⟨[1,3,1,1,1,1,1,3,1,2],[1,3,1,1,1,1,1,3,1,2]⟩
def spineR : PeriodDigits := ⟨[1,1,1,1,1,3,1,2,1,3],[1,1,1,1,1,3,1,2,1,3]⟩

theorem spine_175_checked :
    spineAdmits 3 19 false spineL [1,3,2] = true ∧
    spineAdmits 7 2 false spineR [1,1,2] = true := by decide +kernel

theorem spine_175_illegal_prefix_reject :
    spineAdmits 3 19 false spineL [1,1,2] = false := by decide +kernel

#print axioms equal_fixed_denominators
#print axioms actual_equal_row
#print axioms equal_row_extrema
#print axioms spine_checked
#print axioms spine_175_checked
def equalLeftExt : List Nat := [1,1,2,1,1,1,2,1,3,1]
def equalRightExt : List Nat := [3,2,2,1,2,1,3,1,1,1]
def equalLeftWord := literalState0Seed ++ equalLeftExt
def equalRightWord := literalState0Seed ++ equalRightExt

theorem literal_equal_states :
    chartFollow 1 equalLeftExt = some 9 ∧ chartFollow 1 equalRightExt = some 13 := by
  decide +kernel

theorem literal_equal_avoids : Avoids equalLeftWord ∧ Avoids equalRightWord :=
  ⟨avoidsCheck_sound (by decide +kernel),avoidsCheck_sound (by decide +kernel)⟩

def periodBracket (p : PeriodDigits) (l h : ℚ) : Bool :=
  decide p.prefixMatches &&
  match prefixBounds (tailWord p) suffixBounds with
  | none => false
  | some b => decide (subBox b ⟨l,h⟩)

theorem periodBracket_sound {p : PeriodDigits} {l h : ℚ}
    (ck : periodBracket p l h = true) :
    (⟨l,h⟩ : QBounds).mem (periodValue p) := by
  obtain ⟨hm,hr⟩ := Bool.and_eq_true_iff.mp ck
  obtain ⟨r,hr',hp⟩ := periodValue_decompose (of_decide_eq_true hm)
  cases hq : prefixBounds (tailWord p) suffixBounds with
  | none => simp [periodBracket,hq] at ck
  | some b =>
    have he : subBox b ⟨l,h⟩ := by simpa [periodBracket,hq,hm] using ck
    rw [hp]
    exact subBox_sound he (prefixBounds_sound hr' hq)

noncomputable def literalEqualRatio := pairRatio equalLeftWord equalRightWord (periodValue eParentLo)

theorem literal_equal_ratio_bin :
    literalEqualRatio ∈ Set.Icc (rho ^ (-480 : ℤ)) (rho ^ (-476 : ℤ)) := by
  have hx := periodBracket_sound (p := eParentLo) (l := 7888/10000) (h := 7889/10000)
    (by decide +kernel)
  let x := periodValue eParentLo
  change (↑(7888/10000 : ℚ) : ℝ) ≤ x ∧ x ≤ (↑(7889/10000 : ℚ) : ℝ) at hx
  norm_num only [Rat.cast_div,Rat.cast_ofNat] at hx
  change (rho ^ (-480 : ℤ) ≤ ((2801*x+3553)/(7124*x+11107))^2 ∧
      ((2801*x+3553)/(7124*x+11107))^2 ≤ rho ^ (-476 : ℤ))
  have hd : 0 < 7124*x+11107 := by linarith [hx.1]
  have hl : (3444/10000 : ℝ) ≤ (2801*x+3553)/(7124*x+11107) :=
    (le_div_iff₀ hd).2 (by linarith [hx.2])
  have hh : (2801*x+3553)/(7124*x+11107) ≤ (3447/10000 : ℝ) :=
    (div_le_iff₀ hd).2 (by linarith [hx.1])
  have a := cut_upper (-480) ((3444/10000 : ℚ)^2) (by decide +kernel) (by decide +kernel)
  have b := cut_lower (-476) ((3447/10000 : ℚ)^2) (by decide +kernel)
  push_cast at a b
  exact ⟨a.trans (pow_le_pow_left₀ (by norm_num) hl 2),
    (pow_le_pow_left₀ ((by norm_num : (0:ℝ) ≤ 3444/10000).trans hl) hh 2).trans b⟩

theorem literal_equal_nonempty :
    equalParent equalLeftWord equalRightWord 45 < equalParent equalLeftWord equalRightWord 46 := by
  have llo := periodBracket_sound (p := eParentLo.prepend equalLeftWord)
    (l := 61835065102/10^11) (h := 61835065104/10^11) (by decide +kernel)
  have lhi := periodBracket_sound (p := eParentLHi.prepend equalLeftWord)
    (l := 61835065695/10^11) (h := 61835065697/10^11) (by decide +kernel)
  have rlo := periodBracket_sound (p := eParentLo.prepend equalRightWord)
    (l := 62113981748/10^11) (h := 62113981750/10^11) (by decide +kernel)
  have rhi := periodBracket_sound (p := eParentRHi.prepend equalRightWord)
    (l := 62113981839/10^11) (h := 62113981841/10^11) (by decide +kernel)
  have wl : ∀ j ∈ equalLeftWord, 1 ≤ j ∧ j ≤ 3 := by simp [equalLeftWord,literalState0Seed,equalLeftExt]
  have wr : ∀ j ∈ equalRightWord, 1 ≤ j ∧ j ≤ 3 := by simp [equalRightWord,literalState0Seed,equalRightExt]
  rw [periodValue_prepend wl] at llo lhi
  rw [periodValue_prepend wr] at rlo rhi
  unfold equalParent bandHeight
  norm_num [QBounds.mem] at llo lhi rlo rhi ⊢
  linarith [llo.2,lhi.1,rlo.2,rhi.1]

#print axioms literal_equal_ratio_bin
#print axioms literal_equal_nonempty
theorem literal_child_ratio :
    pairRatio (equalLeftWord++[1]) (equalRightWord++[1]) (periodValue eChildLo) =
      literalEqualRatio := by
  unfold literalEqualRatio
  rw [equal_anchor_min]
  let y := periodValue eChildLo
  have h : 0 ≤ y := (value_zero_mem_Icc (periodStream eChildLo)).1
  simp only [prefixValue,Nat.cast_one]
  change ((3553*y+6354)/(11107*y+18231))^2 =
    ((2801*(1/(y+1))+3553)/(7124*(1/(y+1))+11107))^2
  have a : 0 < y+1 := by positivity
  have b : 0 < 11107*y+18231 := by positivity
  have c : 0 < 7124*(1/(y+1))+11107 := by positivity
  congr 1
  field_simp [a.ne',b.ne',c.ne']
  ring

theorem literal_equal_child_avoids :
    Avoids (equalLeftWord++[1]) ∧ Avoids (equalRightWord++[1]) :=
  ⟨avoidsCheck_sound (by decide +kernel),avoidsCheck_sound (by decide +kernel)⟩

theorem literal_equal_row {z : ℝ}
    (hz : z ∈ Set.Icc (equalParent equalLeftWord equalRightWord 45)
      (equalParent equalLeftWord equalRightWord 46)) :
    z ∈ Set.Icc (equalChild equalLeftWord equalRightWord 45)
      (equalChild equalLeftWord equalRightWord 46) ∧
    pairRatio (equalLeftWord++[1]) (equalRightWord++[1]) (periodValue eChildLo)
      ∈ Set.Icc (rho ^ (-480 : ℤ)) (rho ^ (-476 : ℤ)) ∧
    readMask equalByteSource 10 0 (-120) = some 9223266552457953276 ∧
    (9223266552457953276 : Nat).testBit 45 = true := by
  exact ⟨by simpa only [← equal_band_identity] using hz,
    literal_child_ratio.symm ▸ literal_equal_ratio_bin,equal_mask_bytes.2⟩

#print axioms literal_equal_row
/-- Clear only the accepted child bit, leaving the original word intact. -/
def equalDamagedSource (o : Nat) : Option (List Nat) :=
  if o = 694680 then some [252,127,255,255,15,128,255,127] else equalByteSource o

theorem corrupted_equal_child_reject :
    (readMask equalDamagedSource 10 0 (-120)).any (fun m => m.testBit 45) = false := by
  decide +kernel

#print axioms corrupted_equal_child_reject
end Berstein.AdaptiveQuarter
