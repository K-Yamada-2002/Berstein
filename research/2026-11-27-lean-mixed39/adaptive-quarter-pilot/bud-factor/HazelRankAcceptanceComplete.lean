import HazelRankComplete
import HazelRankFirstAcceptance

/-! A single conditional theorem consuming successful pure replay
calls for first-ranked rows and the ordinary certified cover. Native IO execution
supplies separate operational evidence for these premises. -/
namespace Berstein.HazelRankComplete
open Berstein.HazelRankPilot Berstein.HazelRankGuard34 Berstein.HazelRankMarkov
open Berstein.HazelRankFirstReplay Berstein.AdaptiveHazelTraceCheck
open Berstein.AdaptiveHazelPacket Berstein.AdaptiveBudCoverTree Berstein.HazelPeriodPilot
open Berstein.GuardCases Berstein.GuardTree

theorem ranked_both_of_first_replays
    {rows : Rows} {cuts : Array Rat} {certs : Array (CoverTree TraceDonor)}
    (hc : checkAll rows certs = true)
    {p : RankPack} {bounds : Array Rat} {m : Manifest}
    (hr : rootRowCheck rows = true) (hpack : packCheck p rows = true)
    (ranked : Nat → List (List Nat))
    (hp : ∀ level, 0<level → level≤13 → rankIdPartitionCheck p level (ranked level) = true)
    (ha : ∀ level, 0<level → level≤13 →
      ∀ ids ∈ ranked level, ∀ id ∈ ids,
        ∃ (parts : Nat) (lines : Array String) (cache cache' : AxisCache) (cached : Bool) (counts : Counts),
          checkedFirstRow parts rows cuts p level id lines cache cached = .ok (counts,cache'))
    (hg : HazelRankPilot.geometryCheck = true) (he : exitReachCheck = true)
    (hupper : startUpperCheck bounds = true) (hglobal : globalStartCheck bounds = true)
    (hstarts : rankStartCheck bounds p rows = true) (hguard : allGuards m = true)
    {t : ℝ} (hl : (lower:ℝ) ≤ t) (hu : t ≤ (upper:ℝ)) :
    t ∈ Berstein.markovSpectrum ∩ Berstein.Perron.classicalSpectrum := by
  exact ranked_both_interval hc hr hpack (checked_first_partitions_to_all ranked hp ha)
    hg he hupper hglobal hstarts hguard hl hu

#print axioms ranked_both_of_first_replays
end Berstein.HazelRankComplete
