import HazelRankFirstBound

/-! Branch-monitor rank donor semantics for the 19-layer construction.
The two physical arms have independent active-edge prefixes and charges.
A donor is checked against the original geometry as well as this
rank-specific guard; a zero-digit continuation pays one rank. -/
namespace Berstein.HazelBranch19
open Berstein.AdaptiveHazelTraceCheck Berstein.AdaptiveHazelPacket
open Berstein.AdaptiveBudCoverTree Berstein.AdaptiveWidthGeometry
open Berstein.HazelRankPilot (RankMasks rankRow MasksMono tableCheck_rows_mono cover_check_mono)
set_option maxRecDepth 50000
set_option maxHeartbeats 8000000

def masks : Array Nat := #[0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,10,0,10,8,0,2,12,2,4,2,2,4,2,2,4,2,0,8,4,0,0,8,0,0,8,12,8]
def active (i d : Nat) : Bool := masks[i]!.testBit d
def monitored (i : Nat) : Bool := masks[i]! != 0
def monitoredRow (row : RowData) : Bool := monitored row.i || monitored row.j

def scan (i : Nat) : List Nat → Nat × Option Nat
  | [] => (0,some i)
  | d::ds =>
    if active i d then
      match edge i d with
      | none => (0,none)
      | some j => let (n,t) := scan j ds; (n+1,t)
    else (0,none)

def continuation (i j : Nat) : Bool :=
  [1,2,3].any fun d => active i d && (edge j d).isSome

def progress (i : Nat) (w : List Nat) (j : Nat) : Nat × Nat :=
  if monitored i then
    let (n,t) := scan i w
    (n, if t.any (fun k => continuation k j) then max 1 n else 0)
  else (0,0)

def follow (row : RowData) (d : TraceDonor) :=
  max (progress row.i d.left d.i).1 (progress row.j d.right d.j).1

def cost (row : RowData) (d : TraceDonor) :=
  max (progress row.i d.left d.i).2 (progress row.j d.right d.j).2

def rankBandCheck (row : RowData) (masks : RankMasks) (level : Nat) (d : TraceDonor) : Bool :=
  decide (follow row d < level) &&
  (if cost row d > 0 then
    decide (cost row d < level) &&
      (List.range (d.last-d.first+1).toNat).all
        (fun k => tableCheck (rankRow row masks (level-cost row d)) d (d.first+k))
   else true)

def cappedRankDonor (row : RowData) (masks : RankMasks) (level : Nat)
    (box : Box) (don : Donated TraceDonor) : Bool :=
  checkDonor row box don && rankBandCheck row masks level don.certificate &&
    decide (don.certificate.left.length+don.certificate.right.length ≤ min 8 (level+3))

def LowerLanding (row : RowData) (masks : RankMasks) (level : Nat)
    (d : TraceDonor) (q : ℝ) (k : Int) : Prop :=
  0 < level-cost row d ∧ level-cost row d < level ∧
  ∃ p ∈ (masks (level-cost row d))[rowId k d.i d.j (actualParity row d)]?.getD [],
    (p.1/208:ℝ) ≤ (if actualFlip row d k then 1-q else q) ∧
    (if actualFlip row d k then 1-q else q) ≤ (p.2/208:ℝ)

theorem lower_rank_band {row : RowData} {masks : RankMasks} {level : Nat} {d : TraceDonor}
    (h : rankBandCheck row masks level d = true) (hk : 0 < cost row d)
    (hv : validRows (masks (level-cost row d)) = true) {k : Nat}
    (hbin : k < (d.last-d.first+1).toNat) {q : ℝ}
    (hlo : (d.band.1/208:ℝ) ≤ q) (hhi : q ≤ (d.band.2/208:ℝ)) :
    LowerLanding row masks level d q (d.first+k) := by
  simp only [rankBandCheck,hk,if_true,Bool.and_eq_true,decide_eq_true_eq] at h
  have hc := List.all_eq_true.mp h.2.2 k (List.mem_range.mpr hbin)
  refine ⟨by omega,by omega,?_⟩
  exact table_check_semantic (row := rankRow row masks (level-cost row d))
    (validRows_sound hv) hc hlo hhi

def CappedRankGood (row : RowData) (masks : RankMasks) (level : Nat)
    (a b r x : ℝ) : Prop :=
  ∃ d q k, GoodAt row d q k a b r x ∧
    d.left.length+d.right.length ≤ min 8 (level+3) ∧ follow row d < level ∧
    (0 < cost row d → LowerLanding row masks level d q k)

theorem cappedRankDonor_sound {row : RowData} {masks : RankMasks} {level : Nat}
    {box : Box} {don : Donated TraceDonor} {a b r x : ℝ}
    (hv : ∀ l, validRows (masks l) = true)
    (hc : cappedRankDonor row masks level box don = true)
    (hbox : InBox box a b r) (hx : Contains don.band x)
    (hS1 : Encl sides[row.i]!.shape a) (hS2 : Encl sides[row.j]!.shape b) :
    CappedRankGood row masks level a b r x := by
  obtain ⟨hRank,hCap⟩ := Bool.and_eq_true_iff.mp hc
  obtain ⟨hOrd,hBand⟩ := Bool.and_eq_true_iff.mp hRank
  obtain ⟨q,k,hgood,hklo,hkhi⟩ := checkDonor_sound_witness hOrd hbox hx hS1 hS2
  have hfollow := of_decide_eq_true (Bool.and_eq_true_iff.mp hBand).1
  refine ⟨don.certificate,q,k,hgood,of_decide_eq_true hCap,hfollow,?_⟩
  intro hkeep
  let d := don.certificate
  let z := (k-d.first).toNat
  have hz : d.first+(z:Int)=k := by dsimp [z,d] at *; omega
  have hb : z < (d.last-d.first+1).toNat := by dsimp [z,d] at *; omega
  have hgood' := hgood
  unfold GoodAt at hgood'
  obtain ⟨_,_,_,_,_,_,_,_,_,_,_,_,hql,hqh,_⟩ := hgood'
  rw [← hz]
  exact lower_rank_band hBand hkeep (hv _) hb hql hqh

