import HazelCutSafety19
import HazelAtomRank19

/-! Link the exact first-rank ID/atom partition to the residual data
used in the marked-flag census. The rank attached to an atom, not a
rounded real coordinate, determines membership in the residual. -/
namespace Berstein.HazelResidualCensusSound19
open Berstein.AdaptiveHazelTraceCheck Berstein.AdaptiveHazelPacket
open Berstein.HazelBranch19 Berstein.HazelFlagCensus19 Berstein.HazelProtectOne19
set_option maxRecDepth 50000
set_option maxHeartbeats 8000000

def censusId (c : CutCandidate) (other : Nat) (side flip : Bool) (k : Int) : Nat :=
  ((if side then other else c.landing)*42 +
    (if side then c.landing else other))*2*419 + (if flip then 419 else 0) +
    (k+419).toNat

/-- One pure check for a candidate touching an elementary residual
atom. The IO replay enumerates ranked residual records and all grouped
cut candidates; this is the logical test for each such entry. -/
def checkCandidate (bounds : WidthBounds) (flags : Flags) (c : CutCandidate)
    (other : Nat) (side flip : Bool) (k : Int) (z : Nat) : Bool :=
  !(ratioPossible bounds c other side k && candidateHeight c other side flip k z) ||
    ((flags[censusId c other side flip k]?.getD []).contains
      (⟨z,side,c.s,c.origin,c.word⟩ : Flag))

theorem checked_candidate_sound {bounds : WidthBounds} {flags : Flags} {c : CutCandidate}
    {other z : Nat} {side flip : Bool} {k : Int}
    (hc : checkCandidate bounds flags c other side flip k z=true)
    (hw : ratioPossible bounds c other side k=true)
    (hh : candidateHeight c other side flip k z=true) :
    (⟨z,side,c.s,c.origin,c.word⟩ : Flag) ∈
      (flags[censusId c other side flip k]?.getD []) := by
  simpa [checkCandidate,hw,hh] using hc

/-- The complement receipt must agree with the same base and cumulative
rank mask, and the chosen elementary atom must be earned at a later
rank. This establishes the exact residual membership used by the
flag census, including closed shared endpoints. -/
theorem first_rank_in_residual {p : RankPack} {rows : Rows}
    (hs : sizesCheck p=true) (ht : stepCheck p rows=true)
    {id l r z : Nat} {missing : Runs}
    (hid : id<rowCount) (hl : 0<l) (h19 : l≤19) (hr : r<l)
    (ha : atomIn ((packFirst p l)[id]?.getD []) z=true)
    (hb : atomIn (rows[id]?.getD []) z=true)
    (hc : stepRowCheck ((packMasks p r)[id]?.getD []) (rows[id]?.getD []) missing=true) :
    atomIn missing z=true :=
  residual_atom hc hb (first_atom_unearned hs ht hid hl h19 hr ha)

/-- Specification of the finite residual census. Each relevant
candidate in every actual residual atom must pass the pure check.
This is stronger than checking the supplied flags are well-formed. -/
def ResidualComplete (bounds : WidthBounds) (flags : Flags)
    (missing : Nat → Nat → Runs) : Prop :=
  ∀ c, c∈cutCandidates → ∀ other side flip k z,
    other<42 → -419≤k → k<0 → z<208 →
    atomIn (missing c.rankTest (censusId c other side flip k)) z=true →
    checkCandidate bounds flags c other side flip k z=true

/-- If a potential occurrence lands on an atom whose first rank is too
large to discharge the active remainder, exact width/height necessities
force its flag to be present. No real-to-atom rounding is performed. -/
theorem required_flag_of_first_rank {p : RankPack} {rows : Rows}
    {bounds : WidthBounds} {flags : Flags} {missing : Nat → Nat → Runs}
    (hs : sizesCheck p=true) (ht : stepCheck p rows=true)
    (hcomplete : ResidualComplete bounds flags missing)
    {c : CutCandidate} (hm : c∈cutCandidates)
    {other z l : Nat} {side flip : Bool} {k : Int}
    (ho : other<42) (hk : -419≤k) (hk' : k<0) (hz : z<208)
    (hi : censusId c other side flip k < rowCount)
    (hl : 0<l) (h19 : l≤19) (hr : c.rankTest<l)
    (ha : atomIn ((packFirst p l)[censusId c other side flip k]?.getD []) z=true)
    (hb : atomIn (rows[censusId c other side flip k]?.getD []) z=true)
    (hc : stepRowCheck
      ((packMasks p c.rankTest)[censusId c other side flip k]?.getD [])
      (rows[censusId c other side flip k]?.getD [])
      (missing c.rankTest (censusId c other side flip k))=true)
    (hw : ratioPossible bounds c other side k=true)
    (hh : candidateHeight c other side flip k z=true) :
    (⟨z,side,c.s,c.origin,c.word⟩ : Flag) ∈
      (flags[censusId c other side flip k]?.getD []) := by
  have hmem := first_rank_in_residual hs ht hi hl h19 hr ha hb hc
  exact checked_candidate_sound (hcomplete c hm other side flip k z ho hk hk' hz hmem) hw hh

#print axioms checked_candidate_sound
#print axioms first_rank_in_residual
#print axioms required_flag_of_first_rank
end Berstein.HazelResidualCensusSound19
