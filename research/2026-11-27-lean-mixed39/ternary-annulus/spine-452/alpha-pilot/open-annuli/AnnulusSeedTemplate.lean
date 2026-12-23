import AnnulusFamilySpectra
import AnnulusScaleChainGate

namespace Berstein.RightAnnulus
open HallRay.ContinuedFraction Berstein.GuardTree Berstein.GuardCases
open Berstein.RightAnnulusWindow Berstein.ProtectedRightGuard

theorem repeatWord_get (P : Word) (n i : Nat) (hi : i < (repeatWord P n).length) :
    (repeatWord P n)[i] = P[i%P.length]'(by
      apply Nat.mod_lt
      by_contra! h
      rw [repeatWord_length, Nat.eq_zero_of_le_zero h, Nat.mul_zero] at hi
      omega) := by
  induction n generalizing i with
  | zero => simp [repeatWord] at hi
  | succ n ih =>
    by_cases h : i < P.length
    · simp only [repeatWord, List.getElem_append_left h,Nat.mod_eq_of_lt h]
    · have j : i-P.length < (repeatWord P n).length := by
        rw [repeatWord,List.length_append] at hi;omega
      simp only [repeatWord,List.getElem_append_right (by omega : P.length ≤ i)]
      rw [ih _ j]
      have e : i-P.length+P.length = i := by omega
      have a := congrArg (· % P.length) e
      rw [Nat.add_mod_right] at a
      apply Option.some.inj
      rw [← List.getElem?_eq_getElem,← List.getElem?_eq_getElem,a]

theorem arm_word_eq (T : Template) (r : Bool) (n : Nat)
    (hh : (if r then T.rHead else T.lHead).length = 15) (hp : T.period.length = 12) :
    T.w r n = (if r then T.rHead else T.lHead) ++ repeatWord T.period n ++ T.post r := by
  apply List.ext_getElem
  · rw [List.length_append,List.length_append,repeatWord_length,hp,hh]
    simp only [Template.w,prefix_length,Template.len]
    omega
  · intro i hi hj
    have hI : i < T.len r n := by simpa only [Template.w,prefix_length] using hi
    simp only [Template.w,pref,List.getElem_map,List.getElem_range]
    by_cases l : i < 15
    · rw [List.getElem_append_left (by rw [List.length_append,hh]; omega),
          List.getElem_append_left (by rw [hh]; exact l)]
      have h : (i : Int) < 15 := by omega
      simp only [arm,tag,if_pos h,Int.toNat_natCast,if_true,
        headRead,Template.base,Streams.head,readWord]
      cases r <;> simp_all only [Bool.false_eq_true,if_false,if_true,readWord]
      · have a : T.lHead.length = 15 := by simpa using hh
        rw [List.getElem?_eq_getElem (show i < T.lHead.length by omega),Option.getD_some]
      · have a : T.rHead.length = 15 := by simpa using hh
        rw [List.getElem?_eq_getElem (show i < T.rHead.length by omega),Option.getD_some]
    · have nL : ¬(i : Int) < 15 := by omega
      by_cases k : i < 15+12*n
      · rw [List.getElem_append_left (by rw [List.length_append,repeatWord_length,hh,hp];omega),
            List.getElem_append_right (by rw [hh];omega), repeatWord_get]
        have j : (i : Int) < 15+12*(n : Int) := by omega
        have e : (((i : Int)-15)%12).toNat = (i-15)%12 := by omega
        have exp : (i-(if r then T.rHead else T.lHead).length)%T.period.length = (i-15)%12 := by rw [hh,hp]
        simp only [arm,tag,if_neg nL,if_pos j,one_ne_zero,if_false,if_true,
          e,exp,Template.base,readWord]
        rw [List.getElem?_eq_getElem (show (i-15)%12 < T.period.length by rw [hp];omega),Option.getD_some]
      · rw [List.getElem_append_right (by rw [List.length_append,repeatWord_length,hh,hp];omega)]
        have j : ¬ (i : Int) < 15+12*(n : Int) := by omega
        have e : ((i : Int)-15-12*(n : Int)).toNat = i-(15+12*n) := by omega
        simp only [List.length_append,hh,repeatWord_length,hp]
        have tailI : i-(15+12*n) < (T.post r).length := by unfold Template.len at hI; omega
        simp only [arm,tag,if_neg nL,if_neg j,
          show (2 : Int) ≠ 0 by decide,show (2 : Int) ≠ 1 by decide, if_false,e]
        cases r <;> simp_all only [Template.base,Template.post,Streams.rest,readWord,Bool.false_eq_true,if_false,if_true]
        · rw [List.getElem?_eq_getElem tailI,Option.getD_some]
          simp [Nat.mul_comm]
        · rw [List.getElem?_eq_getElem tailI,Option.getD_some]
          simp [Nat.mul_comm]

def SeedPair.template (s : SeedPair) : Template :=
  ⟨s.left.head,s.right.head,period,s.left.post,s.right.post⟩

theorem seed_template (I : Berstein.GraphCertificate.Input) (D : Berstein.SemanticAtlas.Atlas)
    (s : SeedPair) (h : checkHeightSeed I D s = true) (n : Nat) :
    s.template.w false n = s.left.word n ∧ s.template.w true n = s.right.word n := by
  simp only [checkHeightSeed,Bool.and_eq_true,beq_iff_eq] at h
  have hl : s.left.head.length = 15 := h.1.1.1 ▸ (by decide +kernel)
  have hr : s.right.head.length = 15 := h.1.1.2 ▸ (by decide +kernel)
  have PL : period.length = 12 := by decide +kernel
  exact ⟨arm_word_eq s.template false n hl PL,arm_word_eq s.template true n hr PL⟩

#print axioms seed_template
end Berstein.RightAnnulus
