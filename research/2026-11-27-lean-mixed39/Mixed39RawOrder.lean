import Mixed39RawCore

namespace Berstein.Mixed39.Raw
open HallRay.ContinuedFraction

theorem value_nonneg (a : Label) : 0 ≤ actual a :=
  (value_zero_mem_Icc (samples a.digits)).1

theorem physically_ordered (w : Word) (odd : Bool) {a b : Label}
    (ha : (code a).mem (actual a)) (hb : (code b).mem (actual b))
    (hp : (-1 : ℝ)^w.length = if odd then -1 else 1)
    (hsep : if odd then (code b).hi < (code a).lo else (code a).hi < (code b).lo) :
    tailMap w (actual a) < tailMap w (actual b) := by
  apply sub_neg.mp
  rw [Normalization.tailMap_sub w (value_nonneg a) (value_nonneg b), hp]
  have hc : (0 : ℝ) < (mobiusCoeffs w).C := by exact_mod_cast mobius_C_pos w
  have ha0 := value_nonneg a
  have hb0 := value_nonneg b
  apply div_neg_of_neg_of_pos _ (by positivity)
  cases odd
  · simp only [Bool.false_eq_true, if_false, one_mul] at hsep ⊢
    have hh : ((code a).hi : ℝ) < (code b).lo := by exact_mod_cast hsep
    exact sub_neg.mpr (ha.2.trans_lt (hh.trans_le hb.1))
  · simp only [if_true, neg_mul, one_mul] at hsep ⊢
    have hh : ((code b).hi : ℝ) < (code a).lo := by exact_mod_cast hsep
    exact neg_neg_of_pos (sub_pos.mpr (hb.2.trans_lt (hh.trans_le ha.1)))

theorem transported_endpoint (w : Word) {a : Label} {v : List Nat} {p : Array Nat}
    (h : checkTransport a.digits v p = true) :
    tailMap w (actual a) = tailMap (w++asWord v) (value 0 (attach [] p)) := by
  rw [label_transport _ _ _ h, tailMap_append]

#print axioms physically_ordered
#print axioms transported_endpoint
end Berstein.Mixed39.Raw
