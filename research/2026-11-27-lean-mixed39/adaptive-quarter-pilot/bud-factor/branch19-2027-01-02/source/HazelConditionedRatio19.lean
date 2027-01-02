import HazelWordGeometry

/-! The R13 ordinary/conditioned C++ cover engine can be certified one
child-bin at a time. If the child ratio is in a bin, the parent ratio
can be narrowed by inverting the positive width quotient. Neither
endpoint nor shape choices are modified. -/
namespace Berstein.HazelConditionedRatio19
open Berstein.AdaptiveHazelPacket
open Berstein.AdaptiveBudPacket (ratio_bounds)

def conditionRatio (parent w t : Bnd) (k : Int) : Bnd :=
  (max parent.1 (cut k*w.1/t.2), min parent.2 (cut (k+1)*w.2/t.1))

theorem conditioned_ratio_sound {parent w t : Bnd} {rw rt r : ℝ} {k : Int}
    (hw : Encl w rw) (ht : Encl t rt) (hwp : 0<w.1) (htp : 0<t.1)
    (hp : Encl parent r) (hk0 : 0≤cut k)
    (hkl : (cut k:ℝ)≤r*rt/rw) (hkh : r*rt/rw≤(cut (k+1):ℝ)) :
    Encl (conditionRatio parent w t k) r := by
  have hwp' : (0:ℝ)<w.1 := by exact_mod_cast hwp
  have htp' : (0:ℝ)<t.1 := by exact_mod_cast htp
  have hrw : 0<rw := hwp'.trans_le hw.1
  have hrt : 0<rt := htp'.trans_le ht.1
  have H := ratio_bounds ht hw htp hwp hk0 hkl hkh
  have E : (r*rt/rw)*rw/rt=r := by field_simp [ne_of_gt hrw,ne_of_gt hrt]
  rw [E] at H
  exact ⟨by simp only [conditionRatio,Rat.cast_max]; exact max_le hp.1 H.1,
    by simp only [conditionRatio,Rat.cast_min]; exact le_min hp.2 H.2⟩

/-- A different finite union may be used in each possible child ratio bin,
provided every one of those conditioned parent covers is sound.
This is a pointwise statement and does not require a common donor band. -/
theorem conditioned_cover {P : ℝ→Prop} {parent w t : Bnd} {rw rt r : ℝ}
    {first last : Int} (hw : Encl w rw) (ht : Encl t rt)
    (hwp : 0<w.1) (htp : 0<t.1) (hp : Encl parent r)
    (hk : ∃ k : Int, first≤k ∧ k≤last ∧ 0≤cut k ∧
      (cut k:ℝ)≤r*rt/rw ∧ r*rt/rw≤(cut (k+1):ℝ))
    (hall : ∀ k : Int, first≤k → k≤last → Encl (conditionRatio parent w t k) r → P r) :
    P r := by
  obtain ⟨k,hf,hl,h0,hkl,hkh⟩ := hk
  exact hall k hf hl (conditioned_ratio_sound hw ht hwp htp hp h0 hkl hkh)

#print axioms conditioned_ratio_sound
#print axioms conditioned_cover
end Berstein.HazelConditionedRatio19
