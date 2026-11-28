import Mixed39TagActual
import Berstein.CFPrefixBounds

namespace Berstein.Mixed39.TagBounds
open HallRay.ContinuedFraction
open Berstein.Mixed39.TagTable
open Berstein.Mixed39.TagActual

def code (r : Row) : QBounds :=
  ⟨(r.derivativeLo : ℚ) / 281474976710656, (r.derivativeHi : ℚ) / 281474976710656⟩

def unitQ : QBounds := ⟨0,1⟩

def anchorBox (r : Row) : QBounds :=
  CFPrefixBounds.enclose ((List.range 36).map (rowDigits r)) unitQ

def lowD (r : Row) : ℚ := (foldMatrix r.word).c * (anchorBox r).lo + (foldMatrix r.word).d
def highD (r : Row) : ℚ := (foldMatrix r.word).c * (anchorBox r).hi + (foldMatrix r.word).d

def inBounds (r : Row) : Prop :=
  0 < lowD r ∧ (code r).lo * (highD r)^2 ≤ 1 ∧
    1 ≤ (code r).hi * (lowD r)^2

instance (r : Row) : Decidable (inBounds r) := by unfold inBounds; infer_instance

set_option maxHeartbeats 0 in
set_option maxRecDepth 12000 in
theorem check_derivative_boxes : rows.all (fun r => decide (inBounds r)) = true := by decide +kernel

theorem anchorBox_sound (r : Row) : (anchorBox r).mem (anchor r) :=
  CFPrefixBounds.value_sound _ 36 unitQ (by decide)
    (by simpa [unitQ,QBounds.mem] using value_zero_mem_Icc (fun i => rowDigits r (36+i)))

theorem derivative_code_sound {r : Row} (hr : r ∈ rows) :
    (code r).mem (1 / (extDen r)^2) := by
  have h := of_decide_eq_true (List.all_eq_true.mp check_derivative_boxes r hr)
  rcases show inBounds r from h with ⟨h0, hl, hh⟩
  have hl' : ((code r).lo : ℝ) * ((highD r : ℝ)^2) ≤ 1 := by exact_mod_cast hl
  have hh' : 1 ≤ ((code r).hi : ℝ) * ((lowD r : ℝ)^2) := by exact_mod_cast hh
  have h0' : 0 < (lowD r : ℝ) := by exact_mod_cast h0
  have ha := anchorBox_sound r
  have hc : (0 : ℝ) ≤ (foldMatrix r.word).c := by positivity
  have h₁ : (lowD r : ℝ) ≤ extDen r := by
    unfold lowD extDen
    push_cast
    gcongr
    exact ha.1
  have h₂ : extDen r ≤ (highD r : ℝ) := by
    unfold highD extDen
    push_cast
    gcongr
    exact ha.2
  have he := h0'.trans_le h₁
  have hhi := he.trans_le h₂
  have hs : 0 < (extDen r)^2 := pow_pos he 2
  have hl0 : 0 ≤ ((code r).lo : ℝ) := by apply Rat.cast_nonneg.mpr; change (0 : ℚ) ≤ _ / 281474976710656; positivity
  have hh0 : 0 ≤ ((code r).hi : ℝ) := by apply Rat.cast_nonneg.mpr; change (0 : ℚ) ≤ _ / 281474976710656; positivity
  constructor
  · apply (le_div_iff₀ hs).mpr
    exact (mul_le_mul_of_nonneg_left ((sq_le_sq₀ he.le hhi.le).mpr h₂) hl0).trans hl'
  · apply (div_le_iff₀ hs).mpr
    exact hh'.trans (mul_le_mul_of_nonneg_left ((sq_le_sq₀ h0'.le he.le).mpr h₁) hh0)

theorem actual_derivative_code_sound {r : Row} (hr : r ∈ rows) (u : Word) :
    (code r).mem (Normalization.scale (u ++ r.word.map asDigit) (anchor r) /
      Normalization.scale u (parentAnchor r)) := by
  rw [relative_factor hr]
  exact derivative_code_sound hr

open Berstein.GraphCertificate in
/-- For decoded tagged rows with matching graph fields, the two derivative
premises are kernel-proved by the dyadic replay. -/
theorem accepted_tagged_bin_cover {r s : Row} (hr : r ∈ rows) (hs : s ∈ rows)
    (u v : Word) (input : Input) (bin : Nat) (left right : Transition)
    (vl : left.constant = r.tag) (vr : right.constant = s.tag)
    (hl : left.derivative = code r) (hh : right.derivative = code s)
    (vertex : Vertex) (hcheck : mappedBinsCheck input bin left right vertex = true)
    (hfirst : vertex.first ≤ vertex.last) (hlast : vertex.last < input.bins)
    (cut : Nat → ℝ) (hcut : ∀ k ≤ input.bins, (input.grid[k]?.getD default).mem (cut k))
    (S : ℝ) (hparent : cut bin ≤ S ∧ S ≤ cut (bin+1)) (hbin : bin < input.bins) :
    let dl := Normalization.scale (u ++ r.word.map asDigit) (anchor r) /
      Normalization.scale u (parentAnchor r)
    let dr := Normalization.scale (v ++ s.word.map asDigit) (anchor s) /
      Normalization.scale v (parentAnchor s)
    ∃ k, vertex.first ≤ k ∧ k ≤ vertex.last ∧ cut k ≤ S*dr/dl ∧ S*dr/dl ≤ cut (k+1) := by
  apply mapped_bins_for_tagged hr hs u v input bin left right vl vr vertex
    hcheck hfirst hlast cut hcut S hparent hbin
  · rw [hl]
    exact actual_derivative_code_sound hr u
  · rw [hh]
    exact actual_derivative_code_sound hs v

theorem rejects_bad_derivative :
    ¬ inBounds (⟨0,0,0,1,[],[],[3,1,2,1,3,1,1,1],281474976710656,0⟩ : Row) := by decide +kernel

#print axioms accepted_tagged_bin_cover
#print axioms rejects_bad_derivative
#print axioms check_derivative_boxes
#print axioms actual_derivative_code_sound
end Berstein.Mixed39.TagBounds
