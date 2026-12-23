import AdaptiveInfiniteTails
import AdaptiveLiteralPath

namespace Berstein.AdaptiveQuarter
open Berstein QBounds
set_option maxRecDepth 50000
set_option maxHeartbeats 12000000

noncomputable def physicalEval (ratio : ℝ) (lw rw : List ℕ) :=
  evalState0 ratio (modelCoords (matrixShapeQ lw : ℝ) physicalTail)
    (modelCoords (matrixShapeQ rw : ℝ) physicalTail)

theorem realized_chart_row {ratio z : ℝ} {l r : List ℕ}
    (hl : ∀ d ∈ l, 0 < d) (hr : ∀ d ∈ r, 0 < d)
    (hfl : chartFollow 1 l = some 0) (hfr : chartFollow 1 r = some 0)
    (hb : ratio ∈ Set.Icc (rho ^ (-408 : ℤ)) (rho ^ (-404 : ℤ)))
    (hz : z ∈ Set.Icc (physicalEval ratio (literalState0Seed ++ l) (literalState0Seed ++ r) 0 0 28)
      (physicalEval ratio (literalState0Seed ++ l) (literalState0Seed ++ r) 0 0 29)) :
    let eval := physicalEval ratio (literalState0Seed ++ l) (literalState0Seed ++ r)
    ∃ p ∈ samples, ∃ h ∈ p.hops,
      z ∈ Set.Icc (eval h.lm h.rm h.first) (eval h.lm h.rm h.stop) ∧
      ∃ i : ℕ, ∃ hi : i < h.masks.length,
        ratio * (movedDerivative h.rm (matrixShapeQ (literalState0Seed ++ r) : ℝ)
                  (physicalTail 0) physicalChild /
                 movedDerivative h.lm (matrixShapeQ (literalState0Seed ++ l) : ℝ)
                  (physicalTail 0) physicalChild) ∈
          Set.Icc (rho ^ (4*(h.a+i))) (rho ^ (4*(h.a+i+1))) ∧
        ∀ j : ℕ, h.first ≤ j → j < h.stop →
          (h.masks.get ⟨i, hi⟩).testBit j = true := by
  have hs := seedShape_mem literalState0Seed_mem
  exact physical_sample_row hb hs hs (actual_state0_path hl hfl) (actual_state0_path hr hfr)
    physicalTail_conforms physicalTail_conforms
    (fun _ hp h hh => conformingChildren hp hh (by simp))
    (fun _ hp h hh => conformingChildren hp hh (by simp)) hz

def leftExtension : List ℕ := [3,2,1,1,1,1,1]
def rightExtension : List ℕ := [3,1,1,1,2,1,1,1,1]

def leftWord := literalState0Seed ++ leftExtension
def rightWord := literalState0Seed ++ rightExtension

noncomputable def pairRatio (l r : List ℕ) (anchor : ℝ) : ℝ :=
  let (_,_,lc,ld) := wordMatrix l
  let (_,_,rc,rd) := wordMatrix r
  ((lc * anchor + ld) / (rc * anchor + rd))^2

noncomputable def exampleRatio := pairRatio leftWord rightWord (physicalTail 0)

