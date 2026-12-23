import AdaptiveBudSumRealization
import AdaptiveBudGuardCases
import AdaptiveBudGuardRooted
import PerronClassical

namespace Berstein.AdaptiveBudTraceCheck
open HallRay.ContinuedFraction Berstein.AdaptiveBudPacket Berstein.AdaptiveBudCoverTree
open Berstein.GuardTree Berstein.GuardCases Berstein.Splice20 Berstein.Pad20
open Berstein.PrefixPath

theorem stream_avoids_for (p : Profile) (hbans : p.bans = AdaptiveBudPacket.bans)
    (u : Nat → PartialQuotient)
    (h : ∀ k b, b ∈ AdaptiveBudPacket.bans →
      ((List.range b.length).map (fun j => (u (k+j)).val)) ≠ b) (n : Nat) :
    Avoids p ((pref u n).map Subtype.val) := by
  intro i hi b hb he
  have hl := congrArg List.length he
  simp [pref] at hl
  have hn : b.length ≤ n-i := by omega
  apply h i b (by rwa [← hbans])
  rw [← he]
  apply List.ext_getElem
  · simp [pref,hn]
  · intro j hj hk
    simp only [List.getElem_map, List.getElem_range, List.getElem_take, List.getElem_drop, pref]

theorem spectra_of_entry {rows : Array (List (Nat × Nat))} {certs : Array (CoverTree TraceDonor)}
    (hc : checkAll rows certs = true) (n : Node) (w : PairWords) (p : Profile)
    (hn : Admissible rows n) (hInv : PairInv rows n w)
    (hLegal : legal 0 w.left (canonicalRow rows n.id).i = true ∧
      legal 0 w.right (canonicalRow rows n.id).j = true)
    (hleft : w.left = p.leftRoot) (hright : w.right = p.rightRoot)
    (hbans : p.bans = AdaptiveBudPacket.bans)
    (ne : ∀ b ∈ p.bans, b ≠ []) (rev : ∀ b ∈ p.bans, b.reverse ∈ p.bans)
    (long : Bool) (seamLaw : ∀ u v, Avoids p u → Avoids p v → Avoids p (seam long u v))
    (hcap : (18/5 : ℚ) ≤ p.cap)
    (hr : ∀ k : Int, k ≠ 0 → ∃ enc, Berstein.GuardCases.replay p (regionalCase k) enc = true)
    {t : ℝ} (hy : physicalHeight rows n w = t) (ht : (p.cap : ℝ) ≤ t) :
    t ∈ Berstein.markovSpectrum ∩ Berstein.Perron.classicalSpectrum := by
  obtain ⟨u,v,hu,hv,au,av,lu,lv,he⟩ := sum_realized_from_entry hc n w hn hInv hLegal hy
  let s := rooted u v
  have hs := root_ternary u v hu hv
  have hf : ∀ z d, rootAt p z = some d → (s z).val = d := by
    apply root_fixed p u v
    · simpa [hleft,pref,List.map_map,Function.comp_def] using lu
    · simpa [hright,pref,List.map_map,Function.comp_def] using lv
  have ha : ArmAvoidance p (fun z => (s z).val) :=
    root_avoids p u v ne rev (stream_avoids_for p hbans u au) (stream_avoids_for p hbans v av)
  have he' : (3:ℝ) + value 0 (outwardLeft s 0) + value 0 (outwardRight s 0) = t := by
    simpa only [s,root_left,root_right] using he
  have hc' : (((18/5 : ℚ) : ℝ)) ≤ (p.cap : ℝ) := by exact_mod_cast hcap
  push_cast at hc'
  constructor
  · exact markov_of_rooted p s hs hf ha hcap hr t ht he'
  · apply Berstein.Perron.perron_gt_two_subset_classical (by linarith : 2<t)
    exact perron_of_rooted p s hs hf ha long ne rev seamLaw hcap hr t he' ht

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
    root_avoids BudGuard.profile u v BudGuard.ne BudGuard.rev (stream_avoids_for BudGuard.profile rfl u au) (stream_avoids_for BudGuard.profile rfl v av)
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

#print axioms spectra_of_entry
#print axioms bud_interval_spectra
end Berstein.AdaptiveBudTraceCheck
