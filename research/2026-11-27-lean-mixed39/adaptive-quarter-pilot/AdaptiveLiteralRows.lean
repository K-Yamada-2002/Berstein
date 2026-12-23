import AdaptiveMoreRows

namespace Berstein.AdaptiveQuarter
open HallRay.ContinuedFraction
set_option maxRecDepth 50000
set_option maxHeartbeats 16000000

structure LiteralBox where
  l : List Nat
  r : List Nat
  sl : Nat
  sr : Nat
  lmin : PeriodDigits
  lmax : PeriodDigits
  rmin : PeriodDigits
  rmax : PeriodDigits

noncomputable def literalHeight (b : LiteralBox) (j : Nat) : ℝ :=
  bandHeight b.l b.r (periodValue b.lmin) (periodValue b.lmax)
    (periodValue b.rmin) (periodValue b.rmax) j

noncomputable def literalRatio (b : LiteralBox) : ℝ :=
  (anchorDen b.l (periodValue b.lmin) / anchorDen b.r (periodValue b.rmin))^2

def literalExtremaCheck (b : LiteralBox) : Bool :=
  match chartLabels[b.sl]?, chartLabels[b.sr]? with
  | some a, some c =>
      loopCheck b.lmin b.sl (!a.odd) && loopCheck b.lmax b.sl a.odd &&
      loopCheck b.rmin b.sr (!c.odd) && loopCheck b.rmax b.sr c.odd
  | _,_ => false

def wordLabelCheck (w : List Nat) (s : Nat) : Bool :=
  match chartLabels[s]? with
  | some lab => decide (nextContext w = lab.context ∧ ((w.length % 2 == 1) = lab.odd) ∧
      w.drop (w.length-2) = lab.recent)
  | none => false

def literalBindingCheck (b : LiteralBox) : Bool :=
  wordLabelCheck b.l b.sl && wordLabelCheck b.r b.sr &&
  avoidsCheck b.l && avoidsCheck b.r &&
  decide (chartFollow 1 (b.l.drop 5) = some b.sl) &&
  decide (chartFollow 1 (b.r.drop 5) = some b.sr) &&
  decide (b.l.take 5 = literalState0Seed) && decide (b.r.take 5 = literalState0Seed)

def exactStepCheck (b c : LiteralBox) (l r : List Nat) : Bool :=
  decide (b.l ++ l = c.l ∧ b.r ++ r = c.r ∧ 0 < l.length + r.length) &&
  decide (chartFollow b.sl l = some c.sl) && decide (chartFollow b.sr r = some c.sr)

def bytesAdmit (input : Nat → Option (List Nat)) (b : LiteralBox) (k : Int) (a z : Nat) : Bool :=
  (readMask input b.sl b.sr k).any fun m =>
    (List.range (z-a)).all fun i => m.testBit (a+i)