theorem exampleRatio_physical_bin :
    exampleRatio ∈ Set.Icc (rho ^ (-408 : ℤ)) (rho ^ (-404 : ℤ)) := by
  have hx := sample_tail_of_prefix (physicalTail_conforms 0)
  have hx' : (2676 / 10000 : ℝ) ≤ physicalTail 0 ∧ physicalTail 0 ≤ (2678/10000 : ℝ) := by
    change (↑(dy 75347266271381) : ℝ) ≤ physicalTail 0 ∧ physicalTail 0 ≤ (↑(dy 75347266271382) : ℝ) at hx
    constructor
    · refine le_trans ?_ hx.1
      norm_num [dy,unit]
    · refine le_trans hx.2 ?_
      norm_num [dy,unit]
  have hl : (1629/10000 : ℝ) ≤ exampleRatio := by
    change (1629/10000 : ℝ) ≤ ((417*physicalTail 0+673) / (1022*physicalTail 0+1669))^2
    have hd : (0 : ℝ) < 1022*physicalTail 0+1669 := by linarith [hx'.1]
    have h : (4037/10000 : ℝ) ≤ (417*physicalTail 0+673)/(1022*physicalTail 0+1669) := by
      apply (le_div_iff₀ hd).2
      linarith [hx'.1]
    have hs := pow_le_pow_left₀ (by norm_num : (0 : ℝ) ≤ 4037/10000) h 2
    exact le_trans (by norm_num) hs
  have hu : exampleRatio ≤ (1633/10000 : ℝ) := by
    change ((417*physicalTail 0+673) / (1022*physicalTail 0+1669))^2 ≤ (1633/10000 : ℝ)
    have hd : (0 : ℝ) < 1022*physicalTail 0+1669 := by linarith [hx'.1]
    have hn : (0 : ℝ) ≤ 417*physicalTail 0+673 := by linarith [hx'.1]
    have h : (417*physicalTail 0+673)/(1022*physicalTail 0+1669) ≤ (404/1000 : ℝ) := by
      apply (div_le_iff₀ hd).2
      linarith [hx'.2]
    exact le_trans (pow_le_pow_left₀ (div_nonneg hn hd.le) h 2) (by norm_num)
  have low := cut_upper (-408) (1629/10000) (by decide +kernel) (by decide +kernel)
  have high := cut_lower (-404) (1633/10000) (by decide +kernel)
  norm_num only [Rat.cast_div, Rat.cast_ofNat] at low high
  exact ⟨low.trans hl, hu.trans high⟩

theorem exampleRow_nonempty :
    physicalEval exampleRatio leftWord rightWord 0 0 28 <
      physicalEval exampleRatio leftWord rightWord 0 0 29 := by
  have H (r : ℝ) (hr : 0 ≤ r) : modelCoords r physicalTail 0 < modelCoords r physicalTail 1 := by
    have h0 := sample_tail_of_prefix (physicalTail_conforms 0)
    have h1 := sample_tail_of_prefix (physicalTail_conforms 1)
    change (↑(dy 75347266271381) : ℝ) ≤ physicalTail 0 ∧ physicalTail 0 ≤ (↑(dy 75347266271382) : ℝ) at h0
    change (↑(dy 222038183080006) : ℝ) ≤ physicalTail 1 ∧ physicalTail 1 ≤ (↑(dy 222038183080007) : ℝ) at h1
    have hs : physicalTail 0 < physicalTail 1 :=
      lt_of_le_of_lt h0.2 (lt_of_lt_of_le (by norm_num [dy,unit]) h1.1)
    have hpos0 : 0 ≤ physicalTail 0 := le_trans (by norm_num [dy,unit]) h0.1
    have hpos1 : 0 ≤ physicalTail 1 := hpos0.trans hs.le
    have hp0 : (0 : ℝ) < 1+r*physicalTail 0 := by positivity
    have hp1 : (0 : ℝ) < 1+r*physicalTail 1 := by positivity
    simp only [modelCoords, Function.comp_apply, coord, Bool.false_eq_true, if_false, valueRatio, sub_self]
    simpa only [one_mul, zero_mul] using mul_pos (sub_pos.mpr hs) (div_pos hp0 hp1)
  have hl : (0 : ℝ) ≤ (matrixShapeQ leftWord : ℝ) := by exact_mod_cast (by decide +kernel : 0 ≤ matrixShapeQ leftWord)
  have hr : (0 : ℝ) ≤ (matrixShapeQ rightWord : ℝ) := by exact_mod_cast (by decide +kernel : 0 ≤ matrixShapeQ rightWord)
  have hb := (zpow_pos rho_pos (-408 : ℤ)).le.trans exampleRatio_physical_bin.1
  unfold physicalEval evalState0 interp
  simp only [sampleMoves]
  push_cast
  have E (x y : ℝ) (hxy : x < y) :
      (1-(28:ℝ)/64)*x+((28:ℝ)/64)*y < (1-(29:ℝ)/64)*x+((29:ℝ)/64)*y := by linarith
  exact add_lt_add_of_lt_of_le (E _ _ (H _ hl)) (mul_le_mul_of_nonneg_left (E _ _ (H _ hr)).le hb)

#print axioms realized_chart_row
#print axioms exampleRatio_physical_bin
#print axioms exampleRow_nonempty
end Berstein.AdaptiveQuarter
