import HazelResidualCensusSound19
import HazelPhysicalCut19
import HazelLandingSafety19
import HazelPairChunkChain19

/-! The actual first cut of a putative marked occurrence is impossible
once the selected landing has a certified active-rank chain and all
fired duties are satisfied. The rank bound itself forces the residual
census branch whenever a forbidden remainder really occurs. The
remaining geometry hypotheses are the checked width/height necessity
and actual atom binding; they are not conclusions of numeric counts. -/
namespace Berstein.HazelCutResolution19
open Berstein.AdaptiveHazelTraceCheck Berstein.AdaptiveHazelPacket
open Berstein.HazelBranch19 Berstein.HazelFlagCensus19
open Berstein.HazelDuties35 Berstein.HazelProtectOne19
open Berstein.HazelResidualCensusSound19 Berstein.HazelLandingSafety19
set_option maxRecDepth 50000
set_option maxHeartbeats 8000000

theorem cut_remainder_blocked {p : RankPack} {rows : Rows}
    {bounds : WidthBounds} {flags : Flags} {missing : Nat → Nat → Runs}
    (hs : sizesCheck p=true) (ht : stepCheck p rows=true)
    (hcomplete : ResidualComplete bounds flags missing)
    {c : CutCandidate} (hm : c∈cutCandidates)
    {other z rank : Nat} {side flip : Bool} {bin : Int}
    (ho : other<42) (hk : -419≤bin) (hk' : bin<0) (hz : z<208)
    (hi : censusId c other side flip bin<rowCount)
    (hr : 0<rank) (h19 : rank≤19)
    (ha : atomIn ((packFirst p rank)[censusId c other side flip bin]?.getD []) z=true)
    (hb : atomIn (rows[censusId c other side flip bin]?.getD []) z=true)
    (hc : stepRowCheck
      ((packMasks p c.rankTest)[censusId c other side flip bin]?.getD [])
      (rows[censusId c other side flip bin]?.getD [])
      (missing c.rankTest (censusId c other side flip bin))=true)
    (hwidth : ratioPossible bounds c other side bin=true)
    (hheight : candidateHeight c other side flip bin z=true)
    {row : RowData} {d : TraceDonor} {k : Int} {tail : Bool → List Nat}
    (hid : censusId c other side flip bin = childId row d k)
    (hfire : fires row d k (⟨z,side,c.s,c.origin,c.word⟩ : Flag)=true)
    (hchain : ChunkChain c.landing rank (tail side))
    (hactive : ActiveWord c.landing c.remain c.last)
    (hsafe : Avoids tail (landingDuties flags row d k z)) :
    ¬ c.remain <+: tail side := by
  intro hocc
  have hlt : c.rankTest<rank := hchain.active_prefix_lt c.remain c.last hocc hactive
  have hf := required_flag_of_first_rank hs ht hcomplete hm ho hk hk' hz hi hr h19 hlt ha hb hc hwidth hheight
  rw [hid] at hf
  exact protected_flag_avoided hsafe hf rfl hfire hocc

#print axioms cut_remainder_blocked
end Berstein.HazelCutResolution19
