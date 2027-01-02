import HazelCommonSource19

namespace Berstein.HazelCommonSource19
open Berstein.AdaptiveHazelPacket
open Berstein.AdaptiveHazelTraceCheck
open Berstein.AdaptiveWidthGeometry

def axisDiff (i : Nat) (w : List Nat) (j : Nat) (k : Nat)
    (v : List Nat) (t : Nat) (l : Nat) (shape : Bnd) : Bnd :=
  let u := fineChildBoxes w j
  let x := fineChildBoxes v t
  knotDiff (fineLo i) (fineHi i) u.1 u.2 x.1 x.2 shape.1 shape.2 k l

theorem actual_child_hull {i j : Nat} {w : List Nat} (hi : i<42) (hj : j<42)
    (hl : legal i w j=true) :
    let u := actualChild w (exactLo j) (exactHi j)
    (exactLo i≤u.1 ∧ u.1≤exactHi i) ∧
    (exactLo i≤u.2 ∧ u.2≤exactHi i) := by
  have hz := endpoint_order hj
  unfold actualChild AdaptiveBudPacket.actualChild
  split
  · exact ⟨legal_word_hull hi hl ⟨le_rfl,hz.2.1⟩,
      legal_word_hull hi hl ⟨hz.2.1,le_rfl⟩⟩
  · exact ⟨legal_word_hull hi hl ⟨hz.2.1,le_rfl⟩,
      legal_word_hull hi hl ⟨le_rfl,hz.2.1⟩⟩

theorem axis_diff_sound {i j t : Nat} {w v : List Nat} {k l : Nat} {shape : Bnd} {r : ℝ}
    (hi : i<42) (hj : j<42) (ht : t<42) (hw : legal i w j=true) (hv : legal i v t=true)
    (hcw : fineAxisCheck i w j=true) (hcv : fineAxisCheck i v t=true)
    (ha : 0≤shape.1) (hr : Encl shape r) (hk : k≤208) (hl : l≤208) :
    let U := actualAxis i w j r
    let V := actualAxis i v t r
    Encl (axisDiff i w j k v t l shape) (realKnot U.1 U.2 k-realKnot V.1 V.2 l) := by
  have ⟨hm,hM⟩ := fine_data_enclosed hi
  have ⟨hu,hz⟩ := fine_child_encl (legal_digits hw) hj
  have ⟨hx,hy⟩ := fine_child_encl (legal_digits hv) ht
  have ⟨⟨hmu,huM⟩,⟨hmz,hzM⟩⟩ := actual_child_hull hi hj hw
  have ⟨⟨hmx,hxM⟩,⟨hmy,hyM⟩⟩ := actual_child_hull hi ht hv
  unfold fineAxisCheck at hcw hcv
  simp only [Bool.and_eq_true,decide_eq_true_eq] at hcw hcv
  obtain ⟨⟨⟨⟨⟨hm0,hgap⟩,hu0⟩,hz0⟩,_⟩,_⟩ := hcw
  obtain ⟨⟨⟨⟨⟨_,_⟩,hx0⟩,hy0⟩,_⟩,_⟩ := hcv
  exact knot_diff_sound hm hM hu hz hx hy hm0 hu0 hz0 hx0 hy0 hgap
    hmu huM hmz hzM hmx hxM hmy hyM ha hr.1 hr.2 hk hl

theorem realKnot_reflect {u v : ℝ} {k : Nat} (hk : k≤208) :
    realKnot (1-v) (1-u) k = 1-realKnot u v (208-k) := by
  unfold realKnot
  rw [Nat.cast_sub hk]
  norm_num
  ring

#print axioms axis_diff_sound
#print axioms realKnot_reflect
end Berstein.HazelCommonSource19
