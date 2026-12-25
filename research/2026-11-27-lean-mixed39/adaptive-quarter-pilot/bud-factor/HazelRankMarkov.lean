import HazelRankGuard34
import HazelRankSum
import HazelComplete

/-! Conditional end-to-end Markov inclusion for the first ranked
extension. Concrete ordinary and ranked cover acceptance, exact
reach checks and radius-34 guard receipts are explicit premises.
The Lagrange splice is deliberately not inferred from Markov. -/
namespace Berstein.HazelRankMarkov
open Berstein Berstein.HazelRankPilot Berstein.HazelRankGuard34
open Berstein.HazelGuardSpan (Entry)
open Berstein.HazelEntryGeometry Berstein.HazelComplete
open Berstein.AdaptiveHazelTraceCheck Berstein.AdaptiveHazelPacket
open Berstein.AdaptiveBudCoverTree Berstein.HazelPeriodPilot
open Berstein.PrefixPath Berstein.GuardCases Berstein.GuardTree
open HallRay.ContinuedFraction

set_option maxRecDepth 50000
set_option maxHeartbeats 8000000

theorem rooted_positive_no_period (u v : Nat → PartialQuotient)
    (hv : ∀ k, (List.range 20).map (fun j => (v (k+j)).val) ≠ cycleWord 0 20) :
    NoPositivePeriod (fun z => (rooted u v z).val) := by
  intro j hj
  let k := (j-1).toNat
  have he : window (fun z => (rooted u v z).val) j 20 =
      (List.range 20).map (fun l => (v (k+l)).val) := by
    apply List.ext_getElem
    · simp [window]
    · intro i hi h2
      simp only [window,List.getElem_ofFn,List.getElem_map,List.getElem_range]
      unfold rooted
      have h0 : j+(i:Int) ≠ 0 := by omega
      have hneg : ¬j+(i:Int)<0 := by omega
      rw [if_neg h0,if_neg hneg]
      have H : (j+(i:Int)-1).toNat = k+i := by dsimp [k]; omega
      rw [H]
  rw [he]
  exact hv k

theorem rooted_reflect (u v : Nat → PartialQuotient) (k : Int) :
    rooted v u k = rooted u v (-k) := by
  by_cases h0 : k=0
  · subst k; simp [rooted]
  · by_cases hn : k<0
    · have h0' : -k≠0 := by omega
      have hn' : ¬ -k<0 := by omega
      unfold rooted
      rw [if_neg h0,if_pos hn,if_neg h0',if_neg hn']
    · have h0' : -k≠0 := by omega
      have hn' : -k<0 := by omega
      unfold rooted
      rw [if_neg h0,if_neg hn,if_neg h0',if_pos hn']
      simp

theorem local_reflect (u v : Nat → PartialQuotient) (k : Int) :
    localValue (rooted u v) (-k) = localValue (rooted v u) k := by
  have hL : leftDigits (rooted u v) (-k) = rightDigits (rooted v u) k := by
    funext i
    unfold leftDigits rightDigits
    rw [rooted_reflect v u]
    congr 1
    omega
  have hR : rightDigits (rooted u v) (-k) = leftDigits (rooted v u) k := by
    funext i
    unfold leftDigits rightDigits
    rw [rooted_reflect v u]
    congr 1
    omega
  unfold localValue
  rw [hL,hR,rooted_reflect v u]
  ring

