import HazelRankMarkov
import HazelRankSplice
import HazelRankCached

/-! End-to-end conditional soundness of the ranked extension for
both classical spectra. The concrete input checks and actual
ordinary/ranked cover acceptance are kept explicit. They are
separate from native execution and IO evidence. -/
namespace Berstein.HazelRankComplete
open Berstein.HazelRankPilot Berstein.HazelRankGuard34 Berstein.HazelRankMarkov
open Berstein.HazelEntryGeometry Berstein.HazelComplete
open Berstein.AdaptiveHazelTraceCheck Berstein.AdaptiveHazelPacket
open Berstein.AdaptiveBudCoverTree Berstein.HazelPeriodPilot
open Berstein.PrefixPath Berstein.GuardCases Berstein.GuardTree
open HallRay.ContinuedFraction
set_option maxRecDepth 50000
set_option maxHeartbeats 8000000

theorem ranked_both_interval {rows : Rows} {certs : Array (CoverTree TraceDonor)}
    {p : RankPack} {bounds : Array Rat} {m : Manifest}
    (hc : checkAll rows certs = true) (hr : rootRowCheck rows = true)
    (hpack : packCheck p rows = true) (htrees : AllFirstTrees p rows)
    (hg : HazelRankPilot.geometryCheck = true) (he : exitReachCheck = true)
    (hupper : startUpperCheck bounds = true) (hglobal : globalStartCheck bounds = true)
    (hstarts : rankStartCheck bounds p rows = true) (hguard : allGuards m = true)
    {t : ℝ} (hl : (lower:ℝ) ≤ t) (hu : t ≤ (upper:ℝ)) :
    t ∈ Berstein.markovSpectrum ∩ Berstein.Perron.classicalSpectrum := by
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
  have hcap : (cap:ℝ) ≤ t := (by norm_num [cap,lower] : (cap:ℝ) ≤ lower).trans hl
  exact ⟨ranked_markov_of_arms hguard u v hu' hv' au av lu lv pu pv hcap hs,
    Berstein.RankSplice34.ranked_lagrange_of_arms hguard u v hu' hv' au av lu lv pu pv hcap hs⟩


/-- Exact first-row partition and actual successful row certificates
give the ranked premise. This deliberately does not treat a
partition-only receipt as acceptance of a row tree. -/
theorem ranked_both_of_partitions {rows : Rows} {certs : Array (CoverTree TraceDonor)}
    {p : RankPack} {bounds : Array Rat} {m : Manifest}
    (hc : checkAll rows certs = true) (hr : rootRowCheck rows = true)
    (hpack : packCheck p rows = true)
    (batches : Nat → List (List Nat))
    (hp : ∀ level, 0<level → level≤13 → rankIdPartitionCheck p level (batches level) = true)
    (ha : ∀ level, 0<level → level≤13 →
      ∀ ids ∈ batches level, ∀ id ∈ ids, FirstRowAccepted p rows level id)
    (hg : HazelRankPilot.geometryCheck = true) (he : exitReachCheck = true)
    (hupper : startUpperCheck bounds = true) (hglobal : globalStartCheck bounds = true)
    (hstarts : rankStartCheck bounds p rows = true) (hguard : allGuards m = true)
    {t : ℝ} (hl : (lower:ℝ) ≤ t) (hu : t ≤ (upper:ℝ)) :
    t ∈ Berstein.markovSpectrum ∩ Berstein.Perron.classicalSpectrum :=
  ranked_both_interval hc hr hpack (all_first_from_partitions batches hp ha)
    hg he hupper hglobal hstarts hguard hl hu

#print axioms ranked_both_interval
#print axioms ranked_both_of_partitions
end Berstein.HazelRankComplete