def lrWord0 : List Nat := [1,1,1,1,1,1,1,1,1,1,1,1]
def lrWord1 : List Nat := [1,1,1,1,1,3,1,2,1,3,1]
def lrWord2 : List Nat := [1,1,1,1,1,1,1,1,1,1,1,1,2]
def lrWord3 : List Nat := [1,1,1,1,1,2,2,3,3,1,2]
def lrWord4 : List Nat := [1,1,1,1,1,3,1,1,2,1,2,1,3]
def lrWord5 : List Nat := [1,1,1,1,1,2,2,3,3,1,2,1,3,2]
def lrWord6 : List Nat := [1,1,1,1,1,3,1,1,2,1,2,1,3,1,1,2]
def lrWord7 : List Nat := [1,1,1,1,1,2,2,3,3,1,2,1,3]
def lrWord8 : List Nat := [1,1,1,1,1,3,1,1,2,1,2,1,3,1]
def lrTail0 : PeriodDigits := ⟨[],[3,1,2,1,3,1,1,1,1,1]⟩
def lrTail1 : PeriodDigits := ⟨[],[1,3,1,2,1,3,1,1,1,1]⟩
def lrTail2 : PeriodDigits := ⟨[1,3],[1,2,1,3,1,1,1,1,1,3]⟩
def lrTail3 : PeriodDigits := ⟨[],[1,1,1,1,3,1,2,1,3,1]⟩
def lrTail4 : PeriodDigits := ⟨[],[1,3,1,1,1,1,1,3,1,2]⟩
def lrTail5 : PeriodDigits := ⟨[3],[1,3,2,3]⟩
def lrTail6 : PeriodDigits := ⟨[],[1,1,1,1,1,3,1,2,1,3]⟩
def lrTail7 : PeriodDigits := ⟨[3,1],[3,2,3,1]⟩
def lrTail8 : PeriodDigits := ⟨[],[3,1,3,2]⟩
def lrTail9 : PeriodDigits := ⟨[1,3,1,1,1,3,1,2,2,3],[1,3,2,3]⟩
def box9_0 : LiteralBox := ⟨lrWord0,lrWord1,0,9,lrTail0,lrTail1,lrTail2,lrTail3⟩
def box9_1 : LiteralBox := ⟨lrWord2,lrWord1,3,9,lrTail4,lrTail5,lrTail2,lrTail3⟩
def box175_0 : LiteralBox := ⟨lrWord3,lrWord4,3,7,lrTail4,lrTail5,lrTail6,lrTail7⟩
def box175_1 : LiteralBox := ⟨lrWord5,lrWord6,19,2,lrTail8,lrTail9,lrTail5,lrTail4⟩
def box175_2 : LiteralBox := ⟨lrWord7,lrWord8,7,8,lrTail6,lrTail7,lrTail3,lrTail2⟩
def literalBytes (o : Nat) : Option (List Nat) :=
  match o with
  | 11160 => some [62,192,163,1,128,227,192,97]
  | 220440 => some [250,255,255,57,224,127,255,127]
  | 220448 => some [250,255,255,59,224,127,255,127]
  | 217896 => some [228,249,255,255,255,255,255,127]
  | 163480 => some [222,255,255,255,255,255,255,31]
  | 163472 => some [222,255,255,255,255,255,255,31]
  | 564832 => some [252,243,255,255,254,255,255,127]
  | 564824 => some [252,243,255,255,254,255,255,127]
  | _ => none
theorem ratiobox9_0 : literalRatio box9_0 ∈ Set.Icc (rho ^ (-620 : ℤ)) (rho ^ (-616 : ℤ)) := by
  have ha := periodBracket_sound (p := lrTail0) (l := (2676872635425/10000000000000)) (h := (2676872635426/10000000000000)) (by decide +kernel)
  have hb := periodBracket_sound (p := lrTail2) (l := (7888380902443/10000000000000)) (h := (7888380902444/10000000000000)) (by decide +kernel)
  let x := periodValue lrTail0
  let y := periodValue lrTail2
  change (⟨(2676872635425/10000000000000),(2676872635426/10000000000000)⟩ : QBounds).mem x at ha
  change (⟨(7888380902443/10000000000000),(7888380902444/10000000000000)⟩ : QBounds).mem y at hb
  norm_num [QBounds.mem] at ha hb
  change (rho ^ (-620 : ℤ) ≤ ((144*x+233)/(523*y+663))^2 ∧
    ((144*x+233)/(523*y+663))^2 ≤ rho ^ (-616 : ℤ))
  have hd : 0 < (523*y+663) := by linarith [hb.1]

  have hl : (2524697645112/10000000000000) ≤ (144*x+233)/(523*y+663) := (le_div_iff₀ hd).2 (by linarith [ha.1,hb.2])
  have hh : (144*x+233)/(523*y+663) ≤ (2524697645115/10000000000000) := (div_le_iff₀ hd).2 (by linarith [ha.2,hb.1])
  have lo := cut_upper (-620) ((2524697645112/10000000000000)^2) (by decide +kernel) (by decide +kernel)
  have hi := cut_lower (-616) ((2524697645115/10000000000000)^2) (by decide +kernel)
  push_cast at lo hi
  exact ⟨lo.trans (pow_le_pow_left₀ (by norm_num) hl 2),
    (pow_le_pow_left₀ ((by norm_num : (0:ℝ) ≤ (2524697645112/10000000000000)).trans hl) hh 2).trans hi⟩

