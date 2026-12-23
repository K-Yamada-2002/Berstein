import AnnulusCollarTransfer
import RightFixedSpectra

namespace Berstein.RightAnnulusWindow
open HallRay.ContinuedFraction Berstein.GuardCases Berstein.GuardTree
open Berstein.ProtectedRightGuard Berstein.RightProtectedSplice

structure Template where
  lHead : Word
  rHead : Word
  period : Word
  lPost : Word
  rPost : Word

def readWord (w : Word) (i : Nat) : PartialQuotient := w[i]?.getD two

def Template.post (T : Template) (r : Bool) : Word := if r then T.rPost else T.lPost

def Template.base (T : Template) : Streams :=
  ⟨readWord T.lHead,readWord T.rHead,readWord T.period,readWord T.lPost,readWord T.rPost⟩

def Template.len (T : Template) (r : Bool) (n : Nat) : Nat := 15+12*n+(T.post r).length

def Template.w (T : Template) (r : Bool) (n : Nat) : Word :=
  pref (arm T.base r n) (T.len r n)

def Template.profile (T : Template) (n : Nat) (c : ℚ) : Profile :=
  mkProfile ((T.w false n).map Subtype.val) ((T.w true n).map Subtype.val) c

def Template.live (T : Template) (n : Nat) (u v : Nat → PartialQuotient) : Streams :=
  { T.base with
     leftEnd := fun i => u (15+12*n+i)
     rightEnd := fun i => v (15+12*n+i) }

