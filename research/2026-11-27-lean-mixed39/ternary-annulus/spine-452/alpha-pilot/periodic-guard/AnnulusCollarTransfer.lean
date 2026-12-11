import AnnulusGuardTransfer

namespace Berstein.RightAnnulusWindow
open HallRay.ContinuedFraction Berstein.GuardCases Berstein.GuardTree
open Berstein.ProtectedRightGuard

theorem tag_after_shift (n q : Int) (hn : 5 ≤ n) (hq : 15 ≤ q) :
    tag n (q+12*(n-5)) = tag 5 q := by
  have L : ¬ q+12*(n-5) < 15 := by omega
  have L5 : ¬q < 15 := by omega
  have mod : (q+12*(n-5)-15)%12 = (q-15)%12 := by
    rw [show q+12*(n-5)-15=(q-15)+(n-5)*12 by ring,Int.add_mul_emod_self_right]
  by_cases R : q < 15+12*(5 : Int)
  · have f : q+12*(n-5)<15+12*n := by omega
    simp only [tag,if_neg L,if_neg L5,if_pos R,if_pos f, mod]
  · have f : ¬q+12*(n-5)<15+12*n := by omega
    simp only [tag,if_neg L,if_neg L5,if_neg R,if_neg f]
    congr 1
    omega

theorem arm_after_shift (d : Streams) (r : Bool) (n : Int) (hn : 5 ≤ n)
    (q : Nat) (hq : 15 ≤ q) :
    arm d r n (q+(12*(n-5)).toNat) = arm d r 5 q := by
  unfold arm
  simp only [Nat.cast_add,Int.toNat_of_nonneg (by omega : 0 ≤ 12*(n-5))]
  rw [tag_after_shift n q hn (by omega)]

theorem drop_prefix_shift (d : Streams) (r : Bool) (n : Int) (hn : 5 ≤ n)
    (q k : Nat) (hq : 15 ≤ q) :
    ((pref (arm d r n) (k+(12*(n-5)).toNat)).map Subtype.val).drop (q+(12*(n-5)).toNat) =
      ((pref (arm d r 5) k).map Subtype.val).drop q := by
  apply List.ext_getElem (by simp; omega)
  intro i hi hj
  simp only [List.getElem_drop,pref,List.getElem_map,List.getElem_range]
  rw [show (q+(12*(n-5)).toNat+i) = (q+i)+(12*(n-5)).toNat by omega]
  rw [arm_after_shift d r n hn _ (by omega)]

/-- The oriented fixed end and every subsequent digit agree with the
reference after shifting the cut by a whole number of periods. -/
theorem reference_avoids (d : Streams) (r : Bool) (n : Int) (hn : 5 ≤ n)
    (q : Nat) (hq : 15 ≤ q) (p p5 : Profile) (same : p.bans = p5.bans)
    (legal : ∀ k, Avoids p (((pref (arm d r n) k).map Subtype.val).drop (q+(12*(n-5)).toNat))) :
    ∀ k, Avoids p5 (((pref (arm d r 5) k).map Subtype.val).drop q) := by
  intro k
  have e := legal (k+(12*(n-5)).toNat)
  rw [drop_prefix_shift d r n hn q k hq] at e
  simpa only [Avoids,same] using e

#print axioms reference_avoids
end Berstein.RightAnnulusWindow
