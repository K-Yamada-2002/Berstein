import R46Cases
import OutwardRooted
import W13RootData

namespace Berstein.R46Guard
open HallRay.ContinuedFraction Berstein.GuardTree Berstein.GuardCases Berstein.OutwardGuard
set_option maxHeartbeats 1200000

theorem ne : ∀ b ∈ profile.bans, b ≠ [] := by simp [profile]

theorem near_cases (k : Int) (hn : -32 ≤ k) (hp : k ≤ 32) (hz : k ≠ 0) :
    ∃ enc, checked profile 32 (some k) enc = true := by
  by_cases h1 : k = (-32 : Int)
  · subst k; exact ⟨tree_m32,case_m32⟩
  by_cases h2 : k = (-31 : Int)
  · subst k; exact ⟨tree_m31,case_m31⟩
  by_cases h3 : k = (-30 : Int)
  · subst k; exact ⟨tree_m30,case_m30⟩
  by_cases h4 : k = (-29 : Int)
  · subst k; exact ⟨tree_m29,case_m29⟩
  by_cases h5 : k = (-28 : Int)
  · subst k; exact ⟨tree_m28,case_m28⟩
  by_cases h6 : k = (-27 : Int)
  · subst k; exact ⟨tree_m27,case_m27⟩
  by_cases h7 : k = (-26 : Int)
  · subst k; exact ⟨tree_m26,case_m26⟩
  by_cases h8 : k = (-25 : Int)
  · subst k; exact ⟨tree_m25,case_m25⟩
  by_cases h9 : k = (-24 : Int)
  · subst k; exact ⟨tree_m24,case_m24⟩
  by_cases h10 : k = (-23 : Int)
  · subst k; exact ⟨tree_m23,case_m23⟩
  by_cases h11 : k = (-22 : Int)
  · subst k; exact ⟨tree_m22,case_m22⟩
  by_cases h12 : k = (-21 : Int)
  · subst k; exact ⟨tree_m21,case_m21⟩
  by_cases h13 : k = (-20 : Int)
  · subst k; exact ⟨tree_m20,case_m20⟩
  by_cases h14 : k = (-19 : Int)
  · subst k; exact ⟨tree_m19,case_m19⟩
  by_cases h15 : k = (-18 : Int)
  · subst k; exact ⟨tree_m18,case_m18⟩
  by_cases h16 : k = (-17 : Int)
  · subst k; exact ⟨tree_m17,case_m17⟩
  by_cases h17 : k = (-16 : Int)
  · subst k; exact ⟨tree_m16,case_m16⟩
  by_cases h18 : k = (-15 : Int)
  · subst k; exact ⟨tree_m15,case_m15⟩
  by_cases h19 : k = (-14 : Int)
  · subst k; exact ⟨tree_m14,case_m14⟩
  by_cases h20 : k = (-13 : Int)
  · subst k; exact ⟨tree_m13,case_m13⟩
  by_cases h21 : k = (-12 : Int)
  · subst k; exact ⟨tree_m12,case_m12⟩
  by_cases h22 : k = (-11 : Int)
  · subst k; exact ⟨tree_m11,case_m11⟩
  by_cases h23 : k = (-10 : Int)
  · subst k; exact ⟨tree_m10,case_m10⟩
  by_cases h24 : k = (-9 : Int)
  · subst k; exact ⟨tree_m9,case_m9⟩
  by_cases h25 : k = (-8 : Int)
  · subst k; exact ⟨tree_m8,case_m8⟩
  by_cases h26 : k = (-7 : Int)
  · subst k; exact ⟨tree_m7,case_m7⟩
  by_cases h27 : k = (-6 : Int)
  · subst k; exact ⟨tree_m6,case_m6⟩
  by_cases h28 : k = (-5 : Int)
  · subst k; exact ⟨tree_m5,case_m5⟩
  by_cases h29 : k = (-4 : Int)
  · subst k; exact ⟨tree_m4,case_m4⟩
  by_cases h30 : k = (-3 : Int)
  · subst k; exact ⟨tree_m3,case_m3⟩
  by_cases h31 : k = (-2 : Int)
  · subst k; exact ⟨tree_m2,case_m2⟩
  by_cases h32 : k = (-1 : Int)
  · subst k; exact ⟨tree_m1,case_m1⟩
  by_cases h34 : k = (1 : Int)
  · subst k; exact ⟨tree_p1,case_p1⟩
  by_cases h35 : k = (2 : Int)
  · subst k; exact ⟨tree_p2,case_p2⟩
  by_cases h36 : k = (3 : Int)
  · subst k; exact ⟨tree_p3,case_p3⟩
  by_cases h37 : k = (4 : Int)
  · subst k; exact ⟨tree_p4,case_p4⟩
  by_cases h38 : k = (5 : Int)
  · subst k; exact ⟨tree_p5,case_p5⟩
  by_cases h39 : k = (6 : Int)
  · subst k; exact ⟨tree_p6,case_p6⟩
  by_cases h40 : k = (7 : Int)
  · subst k; exact ⟨tree_p7,case_p7⟩
  by_cases h41 : k = (8 : Int)
  · subst k; exact ⟨tree_p8,case_p8⟩
  by_cases h42 : k = (9 : Int)
  · subst k; exact ⟨tree_p9,case_p9⟩
  by_cases h43 : k = (10 : Int)
  · subst k; exact ⟨tree_p10,case_p10⟩
  by_cases h44 : k = (11 : Int)
  · subst k; exact ⟨tree_p11,case_p11⟩
  by_cases h45 : k = (12 : Int)
  · subst k; exact ⟨tree_p12,case_p12⟩
  by_cases h46 : k = (13 : Int)
  · subst k; exact ⟨tree_p13,case_p13⟩
  by_cases h47 : k = (14 : Int)
  · subst k; exact ⟨tree_p14,case_p14⟩
  by_cases h48 : k = (15 : Int)
  · subst k; exact ⟨tree_p15,case_p15⟩
  by_cases h49 : k = (16 : Int)
  · subst k; exact ⟨tree_p16,case_p16⟩
  by_cases h50 : k = (17 : Int)
  · subst k; exact ⟨tree_p17,case_p17⟩
  by_cases h51 : k = (18 : Int)
  · subst k; exact ⟨tree_p18,case_p18⟩
  by_cases h52 : k = (19 : Int)
  · subst k; exact ⟨tree_p19,case_p19⟩
  by_cases h53 : k = (20 : Int)
  · subst k; exact ⟨tree_p20,case_p20⟩
  by_cases h54 : k = (21 : Int)
  · subst k; exact ⟨tree_p21,case_p21⟩
  by_cases h55 : k = (22 : Int)
  · subst k; exact ⟨tree_p22,case_p22⟩
  by_cases h56 : k = (23 : Int)
  · subst k; exact ⟨tree_p23,case_p23⟩
  by_cases h57 : k = (24 : Int)
  · subst k; exact ⟨tree_p24,case_p24⟩
  by_cases h58 : k = (25 : Int)
  · subst k; exact ⟨tree_p25,case_p25⟩
  by_cases h59 : k = (26 : Int)
  · subst k; exact ⟨tree_p26,case_p26⟩
  by_cases h60 : k = (27 : Int)
  · subst k; exact ⟨tree_p27,case_p27⟩
  by_cases h61 : k = (28 : Int)
  · subst k; exact ⟨tree_p28,case_p28⟩
  by_cases h62 : k = (29 : Int)
  · subst k; exact ⟨tree_p29,case_p29⟩
  by_cases h63 : k = (30 : Int)
  · subst k; exact ⟨tree_p30,case_p30⟩
  by_cases h64 : k = (31 : Int)
  · subst k; exact ⟨tree_p31,case_p31⟩
  by_cases h65 : k = (32 : Int)
  · subst k; exact ⟨tree_p32,case_p32⟩
  omega