theorem ratiobox9_1 : literalRatio box9_1 ∈ Set.Icc (rho ^ (-140 : ℤ)) (rho ^ (-132 : ℤ)) := by
  have ha := periodBracket_sound (p := lrTail4) (l := (7836161441598/10000000000000)) (h := (7836161441599/10000000000000)) (by decide +kernel)
  have hb := periodBracket_sound (p := lrTail2) (l := (7888380902443/10000000000000)) (h := (7888380902444/10000000000000)) (by decide +kernel)
  let x := periodValue lrTail4
  let y := periodValue lrTail2
  change (⟨(7836161441598/10000000000000),(7836161441599/10000000000000)⟩ : QBounds).mem x at ha
  change (⟨(7888380902443/10000000000000),(7888380902444/10000000000000)⟩ : QBounds).mem y at hb
  norm_num [QBounds.mem] at ha hb
  change (rho ^ (-140 : ℤ) ≤ ((233*x+610)/(523*y+663))^2 ∧
    ((233*x+610)/(523*y+663))^2 ≤ rho ^ (-132 : ℤ))
  have hd : 0 < (523*y+663) := by linarith [hb.1]

  have hl : (7369006388271/10000000000000) ≤ (233*x+610)/(523*y+663) := (le_div_iff₀ hd).2 (by linarith [ha.1,hb.2])
  have hh : (233*x+610)/(523*y+663) ≤ (7369006388275/10000000000000) := (div_le_iff₀ hd).2 (by linarith [ha.2,hb.1])
  have lo := cut_upper (-140) ((7369006388271/10000000000000)^2) (by decide +kernel) (by decide +kernel)
  have hi := cut_lower (-132) ((7369006388275/10000000000000)^2) (by decide +kernel)
  push_cast at lo hi
  exact ⟨lo.trans (pow_le_pow_left₀ (by norm_num) hl 2),
    (pow_le_pow_left₀ ((by norm_num : (0:ℝ) ≤ (7369006388271/10000000000000)).trans hl) hh 2).trans hi⟩

theorem literal9_data : literalExtremaCheck box9_0 = true ∧
    literalBindingCheck box9_0 = true ∧
    bytesAdmit literalBytes box9_0 (-155) 21 22 = true ∧
    literalExtremaCheck box9_1 = true ∧
    literalBindingCheck box9_1 = true ∧
    bytesAdmit literalBytes box9_1 (-35) 37 47 = true ∧
    bytesAdmit literalBytes box9_1 (-34) 37 47 = true ∧
    exactStepCheck box9_0 box9_1 [2] [] = true := by decide +kernel

theorem literal9_knots :
    literalHeight box9_0 21  < literalHeight box9_0 22 ∧
    literalHeight box9_1 37  ≤ literalHeight box9_0 21 ∧
    literalHeight box9_0 22  ≤ literalHeight box9_1 47 := by
  unfold literalHeight bandHeight
  unfold box9_0
  unfold box9_1
  dsimp only
  have h0 := periodBracket_sound (p := lrTail0.prepend lrWord0) (l := (6180299819152/10000000000000)) (h := (6180299819153/10000000000000)) (by decide +kernel)
  rw [periodValue_prepend (by decide : ∀ j ∈ lrWord0, 1 ≤ j ∧ j ≤ 3)] at h0
  have h1 := periodBracket_sound (p := lrTail1.prepend lrWord0) (l := (6180355192283/10000000000000)) (h := (6180355192284/10000000000000)) (by decide +kernel)
  rw [periodValue_prepend (by decide : ∀ j ∈ lrWord0, 1 ≤ j ∧ j ≤ 3)] at h1
  have h2 := periodBracket_sound (p := lrTail2.prepend lrWord1) (l := (6214166916753/10000000000000)) (h := (6214166916754/10000000000000)) (by decide +kernel)
  rw [periodValue_prepend (by decide : ∀ j ∈ lrWord1, 1 ≤ j ∧ j ≤ 3)] at h2
  have h3 := periodBracket_sound (p := lrTail3.prepend lrWord1) (l := (6214168617952/10000000000000)) (h := (6214168617953/10000000000000)) (by decide +kernel)
  rw [periodValue_prepend (by decide : ∀ j ∈ lrWord1, 1 ≤ j ∧ j ≤ 3)] at h3
  have h4 := periodBracket_sound (p := lrTail4.prepend lrWord2) (l := (6180311660867/10000000000000)) (h := (6180311660868/10000000000000)) (by decide +kernel)
  rw [periodValue_prepend (by decide : ∀ j ∈ lrWord2, 1 ≤ j ∧ j ≤ 3)] at h4
  have h5 := periodBracket_sound (p := lrTail5.prepend lrWord2) (l := (6180321403693/10000000000000)) (h := (6180321403694/10000000000000)) (by decide +kernel)
  rw [periodValue_prepend (by decide : ∀ j ∈ lrWord2, 1 ≤ j ∧ j ≤ 3)] at h5
  norm_num [QBounds.mem] at h0 h1 h2 h3 h4 h5 ⊢
  refine ⟨?_ , ?_ , ?_ ⟩
  all_goals linarith [h0.1, h0.2, h1.1, h1.2, h2.1, h2.2, h3.1, h3.2, h4.1, h4.2, h5.1, h5.2]
