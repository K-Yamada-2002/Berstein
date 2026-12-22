import AdaptiveBudSumRealization
import AdaptiveBudGuardCases
import AdaptiveBudGuardRooted
import PerronClassical

namespace Berstein.AdaptiveBudTraceCheck
open HallRay.ContinuedFraction Berstein.AdaptiveBudPacket Berstein.AdaptiveBudCoverTree
open Berstein.GuardTree Berstein.GuardCases Berstein.Splice20 Berstein.Pad20
open Berstein.PrefixPath

theorem stream_avoids (u : Nat → PartialQuotient)
    (h : ∀ k b, b ∈ AdaptiveBudPacket.bans →
      ((List.range b.length).map (fun j => (u (k+j)).val)) ≠ b) (n : Nat) :
    Avoids BudGuard.profile ((pref u n).map Subtype.val) := by
  intro i hi b hb he
  have hl := congrArg List.length he
  simp [pref] at hl
  have hn : b.length ≤ n-i := by omega
  apply h i b hb
  rw [← he]
  apply List.ext_getElem
  · simp [pref,hn]
  · intro j hj hk
    simp only [List.getElem_map, List.getElem_range, List.getElem_take, List.getElem_drop, pref]

theorem bud_interval_spectra {rows : Array (List (Nat × Nat))} {certs : Array (CoverTree TraceDonor)}
    (hc : checkAll rows certs = true) (hroot : rootRowCheck rows = true)
    {t : ℝ} (h1 : 4377195833024/10^12 ≤ t) (h2 : t ≤ 437739/100000) :
    t ∈ Berstein.markovSpectrum ∩ Berstein.Perron.classicalSpectrum := by
  have h1' : (4377195833022159576/1000000000000000000 : ℝ) ≤ t := by linarith
  obtain ⟨u,v,hu,hv,au,av,lu,lv,ht⟩ := bud_sum_realized hc hroot h1' h2
  let s := rooted u v
  have hs := root_ternary u v hu hv
  have hf : ∀ z d, rootAt BudGuard.profile z = some d → (s z).val = d := by
    apply root_fixed BudGuard.profile u v
    · simpa [BudGuard.profile,pref,List.map_map,Function.comp_def] using lu
    · simpa [BudGuard.profile,pref,List.map_map,Function.comp_def] using lv
  have ha : ArmAvoidance BudGuard.profile (fun z => (s z).val) :=
    root_avoids BudGuard.profile u v BudGuard.ne BudGuard.rev (stream_avoids u au) (stream_avoids v av)
  have hr : ∀ k : Int, k ≠ 0 → ∃ enc, Berstein.GuardCases.replay BudGuard.profile (regionalCase k) enc = true :=
    receipts_of_totalReplay _ _ BudGuard.guard_accept
  have hcap : (18/5 : ℚ) ≤ BudGuard.profile.cap := by decide +kernel
  have ht' : (BudGuard.profile.cap : ℝ) ≤ t := by
    simpa [BudGuard.profile] using h1
  have he : (3:ℝ) + value 0 (outwardLeft s 0) + value 0 (outwardRight s 0) = t := by
    simpa only [s,root_left,root_right] using ht
  constructor
  · exact markov_of_rooted BudGuard.profile s hs hf ha hcap hr t ht' he
  · apply Berstein.Perron.perron_gt_two_subset_classical (by linarith : 2<t)
    exact perron_of_rooted BudGuard.profile s hs hf ha false BudGuard.ne BudGuard.rev BudGuard.seamLaw hcap hr t he ht'

#print axioms bud_interval_spectra
end Berstein.AdaptiveBudTraceCheck