theorem noncentral (s : ℤ → PartialQuotient)
    (hs : ∀ z, (s z).val ≤ 3) (fixed : ∀ z d, rootAt profile z = some d → (s z).val = d)
    (bans : ArmWindows profile (fun z => (s z).val)) (k : ℤ) (hk : k ≠ 0) :
    ((s k).val : ℝ) + value 0 (outwardLeft s k) + value 0 (outwardRight s k) ≤
      (profile.cap : ℝ) := by
  by_cases hc : (s k).val = 3
  · rw [hc]
    change (3 : ℝ) + value 0 (outwardLeft s k) + value 0 (outwardRight s k) ≤ _
    by_cases H : k < -32
    · apply checked_sound (reversed profile) 32 none _ case_minusBulk _
        _ (fun _ => hs _) (fun _ => hs _)
      intro i hi j hj
      change hasBan _ (wordOf (pref (outwardLeft s k) i) (pref (outwardRight s k) j)) = false
      rw [wordOf_stream s k i j hc]
      apply (noBan_iff _ _).2
      apply avoids_window
      intro z b _ hz hb
      exact bans.1 z b hb (by omega)
    by_cases H' : 32 < k
    · apply checked_sound profile 32 none _ case_plusBulk _
        _ (fun _ => hs _) (fun _ => hs _)
      intro i hi j hj
      change hasBan profile (wordOf (pref (outwardLeft s k) i) (pref (outwardRight s k) j)) = false
      rw [wordOf_stream s k i j hc]
      apply (noBan_iff _ _).2
      apply avoids_window
      intro z b hz _ hb
      exact bans.2 z b hb (by omega)
    · obtain ⟨enc,ok⟩ := near_cases k (by omega) (by omega) hk
      apply checked_sound profile 32 (some k) enc ok _
        _ (fun _ => hs _) (fun _ => hs _)
      intro i _ j _
      apply reject_of_window _ (fun z => (s z).val) _ _ _ _ fixed bans
      rw [length_word,prefix_length]
      exact wordOf_stream s k i j hc
  · have h₂ : (s k).val ≤ 2 := by have := hs k; omega
    have h₂R : ((s k).val : ℝ) ≤ 2 := by exact_mod_cast h₂
    have L := (Berstein.UnrestrictedTail.ternaryTail_mem (outwardLeft s k) (fun _ => hs _)).2
    have R := (Berstein.UnrestrictedTail.ternaryTail_mem (outwardRight s k) (fun _ => hs _)).2
    norm_num [profile]
    linarith

theorem overlaps_w13 : (profile.cap : ℝ) < Berstein.W13RootData.span.hi := by
  norm_num [profile,Berstein.W13RootData.span]

#print axioms near_cases
#print axioms noncentral
#print axioms overlaps_w13
end Berstein.R46Guard
