import AdaptivePeriodicTape

namespace Berstein.AdaptiveQuarter
open HallRay.ContinuedFraction
set_option maxRecDepth 50000
set_option maxHeartbeats 16000000

def hazelLeft : List Nat := [1,1,2,3,1,3,2,3]
def hazelRight : List Nat := [1,2,1,1,2,3,1,3,2,3]
def hazelWord : List PartialQuotient := (hazelLeft.reverse ++ [3] ++ hazelRight).map ternaryDigit
def hazelPad (n : ℕ) : PartialQuotient := ternaryDigit ([3,2,3,1][n]?.getD 2)
def hazelTape : BiSequence := periodicTape hazelWord hazelPad hazelPad 4 4

theorem hazel_tape_ternary : ∀ j, (hazelTape j).val ≤ 3 := by
  apply periodicTape_ternary
  · intro x hx
    obtain ⟨n,_,rfl⟩ := List.mem_map.mp hx
    exact ternaryDigit_le n
  · intro _
    exact ternaryDigit_le _
  · intro _
    exact ternaryDigit_le _

theorem hazel_center_mem_markov : localValue hazelTape 8 ∈ markovSpectrum := by
  refine periodicTape_markov_of_checks (r:=24) (c:=422/100)
    (fun x hx => ?_) (fun _ => ternaryDigit_le _) (fun _ => ternaryDigit_le _)
    (by decide +kernel) (by decide +kernel)
  obtain ⟨n,_,rfl⟩ := List.mem_map.mp hx
  exact ternaryDigit_le n

theorem hazel_noncentral_bound (j : ℤ) (hj : j ≠ 8) :
    localValue hazelTape j ≤ (422/100 : ℝ) := by
  have h : checkPeriodicTape hazelWord hazelPad hazelPad 4 4 8 24 (422/100) = true :=
    by decide +kernel
  have bound := checkedPosition_sound hazel_tape_ternary ((checkPeriodicTape_iff.mp h).2 j hj)
  norm_num at bound ⊢
  exact bound

/-- The named background witness has a uniform strict noncentral margin. -/
theorem hazel_center_margin (j : ℤ) (hj : j ≠ 8) :
    localValue hazelTape j + (9/100 : ℝ) ≤ localValue hazelTape 8 := by
  have hc := checkedLower_sound (radius:=24) (j:=8) (bound:=431/100)
    hazel_tape_ternary (by decide +kernel)
  have ho := hazel_noncentral_bound j hj
  norm_num at hc ho ⊢
  linarith

def hazelPeriod : PeriodDigits := ⟨[],[1,3,2,3]⟩

theorem hazel_left_period (k : ℕ) :
    leftDigits hazelTape 8 (8+k) = periodStream hazelPeriod k := by
  have hidx : (8:ℤ) - ((8+k : ℕ) : ℤ) - 1 = -(k:ℤ)-1 := by omega
  simp only [leftDigits,hazelTape,hidx]
  rw [periodicTape_left _ _ _ _ _ _ (by omega)]
  have hm : ((-(k:ℤ)-1) % 4).toNat = 3-k%4 := by omega
  change hazelPad (((-(k:ℤ)-1) % 4).toNat) = _
  rw [hm]
  have hr : k % 4 = 0 ∨ k % 4 = 1 ∨ k % 4 = 2 ∨ k % 4 = 3 := by omega
  rcases hr with h|h|h|h <;> simp [hazelPad,periodStream,periodicNat,hazelPeriod,h]

theorem hazel_right_period (k : ℕ) :
    rightDigits hazelTape 8 (10+k) = periodStream hazelPeriod k := by
  have hidx : (8:ℤ) + ((10+k : ℕ) : ℤ) + 1 = 19+(k:ℤ) := by omega
  simp only [rightDigits,hazelTape,hidx]
  rw [periodicTape_right _ _ _ _ _ _ (by change (19:ℤ) ≤ 19 + (k:ℤ); omega)]
  have hm : ((19+(k:ℤ)) % 4).toNat = (3 + k%4)%4 := by omega
  change hazelPad (((19+(k:ℤ)) % 4).toNat) = _
  rw [hm]
  have hr : k % 4 = 0 ∨ k % 4 = 1 ∨ k % 4 = 2 ∨ k % 4 = 3 := by omega
  rcases hr with h|h|h|h <;> simp [hazelPad,periodStream,periodicNat,hazelPeriod,h]

