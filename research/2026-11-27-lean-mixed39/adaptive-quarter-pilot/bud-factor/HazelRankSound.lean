import HazelRankPilot
import HazelDonorWitness

/-! Local ranked covers really sustain an ordinary geometric successor
and, on a continuing periodic branch, a strictly lower-rank landing.
This is the local soundness bridge for a future exhaustive rank replay;
it does not by itself prove the simultaneous strategy or its guards. -/
namespace Berstein.HazelRankPilot
open Berstein.AdaptiveHazelPacket Berstein.AdaptiveHazelTraceCheck
open Berstein.AdaptiveBudCoverTree

def LowerLanding (row : RowData) (masks : RankMasks) (level : Nat)
    (d : TraceDonor) (q : ℝ) (k : Int) : Prop :=
  0 < level-cost d ∧ level-cost d < level ∧
    ∃ p ∈ (masks (level-cost d))[rowId k d.i d.j (actualParity row d)]?.getD [],
      (p.1/208:ℝ) ≤ (if actualFlip row d k then 1-q else q) ∧
      (if actualFlip row d k then 1-q else q) ≤ (p.2/208:ℝ)

def RankGood (row : RowData) (masks : RankMasks) (level : Nat)
    (a b r x : ℝ) : Prop :=
  ∃ (d : TraceDonor) (q : ℝ) (k : Int), GoodAt row d q k a b r x ∧
    (keepsCycle row d = true → LowerLanding row masks level d q k)

theorem checkRankDonor_sound {row : RowData} {masks : RankMasks} {level : Nat}
    {box : Box} {don : Donated TraceDonor} {a b r x : ℝ}
    (hv : ∀ l, validRows (masks l) = true)
    (hc : checkRankDonor row masks level box don = true)
    (hbox : InBox box a b r) (hx : Contains don.band x)
    (hS1 : Encl sides[row.i]!.shape a) (hS2 : Encl sides[row.j]!.shape b) :
    RankGood row masks level a b r x := by
  obtain ⟨hOrd,hRank⟩ := Bool.and_eq_true_iff.mp hc
  obtain ⟨q,k,hgood,hklo,hkhi⟩ := checkDonor_sound_witness hOrd hbox hx hS1 hS2
  refine ⟨don.certificate,q,k,hgood,?_⟩
  intro hkeep
  let d := don.certificate
  let z := (k-d.first).toNat
  have hz : d.first+(z:Int)=k := by
    dsimp [z,d] at *
    omega
  have hb : z < (d.last-d.first+1).toNat := by
    dsimp [z,d] at *
    omega
  have hgood' := hgood
  unfold GoodAt at hgood'
  obtain ⟨_,_,_,_,_,_,_,_,_,_,_,_,hql,hqh,_⟩ := hgood'
  have H := lower_rank_band (k := z) hRank hkeep (hv _) hb hql hqh
  change LowerLanding row masks level d q k
  unfold LowerLanding
  rw [← hz]
  exact H

theorem rank_tree_sound {row : RowData} {masks : RankMasks} {level : Nat}
    {box : Box} {need : List Band} {tree : CoverTree TraceDonor}
    {a b r x : ℝ}
    (hv : ∀ l, validRows (masks l) = true)
    (hc : check (checkRankDonor row masks level) box need tree = true)
    (hbox : InBox box a b r) (hx : Covers need x)
    (hS1 : Encl sides[row.i]!.shape a) (hS2 : Encl sides[row.j]!.shape b) :
    RankGood row masks level a b r x := by
  let G := fun a b r x => Encl sides[row.i]!.shape a →
    Encl sides[row.j]!.shape b → RankGood row masks level a b r x
  have H := Berstein.AdaptiveBudCoverTree.check_sound (Good := G)
    (fun _ _ _ _ _ _ h hb hx hS1 hS2 => checkRankDonor_sound hv h hb hx hS1 hS2) hbox hx hc
  exact H hS1 hS2

#print axioms checkRankDonor_sound
#print axioms rank_tree_sound
end Berstein.HazelRankPilot
