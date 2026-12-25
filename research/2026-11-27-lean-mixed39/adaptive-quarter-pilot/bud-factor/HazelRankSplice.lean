import HazelRankSpliceSafe
import PerronClassical

namespace Berstein.RankSplice34
open HallRay.ContinuedFraction Berstein.GuardCases Berstein.GuardTree
open Berstein.Splice20 Berstein.PrefixPath Berstein.HazelRankGuard34
open Berstein.HazelRankMarkov Berstein.HazelPeriodPilot
open Filter
set_option maxRecDepth 50000
set_option maxHeartbeats 8000000

/-- Transfer a radius-34 near-mark receipt to the actual totalized
one-sided tails using their finite matching prefixes. -/
theorem near_height_from_match {m : Manifest} (hguard : allGuards m = true)
    (reflected : Bool) (s : Int → PartialQuotient)
    (_hs : ∀ z, (s z).val≤3)
    (hf : ∀ z d, rootAt (if reflected then leftProfile else rightProfile) z = some d → (s z).val=d)
    (hb : ArmAvoidance (if reflected then leftProfile else rightProfile) (fun z => (s z).val))
    (hn : NoPositivePeriod (fun z => (s z).val)) {k : Int} (hk : 0<k) (hk34 : k≤34)
    (h3 : (s k).val=3)
    (a b : Nat → PartialQuotient) (ha : ∀ i, (a i).val≤3) (hb' : ∀ i, (b i).val≤3)
    (hL : pref a 34 = pref (outwardLeft s k) 34)
    (hR : pref b 34 = pref (outwardRight s k) 34) :
    (3:ℝ)+value 0 a+value 0 b ≤ (cap:ℝ) := by
  let p := if reflected then leftProfile else rightProfile
  have hcap : p.cap=cap := by cases reflected <;> rfl
  obtain ⟨enc,hrec⟩ := receipt_positive hguard reflected k hk
  simp only [hk34,if_true] at hrec
  have H := replay34_sound p (some k) enc hrec a b ha hb'
    (fun i hi j hj => by
      rw [matching_pref _ _ 34 i hi hL,matching_pref _ _ 34 j hj hR]
      exact near_outward_legal p s k hk i j h3 hf hb hn)
  simpa [hcap] using H

/-- Every sufficiently late unmarked center with digit 3 has totalized
backward/forward height at most the oriented guard ceiling. -/
theorem unmarked_height_bound {m : Manifest} (hguard : allGuards m = true)
    (u v : Nat → PartialQuotient)
    (hu : ∀ k, (u k).val≤3) (hv : ∀ k, (v k).val≤3)
    (huBan : ∀ k b, b ∈ Berstein.HazelChart.bans → ((List.range b.length).map (fun j => (u (k+j)).val)) ≠ b)
    (hvBan : ∀ k b, b ∈ Berstein.HazelChart.bans → ((List.range b.length).map (fun j => (v (k+j)).val)) ≠ b)
    (huRoot : (List.range 6).map (fun k => (u k).val) = [1,1,1,1,1,1])
    (hvRoot : (List.range 4).map (fun k => (v k).val) = [1,2,3,1])
    (huPeriod : ∀ k, (List.range 20).map (fun j => (u (k+j)).val) ≠ cycleWord 0 20)
    (hvPeriod : ∀ k, (List.range 20).map (fun j => (v (k+j)).val) ≠ cycleWord 0 20)
    {n : Nat} (hn : start 34+34≤n) (hnot : ∀ k, n≠mark k)
    (h3 : (spliceDigits (scheme:=padding) u v n).val=3) :
    let mixed := spliceDigits (scheme:=padding) u v
    (3:ℝ)+value 0 (backward mixed n)+value 0 (forward mixed n) ≤ (cap:ℝ) := by
  let mixed := spliceDigits (scheme:=padding) u v
  have hs : ∀ i, (mixed i).val≤3 := fun i => spliceDigits_le u v i hu hv
  have hB : rightProfile.bans = Berstein.HazelChart.bans := by decide +kernel
  have hB' : leftProfile.bans = Berstein.HazelChart.bans := hB
  have hUR (n : Nat) := Berstein.HazelComplete.stream_avoids_for rightProfile hB u huBan n
  have hVR (n : Nat) := Berstein.HazelComplete.stream_avoids_for rightProfile hB v hvBan n
  have hUL (n : Nat) := Berstein.HazelComplete.stream_avoids_for leftProfile hB' u huBan n
  have hVL (n : Nat) := Berstein.HazelComplete.stream_avoids_for leftProfile hB' v hvBan n
  have hbR := root_avoids rightProfile u v Berstein.HazelPad.ne Berstein.HazelPad.rev hUR hVR
  have hbL := root_avoids leftProfile v u Berstein.HazelPad.ne Berstein.HazelPad.rev hVL hUL
  have hfR := root_fixed rightProfile u v
    (by simpa [rightProfile,pref,List.map_map,Function.comp_def] using huRoot)
    (by simpa [rightProfile,pref,List.map_map,Function.comp_def] using hvRoot)
  have hfL := root_fixed leftProfile v u
    (by simpa [leftProfile,pref,List.map_map,Function.comp_def] using hvRoot)
    (by simpa [leftProfile,pref,List.map_map,Function.comp_def] using huRoot)
  have hPosR := rooted_positive_no_period u v hvPeriod
  have hPosL := rooted_positive_no_period v u huPeriod
  change (3:ℝ)+value 0 (backward mixed n)+value 0 (forward mixed n) ≤ (cap:ℝ)
  by_cases hm : ∃ k, n≤mark k+34 ∧ mark k≤n+34
  · obtain ⟨k,h1,h2⟩ := hm
    rcases splice_matches_near_mark (scheme:=padding) u v n 34 k hn h1 h2 with
      H | ⟨j,hj,H⟩ | ⟨j,hj,H⟩
    · exact False.elim (hnot k H.1)
    · -- Left arm: use the reflected rooted profile and exchange the
      -- two actual totalized tails, so the no-period condition is outward.
      let z : Int := (j:Int)+1
      obtain ⟨hcenter,hL,hR⟩ := H
      have hroot : rooted v u 0=pq 3 := root_center v u
      have h3' : (rooted v u z).val=3 := by
        rw [hcenter] at h3
        have hz0 : z≠0 := by dsimp [z]; omega
        have hzneg : ¬z<0 := by dsimp [z]; omega
        unfold rooted
        rw [if_neg hz0,if_neg hzneg,show (z-1).toNat=j by dsimp [z]; omega]
        exact h3
      have heL : toward u v j = outwardLeft (rooted v u) z := by
        simpa [z,root_left,root_right] using stream_toward_right (rooted v u) hroot j
      have heR : (fun l => u (j+1+l)) = outwardRight (rooted v u) z := by
        simpa [z,root_right] using stream_right_far (rooted v u) j
      rw [heL] at hR
      rw [heR] at hL
      have H' := near_height_from_match hguard true (rooted v u) (root_ternary v u hv hu)
        hfL hbL hPosL (by dsimp [z]; omega) (by dsimp [z]; omega) h3'
        (forward mixed n) (backward mixed n) (fun _=>hs _) (fun _=>hs _) hR hL
      linarith
    · let z : Int := (j:Int)+1
      obtain ⟨hcenter,hL,hR⟩ := H
      have hroot : rooted u v 0=pq 3 := root_center u v
      have h3' : (rooted u v z).val=3 := by
        rw [hcenter] at h3
        have hz0 : z≠0 := by dsimp [z]; omega
        have hzneg : ¬z<0 := by dsimp [z]; omega
        unfold rooted
        rw [if_neg hz0,if_neg hzneg,show (z-1).toNat=j by dsimp [z]; omega]
        exact h3
      have heL : toward v u j = outwardLeft (rooted u v) z := by
        simpa [z,root_left,root_right] using stream_toward_right (rooted u v) hroot j
      have heR : (fun l => v (j+1+l)) = outwardRight (rooted u v) z := by
        simpa [z,root_right] using stream_right_far (rooted u v) j
      rw [heL] at hL
      rw [heR] at hR
      exact near_height_from_match hguard false (rooted u v) (root_ternary u v hu hv)
        hfR hbR hPosR (by dsimp [z]; omega) (by dsimp [z]; omega) h3'
        (backward mixed n) (forward mixed n) (fun _=>hs _) (fun _=>hs _) hL hR
  · have h70 : 69≤n := by
      have H : 69≤start 34+34 := by decide
      omega
    have hU (k : Nat) := Berstein.HazelRankPad.stream_extended u huBan huPeriod k
    have hV (k : Nat) := Berstein.HazelRankPad.stream_extended v hvBan hvPeriod k
    have H := legal_away_oriented u v n h70 hm
      (fun k => by simpa [pref,natPrefix,List.map_map,Function.comp_def] using hU k)
      (fun k => by simpa [pref,natPrefix,List.map_map,Function.comp_def] using hV k)
    apply bulk_height_oriented hguard mixed n hs h3
    simpa [mixed,wordOf,natPrefix,pref,List.map_map,Function.comp_def,h3] using H

/-- Analytic endgame with the widened symbolic mark positions. -/
theorem limsup_eq_wide (U : Nat → ℝ) (t lo hi : ℝ)
    (hlo : ∀ n, lo≤U n) (hhi : ∀ n, U n≤hi)
    (upperBound : ∀ ε>0, ∃ n₀, ∀ n≥n₀, U n≤t+ε)
    (marks : ∀ ε>0, ∃ k₀, ∀ k≥k₀, t-ε≤U (mark k)) :
    Filter.limsup U atTop = t := by
  have hbounded : atTop.IsBoundedUnder (·≤·) U :=
    ⟨hi,by rw [Filter.eventually_map]; exact Filter.Eventually.of_forall hhi⟩
  have hcobounded : atTop.IsCoboundedUnder (·≤·) U :=
    Filter.IsBoundedUnder.isCoboundedUnder_le ⟨lo,by rw [Filter.eventually_map]; exact Filter.Eventually.of_forall hlo⟩
  apply le_antisymm
  · refine (Filter.limsup_le_iff' hcobounded hbounded).2 ?_
    intro y hy
    obtain ⟨n,hn⟩ := upperBound (y-t) (by linarith)
    exact Filter.eventually_atTop.2 ⟨n,fun i hi => by linarith [hn i hi]⟩
  · refine (Filter.le_limsup_iff' hcobounded hbounded).2 ?_
    intro y hy
    obtain ⟨k,hk⟩ := marks (t-y) (by linarith)
    rw [Filter.frequently_atTop]
    intro n
    let j := max n k
    have hjn : n≤j := le_max_left _ _
    have hjk : k≤j := le_max_right _ _
    exact ⟨mark j,hjn.trans (mark_ge j),by linarith [hk j hjk]⟩

theorem ranked_lagrange_of_arms {m : Manifest} (hguard : allGuards m = true)
    (u v : Nat → PartialQuotient)
    (hu : ∀ k, (u k).val≤3) (hv : ∀ k, (v k).val≤3)
    (huBan : ∀ k b, b ∈ Berstein.HazelChart.bans → ((List.range b.length).map (fun j => (u (k+j)).val)) ≠ b)
    (hvBan : ∀ k b, b ∈ Berstein.HazelChart.bans → ((List.range b.length).map (fun j => (v (k+j)).val)) ≠ b)
    (huRoot : (List.range 6).map (fun k => (u k).val) = [1,1,1,1,1,1])
    (hvRoot : (List.range 4).map (fun k => (v k).val) = [1,2,3,1])
    (huPeriod : ∀ k, (List.range 20).map (fun j => (u (k+j)).val) ≠ cycleWord 0 20)
    (hvPeriod : ∀ k, (List.range 20).map (fun j => (v (k+j)).val) ≠ cycleWord 0 20)
    {t : ℝ} (ht : (cap:ℝ)≤t) (hheight : 3+value 0 u+value 0 v=t) :
    t ∈ Berstein.Perron.classicalSpectrum := by
  let mixed := spliceDigits (scheme:=padding) u v
  have hs : ∀ n, (mixed n).val≤3 := fun n => spliceDigits_le u v n hu hv
  have ht2 : 2<t := by
    have H : (2:ℝ)<cap := by norm_num [cap]
    exact H.trans_le ht
  apply Berstein.Perron.perron_gt_two_subset_classical ht2
  refine ⟨mixed,hs,?_⟩
  apply limsup_eq_wide _ t 1 5 (fun n => (oneSidedHeight_bounds mixed hs n).1)
    (fun n => (oneSidedHeight_bounds mixed hs n).2)
  · intro ε hε
    obtain ⟨N,_,hN⟩ := radius_error_small ε hε
    refine ⟨max (mark N) (start 34+34),?_⟩
    intro n hn
    have hnN : N≤n := (mark_ge N).trans ((le_max_left _ _).trans hn)
    by_cases hm : ∃ k, n=mark k
    · obtain ⟨k,rfl⟩ := hm
      have hk : N≤k := mark_strict.le_iff_le.mp ((le_max_left _ _).trans hn)
      have hrad : N≤radius k := by unfold radius; omega
      obtain ⟨a,b,c⟩ := splice_matches_mark (scheme:=padding) u v k N hrad
      have H := (abs_le.mp (oneSidedHeight_cmp mixed (mark k) N u v (pq 3) hnN a b c)).2
      change oneSidedHeight mixed (mark k)-(3+value 0 u+value 0 v) ≤ _ at H
      linarith
    · have hnmark : ∀ k, n≠mark k := fun k h => hm ⟨k,h⟩
      have hcmp := (abs_le.mp (oneSidedHeight_cmp mixed n n
        (backward mixed n) (forward mixed n) (mixed n) le_rfl rfl rfl rfl)).2
      have herr := error_antitone hnN
      by_cases h3 : (mixed n).val=3
      · have H := unmarked_height_bound hguard u v hu hv huBan hvBan huRoot hvRoot huPeriod hvPeriod
          ((le_max_right _ _).trans hn) hnmark h3
        rw [h3] at hcmp
        linarith
      · have h2 : ((mixed n).val:ℝ)≤2 := by exact_mod_cast (show (mixed n).val≤2 by have := hs n; omega)
        have hL := (Berstein.UnrestrictedTail.ternaryTail_mem (backward mixed n) (fun _=>hs _)).2
        have hR := (Berstein.UnrestrictedTail.ternaryTail_mem (forward mixed n) (fun _=>hs _)).2
        have H : (18/5:ℝ)≤cap := by norm_num [cap]
        linarith
  · intro ε hε
    obtain ⟨N,_,hN⟩ := radius_error_small ε hε
    refine ⟨N,?_⟩
    intro k hk
    obtain ⟨a,b,c⟩ := splice_matches_mark (scheme:=padding) u v k N (by unfold radius; omega)
    have H := (abs_le.mp (oneSidedHeight_cmp mixed (mark k) N u v (pq 3)
      (hk.trans (mark_ge k)) a b c)).1
    change -(2/4^(N/2):ℝ) ≤ oneSidedHeight mixed (mark k)-(3+value 0 u+value 0 v) at H
    linarith

#print axioms near_height_from_match
#print axioms unmarked_height_bound
#print axioms ranked_lagrange_of_arms
end Berstein.RankSplice34