theorem capped_rank_tree_sound {row : RowData} {masks : RankMasks} {level : Nat}
    {box : Box} {need : List Band} {tree : CoverTree TraceDonor}
    {a b r x : ℝ}
    (hv : ∀ l, validRows (masks l) = true)
    (hc : check (cappedRankDonor row masks level) box need tree = true)
    (hbox : InBox box a b r) (hx : Covers need x)
    (hS1 : Encl sides[row.i]!.shape a) (hS2 : Encl sides[row.j]!.shape b) :
    CappedRankGood row masks level a b r x := by
  let G := fun a b r x => Encl sides[row.i]!.shape a → Encl sides[row.j]!.shape b →
    CappedRankGood row masks level a b r x
  have H := Berstein.AdaptiveBudCoverTree.check_sound (Good := G)
    (fun _ _ _ _ _ _ h hb hx hS1 hS2 => cappedRankDonor_sound hv h hb hx hS1 hS2)
    hbox hx hc
  exact H hS1 hS2

theorem rankBandCheck_mono {row : RowData} {masks : RankMasks} {l u : Nat}
    {d : TraceDonor} (hm : MasksMono masks) (hle : l ≤ u)
    (h : rankBandCheck row masks l d = true) :
    rankBandCheck row masks u d = true := by
  have hf := of_decide_eq_true (Bool.and_eq_true_iff.mp h).1
  have hfu : follow row d < u := lt_of_lt_of_le hf hle
  by_cases hkeep : 0 < cost row d
  · simp only [rankBandCheck,hkeep,if_true,Bool.and_eq_true,decide_eq_true_eq] at h ⊢
    refine ⟨hfu,lt_of_lt_of_le h.2.1 hle,?_⟩
    apply List.all_eq_true.mpr
    intro k hk
    have hl := List.all_eq_true.mp h.2.2 k hk
    exact tableCheck_rows_mono (row := rankRow row masks (l-cost row d))
      (rs := masks (u-cost row d)) (d := d) (k := d.first+k)
      (hm _ _ (Nat.sub_le_sub_right hle _)) hl
  · simp [rankBandCheck,hkeep,hfu]

theorem cappedRankDonor_mono {row : RowData} {masks : RankMasks} {l u : Nat}
    {box : Box} {don : Donated TraceDonor} (hm : MasksMono masks) (hle : l ≤ u)
    (h : cappedRankDonor row masks l box don = true) :
    cappedRankDonor row masks u box don = true := by
  obtain ⟨⟨h1,h2⟩,h3⟩ := (Bool.and_eq_true_iff.mp h).imp_left Bool.and_eq_true_iff.mp
  exact Bool.and_eq_true_iff.mpr ⟨Bool.and_eq_true_iff.mpr ⟨h1,rankBandCheck_mono hm hle h2⟩,
    decide_eq_true ((of_decide_eq_true h3).trans (min_le_min le_rfl (by omega)))⟩

def CappedFirstRankCovers (rows : Array (List (Nat × Nat))) (masks : RankMasks)
    (maxLevel : Nat) : Prop :=
  ∀ id < 1478232, monitoredRow (canonicalRow rows id) = true →
    ∀ l, 0 < l → l ≤ maxLevel → ∀ x : ℝ,
      Covers (canonicalNeed (masks l) id) x →
      ∃ (r : Nat) (need : List Band) (tree : CoverTree TraceDonor),
        0 < r ∧ r ≤ l ∧ Covers need x ∧
        check (cappedRankDonor (canonicalRow rows id) masks r)
          (canonicalBox (canonicalRow rows id) id) need tree = true

def CappedRankLocalSound (rows : Array (List (Nat × Nat))) (masks : RankMasks)
    (maxLevel : Nat) : Prop :=
  ∀ id < 1478232, monitoredRow (canonicalRow rows id) = true →
    ∀ l, 0 < l → l ≤ maxLevel →
      ∀ a b r x : ℝ,
        InBox (canonicalBox (canonicalRow rows id) id) a b r →
        Covers (canonicalNeed (masks l) id) x →
        CappedRankGood (canonicalRow rows id) masks l a b r x

theorem capped_first_rank_local {rows : Array (List (Nat × Nat))} {masks : RankMasks}
    {maxLevel : Nat} (hm : MasksMono masks)
    (hv : ∀ l, validRows (masks l) = true)
    (h : CappedFirstRankCovers rows masks maxLevel) :
    CappedRankLocalSound rows masks maxLevel := by
  intro id hi hmon l hl hmax a b r x hbox hx
  obtain ⟨level,need,tree,_,hle,hneed,hcheck⟩ := h id hi hmon l hl hmax x hx
  exact capped_rank_tree_sound hv
    (cover_check_mono (fun _ _ H => cappedRankDonor_mono hm hle H) hcheck)
    hbox hneed hbox.1 hbox.2.1


#print axioms cappedRankDonor_sound
#print axioms capped_first_rank_local
end Berstein.HazelBranch19