#print axioms literal9_data
#print axioms literal9_knots
#print axioms ratiobox9_0
#print axioms ratiobox9_1
theorem ratiobox175_0 : literalRatio box175_0 ∈ Set.Icc (rho ^ (-172 : ℤ)) (rho ^ (-168 : ℤ)) := by
  have ha := periodBracket_sound (p := lrTail4) (l := (7836161441598/10000000000000)) (h := (7836161441599/10000000000000)) (by decide +kernel)
  have hb := periodBracket_sound (p := lrTail6) (l := (6214168617952/10000000000000)) (h := (6214168617953/10000000000000)) (by decide +kernel)
  let x := periodValue lrTail4
  let y := periodValue lrTail6
  change (⟨(7836161441598/10000000000000),(7836161441599/10000000000000)⟩ : QBounds).mem x at ha
  change (⟨(6214168617952/10000000000000),(6214168617953/10000000000000)⟩ : QBounds).mem y at hb
  norm_num [QBounds.mem] at ha hb
  change (rho ^ (-172 : ℤ) ≤ ((734*x+2031)/(874*y+3261))^2 ∧
    ((734*x+2031)/(874*y+3261))^2 ≤ rho ^ (-168 : ℤ))
  have hd : 0 < (874*y+3261) := by linarith [hb.1]

  have hl : (6850928438059/10000000000000) ≤ (734*x+2031)/(874*y+3261) := (le_div_iff₀ hd).2 (by linarith [ha.1,hb.2])
  have hh : (734*x+2031)/(874*y+3261) ≤ (6850928438062/10000000000000) := (div_le_iff₀ hd).2 (by linarith [ha.2,hb.1])
  have lo := cut_upper (-172) ((6850928438059/10000000000000)^2) (by decide +kernel) (by decide +kernel)
  have hi := cut_lower (-168) ((6850928438062/10000000000000)^2) (by decide +kernel)
  push_cast at lo hi
  exact ⟨lo.trans (pow_le_pow_left₀ (by norm_num) hl 2),
    (pow_le_pow_left₀ ((by norm_num : (0:ℝ) ≤ (6850928438059/10000000000000)).trans hl) hh 2).trans hi⟩

theorem ratiobox175_1 : literalRatio box175_1 ∈ Set.Icc (rho ^ (96 : ℤ)) (rho ^ (104 : ℤ)) := by
  have ha := periodBracket_sound (p := lrTail8) (l := (2649110640673/10000000000000)) (h := (2649110640674/10000000000000)) (by decide +kernel)
  have hb := periodBracket_sound (p := lrTail5) (l := (2649110640673/10000000000000)) (h := (2649110640674/10000000000000)) (by decide +kernel)
  let x := periodValue lrTail8
  let y := periodValue lrTail5
  change (⟨(2649110640673/10000000000000),(2649110640674/10000000000000)⟩ : QBounds).mem x at ha
  change (⟨(2649110640673/10000000000000),(2649110640674/10000000000000)⟩ : QBounds).mem y at hb
  norm_num [QBounds.mem] at ha hb
  change (rho ^ (96 : ℤ) ≤ ((10326*x+23417)/(7396*y+18927))^2 ∧
    ((10326*x+23417)/(7396*y+18927))^2 ≤ rho ^ (104 : ℤ))
  have hd : 0 < (7396*y+18927) := by linarith [hb.1]

  have hl : (12521362758466/10000000000000) ≤ (10326*x+23417)/(7396*y+18927) := (le_div_iff₀ hd).2 (by linarith [ha.1,hb.2])
  have hh : (10326*x+23417)/(7396*y+18927) ≤ (12521362758470/10000000000000) := (div_le_iff₀ hd).2 (by linarith [ha.2,hb.1])
  have lo := cut_upper (96) ((12521362758466/10000000000000)^2) (by decide +kernel) (by decide +kernel)
  have hi := cut_lower (104) ((12521362758470/10000000000000)^2) (by decide +kernel)
  push_cast at lo hi
  exact ⟨lo.trans (pow_le_pow_left₀ (by norm_num) hl 2),
    (pow_le_pow_left₀ ((by norm_num : (0:ℝ) ≤ (12521362758466/10000000000000)).trans hl) hh 2).trans hi⟩