theorem hazel_center_prefix_value :
    localValue hazelTape 8 =
      3 + prefixValue hazelLeft (periodValue hazelPeriod) +
        prefixValue hazelRight (periodValue hazelPeriod) := by
  unfold localValue
  rw [value_nat_prefix (leftDigits hazelTape 8) 8,
    value_nat_prefix (rightDigits hazelTape 8) 10]
  simp only [hazel_left_period, hazel_right_period]
  rfl

theorem hazel_period_value :
    periodValue hazelPeriod = (-4+2*Real.sqrt 10)/3 := by
  let x := periodValue hazelPeriod
  have hx : 0 ≤ x := (value_zero_mem_Icc _).1
  have shift : (fun k => periodStream hazelPeriod (4+k)) = periodStream hazelPeriod := by
    funext k
    have hm : (4+k)%4 = k%4 := by omega
    simp [periodStream,periodicNat,hazelPeriod,hm]
  have fixed : x = prefixValue [1,3,2,3] x := by
    change value 0 (periodStream hazelPeriod) = prefixValue [1,3,2,3] x
    rw [value_nat_prefix (periodStream hazelPeriod) 4,shift]
    rfl
  have mobius : prefixValue [1,3,2,3] x = (7*x+24)/(9*x+31) := by
    simp only [prefixValue,Nat.cast_ofNat]
    field_simp (disch := positivity)
    <;> ring
  rw [mobius] at fixed
  have hp : 0 < 9*x+31 := by positivity
  have poly := (eq_div_iff hp.ne').mp fixed
  have sq : (3*x+4)^2 = 40 := by nlinarith only [poly]
  have hnonneg : 0 ≤ 3*x+4 := by positivity
  have root : 3*x+4 = 2*Real.sqrt 10 := by
    calc
      3*x+4 = Real.sqrt ((3*x+4)^2) := (Real.sqrt_sq hnonneg).symm
      _ = Real.sqrt (4*10) := by rw [sq]; norm_num
      _ = _ := by
        rw [Real.sqrt_mul (by norm_num : (0:ℝ) ≤ 4),
          show Real.sqrt (4 : ℝ) = 2 by
            convert Real.sqrt_sq (show (0 : ℝ) ≤ 2 by norm_num) using 1 <;> norm_num]
  change x = _
  linarith

theorem hazel_background_exact :
    localValue hazelTape 8 = (13369-452*Real.sqrt 10)/2769 := by
  rw [hazel_center_prefix_value]
  let x := periodValue hazelPeriod
  have hx : 0 ≤ x := (value_zero_mem_Icc _).1
  have hL : prefixValue hazelLeft x = (111*x+382)/(188*x+647) := by
    simp only [hazelLeft,prefixValue,Nat.cast_ofNat]
    field_simp (disch := positivity)
    <;> ring
  have hR : prefixValue hazelRight x = (487*x+1676)/(675*x+2323) := by
    simp only [hazelRight,prefixValue,Nat.cast_ofNat]
    field_simp (disch := positivity)
    <;> ring
  change 3 + prefixValue hazelLeft x + prefixValue hazelRight x = _
  rw [hL,hR]
  have hpa : 188*x+647 ≠ 0 := by positivity
  have hpb : 675*x+2323 ≠ 0 := by positivity
  field_simp
  have hx' : x = (-4+2*Real.sqrt 10)/3 := hazel_period_value
  rw [hx']
  have sq : Real.sqrt (10:ℝ)^2 = 10 := Real.sq_sqrt (by norm_num)
  nlinarith [sq, congrArg (fun z : ℝ => Real.sqrt 10 * z) sq]

theorem hazel_background_mem_markov :
    (13369-452*Real.sqrt 10)/2769 ∈ markovSpectrum := by
  rw [← hazel_background_exact]
  exact hazel_center_mem_markov

#print axioms hazel_noncentral_bound
#print axioms hazel_center_margin
#print axioms hazel_background_exact
#print axioms hazel_background_mem_markov
end Berstein.AdaptiveQuarter