theorem read_before (T : Template) (r : Bool) (n : Nat) (u v : Nat → PartialQuotient)
    (i : Nat) (hi : i < 15+12*n) :
    arm (T.live n u v) r n i = arm T.base r n i := by
  unfold arm tag
  dsimp only
  have hi' : (i : Int) < 15+12*(n : Int) := by omega
  by_cases h : (i : Int) < 15
  · simp only [if_pos h]
    rfl
  · simp only [if_neg h,if_pos hi']
    rfl

theorem read_after (T : Template) (r : Bool) (n : Nat) (u v : Nat → PartialQuotient)
    (i : Nat) (hi : 15+12*n ≤ i) :
    arm (T.live n u v) r n i = (if r then v else u) i := by
  unfold arm tag
  dsimp only
  have h : ¬(i : Int) < 15 := by omega
  have h' : ¬(i : Int) < 15+12*(n : Int) := by omega
  have e : (15+12*n+((i : Int)-15-12*(n : Int)).toNat)=i := by omega
  cases r <;> simp [h,h',Streams.rest,Template.live,e]

theorem live_fits (T : Template) (r : Bool) (n : Nat) (u v : Nat → PartialQuotient)
    (fit : (pref (if r then v else u) (T.len r n)).map Subtype.val =
        (T.w r n).map Subtype.val) :
    arm (T.live n u v) r n = (if r then v else u) := by
  funext i
  by_cases h : i < 15+12*n
  · rw [read_before T r n u v i h]
    have hi : i < T.len r n := by unfold Template.len; omega
    have E := congrArg (fun w : List Nat => w[i]?) fit
    have et : ((if r then v else u) i).val = (arm T.base r n i).val := by
      simpa only [Template.w,pref,List.getElem?_map,List.getElem?_range hi,
        Option.map_some,Option.some.injEq] using E
    exact Subtype.ext et.symm
  · exact read_after T r n u v i (by omega)

theorem reference_fits (T : Template) (r : Bool) (n : Nat) (hn : 5 ≤ n)
    (u v : Nat → PartialQuotient)
    (fit : (pref (if r then v else u) (T.len r n)).map Subtype.val =
        (T.w r n).map Subtype.val) :
    (pref (arm (T.live n u v) r 5) (T.len r 5)).map Subtype.val =
        (T.w r 5).map Subtype.val := by
  unfold Template.w
  apply congrArg (List.map Subtype.val)
  apply List.map_congr_left
  intro i hi
  change arm (T.live n u v) r (5 : Int) i = arm T.base r (5 : Int) i
  by_cases h : i < 75
  · unfold arm tag
    dsimp only
    have hi' : (i : Int) < 15+12*(5 : Int) := by omega
    by_cases e : (i : Int) < 15
    · simp only [if_pos e]
      rfl
    · simp only [if_neg e,if_pos hi']
      rfl
  · have iLen : i < T.len r 5 := List.mem_range.mp hi
    let j := i+(12*((n : Int)-5)).toNat
    have hj : j < T.len r n := by
      unfold Template.len at iLen ⊢
      dsimp [j]
      omega
    have F := live_fits T r n u v fit
    have E := congrArg (fun w : List Nat => w[j]?) fit
    have M : ((if r then v else u) j).val = (arm T.base r n j).val := by
      simpa only [Template.w,pref,List.getElem?_map,List.getElem?_range hj,
        Option.map_some,Option.some.injEq] using E
    have t₁ := arm_after_shift (T.live n u v) r n (by omega) i (by omega)
    have t₂ := arm_after_shift T.base r n (by omega) i (by omega)
    change arm (T.live n u v) r n j = _ at t₁
    change arm T.base r n j = _ at t₂
    rw [← t₁,← t₂,F]
    exact Subtype.ext M

theorem template_collar_bound (T : Template) (n : Nat) (hn : 5 ≤ n)
    (cap : ℚ) (xs : List (Int × String)) (pass5 : checkAll (T.profile 5 cap) xs = true) :
    CollarBound (T.profile n cap).leftRoot (T.profile n cap).rightRoot cap := by
  let P := T.profile n cap
  let P5 := T.profile 5 cap
  have plen (r : Bool) : ((T.w r n).map Subtype.val).length = T.len r n := by simp [Template.w]
  have refLen (r : Bool) : ((T.w r 5).map Subtype.val).length = T.len r 5 := by simp [Template.w]
  intro u v hu hv ul vr lu lv j hj
  let d := T.live n u v
  have lfit : (pref u (T.len false n)).map Subtype.val = (T.w false n).map Subtype.val := by
    simpa only [Template.profile,mkProfile,plen] using ul
  have rfit : (pref v (T.len true n)).map Subtype.val = (T.w true n).map Subtype.val := by
    simpa only [Template.profile,mkProfile,plen] using vr
  have ulive : arm d false n = u := live_fits T false n u v lfit
  have vlive : arm d true n = v := live_fits T true n u v rfit
  have real : stream d n = rooted u v := by unfold stream; rw [ulive,vlive]
  have fixl : (pref (arm d false 5) P5.leftRoot.length).map Subtype.val = P5.leftRoot := by
    simpa only [P5,Template.profile,mkProfile,refLen] using reference_fits T false n hn u v lfit
  have fixr : (pref (arm d true 5) P5.rightRoot.length).map Subtype.val = P5.rightRoot := by
    simpa only [P5,Template.profile,mkProfile,refLen] using reference_fits T true n hn u v rfit
  have cutL : P.leftRoot.length-4 = P5.leftRoot.length-4+(12*((n : Int)-5)).toNat := by
    simp only [P,P5,Template.profile,mkProfile,plen,refLen,Template.len]
    omega
  have cutR : P.rightRoot.length-4 = P5.rightRoot.length-4+(12*((n : Int)-5)).toNat := by
    simp only [P,P5,Template.profile,mkProfile,plen,refLen,Template.len]
    omega
  have pll : 15 ≤ P5.leftRoot.length-4 := by
    simp only [P5,Template.profile,mkProfile,refLen,Template.len]
    omega
  have prr : 15 ≤ P5.rightRoot.length-4 := by
    simp only [P5,Template.profile,mkProfile,refLen,Template.len]
    omega
  have L : ∀ k, Avoids P (((pref (arm d false n) k).map Subtype.val).drop
      (P5.leftRoot.length-4+(12*((n : Int)-5)).toNat)) := by
    intro k
    rw [ulive,← cutL]
    exact lu k
  have R : ∀ k, Avoids P (((pref (arm d true n) k).map Subtype.val).drop
      (P5.rightRoot.length-4+(12*((n : Int)-5)).toNat)) := by
    intro k
    rw [vlive,← cutR]
    exact lv k
  have l5 := reference_avoids d false n (by omega) _ pll P P5 rfl L
  have r5 := reference_avoids d true n (by omega) _ prr P P5 rfl R
  have t : ∀ i, (stream d n i).val ≤ 3 := by rw [real]; exact rooted_digits u v hu hv
  have b := all_periods_bound d n (by omega) P.leftRoot P.rightRoot P5.leftRoot P5.rightRoot
    (T.post false).length (T.post true).length
    (by simp only [P,Template.profile,mkProfile,plen,Template.len]; omega)
    (by simp only [P,Template.profile,mkProfile,plen,Template.len]; omega)
    (by simp only [P5,Template.profile,mkProfile,refLen,Template.len]; omega)
    (by simp only [P5,Template.profile,mkProfile,refLen,Template.len]; omega)
    cap xs pass5 t (rooted_fixed _ _ _ fixl fixr)
    (from_arm_collars _ _ _ _ _ l5 r5)
    (by rw [real]; exact from_arm_collars _ _ _ _ _ lu lv) j hj
  rw [real] at b
  exact b

#print axioms template_collar_bound
end Berstein.RightAnnulusWindow
