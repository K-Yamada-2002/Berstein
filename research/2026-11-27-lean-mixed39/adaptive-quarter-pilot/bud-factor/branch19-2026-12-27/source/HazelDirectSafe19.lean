import HazelBranchCached19
import HazelProtectOne19

/-! Direct safe first-rank covers. Rather than port the inverse search
for every possible original donor, it suffices to provide a covering
tree whose *selected* donors never fire any of the complete marked
flags. The original first-rank soundness conditions are unchanged.
This is a sufficient alternative, not a claim that every row admits
such a cover. -/
namespace Berstein.HazelDirectSafe19
open Berstein.AdaptiveHazelTraceCheck Berstein.AdaptiveHazelPacket
open Berstein.AdaptiveBudCoverTree Berstein.AdaptiveWidthGeometry
open Berstein.HazelBranch19 Berstein.HazelProtectOne19
open Berstein.HazelRankPilot (RankMasks)
set_option maxRecDepth 50000
set_option maxHeartbeats 8000000

def directDonor (flags : Flags) (row : RowData) (masks : RankMasks) (level : Nat)
    (box : Box) (don : Donated TraceDonor) : Bool :=
  cappedRankDonor row masks level box don && noFlagBand flags row don.certificate

def DirectGood (flags : Flags) (row : RowData) (masks : RankMasks) (level : Nat)
    (a b r x : ℝ) : Prop :=
  ∃ d q k, GoodAt row d q k a b r x ∧
    d.first≤k ∧ k≤d.last ∧
    d.left.length+d.right.length≤min 8 (level+3) ∧
    rankBandCheck row masks level d=true ∧ noFlagBand flags row d=true

theorem direct_donor_sound {flags : Flags} {row : RowData} {masks : RankMasks} {level : Nat}
    {box : Box} {don : Donated TraceDonor} {a b r x : ℝ}
    (hc : directDonor flags row masks level box don=true)
    (hbox : InBox box a b r) (hx : Contains don.band x)
    (hS1 : Encl sides[row.i]!.shape a) (hS2 : Encl sides[row.j]!.shape b) :
    DirectGood flags row masks level a b r x := by
  obtain ⟨hcap,hflag⟩ := Bool.and_eq_true_iff.mp hc
  obtain ⟨hRank,hCap⟩ := Bool.and_eq_true_iff.mp hcap
  obtain ⟨hOrd,hBand⟩ := Bool.and_eq_true_iff.mp hRank
  obtain ⟨q,k,hgood,hl,hh⟩ := checkDonor_sound_witness hOrd hbox hx hS1 hS2
  exact ⟨don.certificate,q,k,hgood,hl,hh,of_decide_eq_true hCap,hBand,hflag⟩

theorem direct_tree_sound {flags : Flags} {row : RowData} {masks : RankMasks}
    {level : Nat} {box : Box} {need : List Band} {tree : CoverTree TraceDonor} {a b r x : ℝ}
    (hc : check (directDonor flags row masks level) box need tree=true)
    (hbox : InBox box a b r) (hx : Covers need x)
    (hS1 : Encl sides[row.i]!.shape a) (hS2 : Encl sides[row.j]!.shape b) :
    DirectGood flags row masks level a b r x := by
  let G := fun a b r x =>
    Encl sides[row.i]!.shape a → Encl sides[row.j]!.shape b →
    DirectGood flags row masks level a b r x
  have H := Berstein.AdaptiveBudCoverTree.check_sound (Good:=G)
    (fun _ _ _ _ _ _ h hb hx h1 h2 => direct_donor_sound h hb hx h1 h2)
    hbox hx hc
  exact H hS1 hS2

def cachedDirectDonor (flags : Flags) (row : RowData) (masks : RankMasks) (level : Nat)
    (box : Box) (don : Donated TraceDonor) (c : AxisCache) : Bool × AxisCache :=
  let (ok,c') := cappedCachedDonor row masks level box don c
  (ok && noFlagBand flags row don.certificate,c')

theorem cachedDirectDonor_eq (flags : Flags) (row : RowData) (masks : RankMasks) (level : Nat)
    (box : Box) (don : Donated TraceDonor) (c : AxisCache) :
    (cachedDirectDonor flags row masks level box don c).1 =
      directDonor flags row masks level box don := by
  simp [cachedDirectDonor,directDonor,cappedCachedDonor_eq]

def cachedDirectList (flags : Flags) (row : RowData) (masks : RankMasks) (level : Nat)
    (b : Box) : List (Donated TraceDonor) → AxisCache → Bool × AxisCache
  | [],c => (true,c)
  | d::ds,c =>
    let (ok,c1) := cachedDirectDonor flags row masks level b d c
    if ok then cachedDirectList flags row masks level b ds c1 else (false,c1)

theorem cachedDirectList_eq (flags : Flags) (row : RowData) (masks : RankMasks) (level : Nat)
    (b : Box) (ds : List (Donated TraceDonor)) (c : AxisCache) :
    (cachedDirectList flags row masks level b ds c).1 = ds.all (directDonor flags row masks level b) := by
  induction ds generalizing c with
  | nil => rfl
  | cons d ds ih =>
    simp only [cachedDirectList,List.all_cons]
    split <;> rename_i h
    · rw [ih,←cachedDirectDonor_eq flags row masks level b d c,h]
      simp
    · rw [←cachedDirectDonor_eq flags row masks level b d c]
      simp [h]

def cachedDirectTree (flags : Flags) (row : RowData) (masks : RankMasks) (level : Nat)
    (b : Box) (need : List Band) : CoverTree TraceDonor → AxisCache → Bool × AxisCache
  | .leaf ds,c =>
    let (ok,c1) := cachedDirectList flags row masks level b ds c
    (ok && (residual need (ds.map Donated.band)).isEmpty,c1)
  | .split ds ax k l r,c =>
    let rem := residual need (ds.map Donated.band)
    let kids := splitBox b ax k
    let (ok,c1) := cachedDirectList flags row masks level b ds c
    let (left,c2) := cachedDirectTree flags row masks level kids.1 rem l c1
    let (right,c3) := cachedDirectTree flags row masks level kids.2 rem r c2
    (ok && left && right,c3)

theorem cachedDirectTree_eq (flags : Flags) (row : RowData) (masks : RankMasks) (level : Nat)
    (b : Box) (need : List Band) (tree : CoverTree TraceDonor) (c : AxisCache) :
    (cachedDirectTree flags row masks level b need tree c).1 =
      check (directDonor flags row masks level) b need tree := by
  induction tree generalizing b need c with
  | leaf ds => simp only [cachedDirectTree,check,cachedDirectList_eq]
  | split ds ax k l r ihl ihr =>
    simp only [cachedDirectTree,check,cachedDirectList_eq,ihl,ihr]

#print axioms direct_donor_sound
#print axioms direct_tree_sound
#print axioms cachedDirectTree_eq
end Berstein.HazelDirectSafe19