theorem ratiobox175_2 : literalRatio box175_2 ∈ Set.Icc (rho ^ (300 : ℤ)) (rho ^ (308 : ℤ)) := by
  have ha := periodBracket_sound (p := lrTail6) (l := (6214168617952/10000000000000)) (h := (6214168617953/10000000000000)) (by decide +kernel)
  have hb := periodBracket_sound (p := lrTail3) (l := (6092257250810/10000000000000)) (h := (6092257250811/10000000000000)) (by decide +kernel)
  let x := periodValue lrTail6
  let y := periodValue lrTail3
  change (⟨(6214168617952/10000000000000),(6214168617953/10000000000000)⟩ : QBounds).mem x at ha
  change (⟨(6092257250810/10000000000000),(6092257250811/10000000000000)⟩ : QBounds).mem y at hb
  norm_num [QBounds.mem] at ha hb
  change (rho ^ (300 : ℤ) ≤ ((2765*x+10326)/(3261*y+4135))^2 ∧
    ((2765*x+10326)/(3261*y+4135))^2 ≤ rho ^ (308 : ℤ))
  have hd : 0 < (3261*y+4135) := by linarith [hb.1]

  have hl : (19674676901531/10000000000000) ≤ (2765*x+10326)/(3261*y+4135) := (le_div_iff₀ hd).2 (by linarith [ha.1,hb.2])
  have hh : (2765*x+10326)/(3261*y+4135) ≤ (19674676901536/10000000000000) := (div_le_iff₀ hd).2 (by linarith [ha.2,hb.1])
  have lo := cut_upper (300) ((19674676901531/10000000000000)^2) (by decide +kernel) (by decide +kernel)
  have hi := cut_lower (308) ((19674676901536/10000000000000)^2) (by decide +kernel)
  push_cast at lo hi
  exact ⟨lo.trans (pow_le_pow_left₀ (by norm_num) hl 2),
    (pow_le_pow_left₀ ((by norm_num : (0:ℝ) ≤ (19674676901531/10000000000000)).trans hl) hh 2).trans hi⟩

theorem literal175_data : literalExtremaCheck box175_0 = true ∧
    literalBindingCheck box175_0 = true ∧
    bytesAdmit literalBytes box175_0 (-43) 2 3 = true ∧
    literalExtremaCheck box175_1 = true ∧
    literalBindingCheck box175_1 = true ∧
    bytesAdmit literalBytes box175_1 (24) 6 61 = true ∧
    bytesAdmit literalBytes box175_1 (25) 6 61 = true ∧
    exactStepCheck box175_0 box175_1 [1,3,2] [1,1,2] = true ∧
    literalExtremaCheck box175_2 = true ∧
    literalBindingCheck box175_2 = true ∧
    bytesAdmit literalBytes box175_2 (75) 33 63 = true ∧
    bytesAdmit literalBytes box175_2 (76) 33 63 = true ∧
    exactStepCheck box175_0 box175_2 [1,3] [1] = true := by decide +kernel

