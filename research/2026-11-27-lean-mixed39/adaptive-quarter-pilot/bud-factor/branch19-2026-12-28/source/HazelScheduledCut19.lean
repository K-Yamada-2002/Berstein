import HazelScheduledDuties19
import HazelCutResolution19

/-! The cut exclusion theorem now uses the same scheduled finite future.
It does not require an extra assumed safe tail or an independently
chosen rank-constrained realization. The remaining premises concern
the actual incoming cut candidate, coordinate/atom binding and the
checked width and height necessity. -/
namespace Berstein.HazelScheduledCut19
open Berstein.AdaptiveHazelTraceCheck Berstein.AdaptiveHazelPacket
open Berstein.HazelBranch19 Berstein.HazelFlagCensus19
open Berstein.HazelDuties35 Berstein.HazelProtectOne19
open Berstein.HazelResidualCensusSound19 Berstein.HazelLandingSafety19
open Berstein.HazelPairChunkChain19 Berstein.HazelScheduledDuties19
open Berstein.HazelCutResolution19

set_option maxRecDepth 50000
set_option maxHeartbeats 8000000

theorem scheduled_cut_blocked {p : RankPack} {rows : Rows}
    {bounds : WidthBounds} {flags : Flags} {missing : Nat → Nat → Runs}
    (hs : sizesCheck p=true) (ht : stepCheck p rows=true)
    (hcomplete : ResidualComplete bounds flags missing)
    (P : ScheduledPath flags) (n m : Nat)
    {c : CutCandidate} (hm : c∈cutCandidates)
    {other : Nat} {side flip : Bool} {bin : Int}
    (ho : other<42) (hk : -419≤bin) (hk' : bin<0)
    (hz : P.atom (n+1)<208)
    (hi : censusId c other side flip bin<rowCount)
    (h19 : P.rank (n+1)≤19)
    (ha : atomIn ((packFirst p (P.rank (n+1)))[censusId c other side flip bin]?.getD []) (P.atom (n+1))=true)
    (hb : atomIn (rows[censusId c other side flip bin]?.getD []) (P.atom (n+1))=true)
    (hc : stepRowCheck
      ((packMasks p c.rankTest)[censusId c other side flip bin]?.getD [])
      (rows[censusId c other side flip bin]?.getD [])
      (missing c.rankTest (censusId c other side flip bin))=true)
    (hwidth : ratioPossible bounds c other side bin=true)
    (hheight : candidateHeight c other side flip bin (P.atom (n+1))=true)
    (hid : censusId c other side flip bin=childId (P.row n) (P.move n) (P.bin n))
    (hsource : source (P.row (n+1)) side=c.landing)
    (hfire : fires (P.row n) (P.move n) (P.bin n)
      (⟨P.atom (n+1),side,c.s,c.origin,c.word⟩ : Flag)=true)
    (hactive : ActiveWord c.landing c.remain c.last) :
    ¬ c.remain <+: finiteTail P (n+1) m side := by
  have hchain := pair_chain_arm (finite_chain P (n+1) m) side
  rw [hsource] at hchain
  exact cut_remainder_blocked hs ht hcomplete hm ho hk hk' hz hi
    (P.positive (n+1)) h19 ha hb hc hwidth hheight hid hfire hchain hactive
    (finite_landing_safe P n m)

#print axioms scheduled_cut_blocked
end Berstein.HazelScheduledCut19