theorem ranked_markov_of_arms {m : Manifest} (hg : allGuards m = true)
    (u v : Nat → PartialQuotient)
    (hu : ∀ k, (u k).val ≤ 3) (hv : ∀ k, (v k).val ≤ 3)
    (huBan : ∀ k b, b ∈ HazelChart.bans → ((List.range b.length).map (fun j => (u (k+j)).val)) ≠ b)
    (hvBan : ∀ k b, b ∈ HazelChart.bans → ((List.range b.length).map (fun j => (v (k+j)).val)) ≠ b)
    (huRoot : (List.range 6).map (fun k => (u k).val) = [1,1,1,1,1,1])
    (hvRoot : (List.range 4).map (fun k => (v k).val) = [1,2,3,1])
    (huPeriod : ∀ k, (List.range 20).map (fun j => (u (k+j)).val) ≠ cycleWord 0 20)
    (hvPeriod : ∀ k, (List.range 20).map (fun j => (v (k+j)).val) ≠ cycleWord 0 20)
    {t : ℝ} (ht : (cap:ℝ) ≤ t) (hheight : 3+value 0 u+value 0 v=t) :
    t ∈ Berstein.markovSpectrum := by
  have hB : rightProfile.bans = HazelChart.bans := by decide +kernel
  have hB' : leftProfile.bans = HazelChart.bans := hB
  have hUR (n : Nat) := stream_avoids_for rightProfile hB u huBan n
  have hVR (n : Nat) := stream_avoids_for rightProfile hB v hvBan n
  have hUL (n : Nat) := stream_avoids_for leftProfile hB' u huBan n
  have hVL (n : Nat) := stream_avoids_for leftProfile hB' v hvBan n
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
  have hL (s : Int → PartialQuotient) (z : Int) : leftDigits s z = outwardLeft s z := by
    funext k; unfold leftDigits outwardLeft; congr 1; omega
  have hR (s : Int → PartialQuotient) (z : Int) : rightDigits s z = outwardRight s z := by
    funext k; unfold rightDigits outwardRight; congr 1; omega
  have H : localValue (rooted u v) 0 = t := by
    simp only [localValue,hL,hR,root_center,root_left,root_right]
    exact hheight
  rw [← H]
  apply mem_markovSpectrum_of_dominant
  intro k
  by_cases hk : k=0
  · subst k; rfl
  rw [H]
  apply le_trans _ ht
  by_cases hp : 0<k
  · simpa only [localValue,hL,hR] using
      positive_guard34 hg false (rooted u v) (root_ternary u v hu hv) hfR hbR hPosR k hp
  · have hp' : 0< -k := by omega
    have H' := positive_guard34 hg true (rooted v u) (root_ternary v u hv hu) hfL hbL hPosL (-k) hp'
    have H'' : localValue (rooted v u) (-k) ≤ (cap:ℝ) := by
      simpa only [localValue,hL,hR] using H'
    have HR := local_reflect u v (-k)
    simpa using HR.le.trans H''

def rankedEntry : Entry :=
  ⟨62405,[1,1,1,1,1,1],[1,2,3,1],22,199,lower,upper,[]⟩

theorem ranked_entry_check : entryCheck rankedEntry = true := by decide +kernel
theorem ranked_entry_height : heightCheck rankedEntry = true := by decide +kernel

theorem ranked_markov_interval {rows : Rows} {certs : Array (CoverTree TraceDonor)}
    {p : RankPack} {bounds : Array Rat} {m : Manifest}
    (hc : checkAll rows certs = true) (hr : rootRowCheck rows = true)
    (hpack : packCheck p rows = true) (htrees : AllFirstTrees p rows)
    (hg : HazelRankPilot.geometryCheck = true) (he : exitReachCheck = true)
    (hupper : startUpperCheck bounds = true) (hglobal : globalStartCheck bounds = true)
    (hstarts : rankStartCheck bounds p rows = true) (hguard : allGuards m = true)
    {t : ℝ} (hl : (lower:ℝ) ≤ t) (hu : t ≤ (upper:ℝ)) :
    t ∈ Berstein.markovSpectrum := by
  let e := rankedEntry
  have hf := entry_sound e ranked_entry_check
  obtain ⟨x,hxl,hxh,hxt⟩ := entry_coordinate e hf ranked_entry_height hl hu
  have hmem : (e.loCell,e.hiCell) ∈ (rows[e.row]?.getD []) := by
    unfold rootRowCheck at hr
    have H := of_decide_eq_true hr
    change (22,199) ∈ (rows[62405]?.getD [])
    rw [H]
    simp
  have hnode := entry_admissible rows e hf hmem x hxl hxh
  have hInv := entry_node_inv rows e hf x
  have hLegal : AnyLegal (entryWords e).left (canonicalRow rows (entryNode e x).id).i ∧
      AnyLegal (entryWords e).right (canonicalRow rows (entryNode e x).id).j :=
    ⟨entry_legal hf.leftLegal,entry_legal hf.rightLegal⟩
  have hp : monitored (canonicalRow rows (entryNode e x).id).j = true ∧
      phase (canonicalRow rows (entryNode e x).id).j = 3 := by
    simp only [entryNode,e,rankedEntry,canonicalRow]
    decide +kernel
  have hh := (height_eq rows e hf x).trans hxt
  obtain ⟨u,v,hu',hv',au,av,lu,lv,pu,pv,hs⟩ :=
    ranked_sum_realized hc hpack htrees hg he hupper hglobal hstarts
      (entryNode e x) (entryWords e) hnode hInv hLegal rfl rfl hp hh
  exact ranked_markov_of_arms hguard u v hu' hv' au av lu lv pu pv
    ((by norm_num [cap,lower] : (cap:ℝ) ≤ lower).trans hl) hs

#print axioms rooted_positive_no_period
#print axioms ranked_markov_of_arms
#print axioms ranked_entry_check
#print axioms ranked_entry_height
#print axioms ranked_markov_interval
end Berstein.HazelRankMarkov