theorem literal175_knots :
    literalHeight box175_0 2  < literalHeight box175_0 3 ∧
    literalHeight box175_1 6  ≤ literalHeight box175_0 2 ∧
    literalHeight box175_2 33  ≤ literalHeight box175_1 61 ∧
    literalHeight box175_0 3  ≤ literalHeight box175_2 63 ∧
    literalHeight box175_1 61  < literalHeight box175_0 3 ∧
    literalHeight box175_0 2  < literalHeight box175_2 33 := by
  unfold literalHeight bandHeight
  unfold box175_0
  unfold box175_1
  unfold box175_2
  dsimp only
  have h0 := periodBracket_sound (p := lrTail4.prepend lrWord3) (l := (6198915309321/10000000000000)) (h := (6198915309322/10000000000000)) (by decide +kernel)
  rw [periodValue_prepend (by decide : ∀ j ∈ lrWord3, 1 ≤ j ∧ j ≤ 3)] at h0
  have h1 := periodBracket_sound (p := lrTail5.prepend lrWord3) (l := (6198916203656/10000000000000)) (h := (6198916203657/10000000000000)) (by decide +kernel)
  rw [periodValue_prepend (by decide : ∀ j ∈ lrWord3, 1 ≤ j ∧ j ≤ 3)] at h1
  have h2 := periodBracket_sound (p := lrTail6.prepend lrWord4) (l := (6212817653009/10000000000000)) (h := (6212817653010/10000000000000)) (by decide +kernel)
  rw [periodValue_prepend (by decide : ∀ j ∈ lrWord4, 1 ≤ j ∧ j ≤ 3)] at h2
  have h3 := periodBracket_sound (p := lrTail7.prepend lrWord4) (l := (6212817921340/10000000000000)) (h := (6212817921341/10000000000000)) (by decide +kernel)
  rw [periodValue_prepend (by decide : ∀ j ∈ lrWord4, 1 ≤ j ∧ j ≤ 3)] at h3
  have h4 := periodBracket_sound (p := lrTail8.prepend lrWord5) (l := (6198915322257/10000000000000)) (h := (6198915322258/10000000000000)) (by decide +kernel)
  rw [periodValue_prepend (by decide : ∀ j ∈ lrWord5, 1 ≤ j ∧ j ≤ 3)] at h4
  have h5 := periodBracket_sound (p := lrTail9.prepend lrWord5) (l := (6198915328561/10000000000000)) (h := (6198915328562/10000000000000)) (by decide +kernel)
  rw [periodValue_prepend (by decide : ∀ j ∈ lrWord5, 1 ≤ j ∧ j ≤ 3)] at h5
  have h6 := periodBracket_sound (p := lrTail5.prepend lrWord6) (l := (6212817674583/10000000000000)) (h := (6212817674584/10000000000000)) (by decide +kernel)
  rw [periodValue_prepend (by decide : ∀ j ∈ lrWord6, 1 ≤ j ∧ j ≤ 3)] at h6
  have h7 := periodBracket_sound (p := lrTail4.prepend lrWord6) (l := (6212817684628/10000000000000)) (h := (6212817684629/10000000000000)) (by decide +kernel)
  rw [periodValue_prepend (by decide : ∀ j ∈ lrWord6, 1 ≤ j ∧ j ≤ 3)] at h7
  have h8 := periodBracket_sound (p := lrTail6.prepend lrWord7) (l := (6198915309321/10000000000000)) (h := (6198915309322/10000000000000)) (by decide +kernel)
  rw [periodValue_prepend (by decide : ∀ j ∈ lrWord7, 1 ≤ j ∧ j ≤ 3)] at h8
  have h9 := periodBracket_sound (p := lrTail7.prepend lrWord7) (l := (6198915336088/10000000000000)) (h := (6198915336089/10000000000000)) (by decide +kernel)
  rw [periodValue_prepend (by decide : ∀ j ∈ lrWord7, 1 ≤ j ∧ j ≤ 3)] at h9
  have h10 := periodBracket_sound (p := lrTail3.prepend lrWord8) (l := (6212817653009/10000000000000)) (h := (6212817653010/10000000000000)) (by decide +kernel)
  rw [periodValue_prepend (by decide : ∀ j ∈ lrWord8, 1 ≤ j ∧ j ≤ 3)] at h10
  have h11 := periodBracket_sound (p := lrTail2.prepend lrWord8) (l := (6212817696752/10000000000000)) (h := (6212817696753/10000000000000)) (by decide +kernel)
  rw [periodValue_prepend (by decide : ∀ j ∈ lrWord8, 1 ≤ j ∧ j ≤ 3)] at h11
  norm_num [QBounds.mem] at h0 h1 h2 h3 h4 h5 h6 h7 h8 h9 h10 h11 ⊢
  refine ⟨?_ , ?_ , ?_ , ?_ , ?_ , ?_ ⟩
  all_goals linarith [h0.1, h0.2, h1.1, h1.2, h2.1, h2.2, h3.1, h3.2, h4.1, h4.2, h5.1, h5.2, h6.1, h6.2, h7.1, h7.2, h8.1, h8.2, h9.1, h9.2, h10.1, h10.2, h11.1, h11.2]
#print axioms literal175_data
#print axioms literal175_knots
#print axioms ratiobox175_0
#print axioms ratiobox175_1
#print axioms ratiobox175_2
end Berstein.AdaptiveQuarter
