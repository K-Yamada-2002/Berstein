import HazelRankSound
import HazelRankPath

/-! Cumulative ranked masks need not be replayed at every level: a
certificate for an earlier band remains sound at a higher rank when
the cumulative masks enlarge by containing runs. This lets a future
rank replay certify each newly earned band once. -/
namespace Berstein.HazelRankPilot
open Berstein.AdaptiveHazelTraceCheck
open Berstein.AdaptiveHazelPacket
open Berstein.AdaptiveBudCoverTree

def MasksMono (masks : RankMasks) : Prop :=
  ∀ l u, l ≤ u → ∀ (id : Nat) (p : Nat × Nat), p ∈ (masks l)[id]?.getD [] →
    ∃ q : Nat × Nat, q ∈ (masks u)[id]?.getD [] ∧ q.1 ≤ p.1 ∧ p.2 ≤ q.2

theorem tableCheck_rows_mono {row : RowData} {rs : Array (List (Nat × Nat))}
    {d : TraceDonor} {k : Int}
    (H : ∀ (id : Nat) (p : Nat × Nat), p ∈ row.rows[id]?.getD [] →
      ∃ q : Nat × Nat, q ∈ rs[id]?.getD [] ∧ q.1 ≤ p.1 ∧ p.2 ≤ q.2)
    (h : tableCheck row d k = true) :
    tableCheck {row with rows := rs} d k = true := by
  unfold tableCheck at h ⊢
  dsimp only at h ⊢
  obtain ⟨p,hp,hbound⟩ := List.any_eq_true.mp h
  obtain ⟨q,hq,hlo,hhi⟩ := H _ _ hp
  apply List.any_eq_true.mpr
  refine ⟨q,hq,?_⟩
  by_cases hflip : (d.left.length % 2 + if ((if row.sign then 1 else 0)+d.left.length+d.right.length)%2 = 1 ∧ k ≥ 0 then 1 else 0)%2 = 1
  · simp only [hflip,if_true,Bool.and_eq_true,decide_eq_true_eq] at hbound ⊢
    omega
  · simp only [hflip,if_false,Bool.and_eq_true,decide_eq_true_eq] at hbound ⊢
    omega

theorem rankBandCheck_mono {row : RowData} {masks : RankMasks} {l u : Nat}
    {d : TraceDonor} (hm : MasksMono masks) (hle : l ≤ u)
    (h : rankBandCheck row masks l d = true) :
    rankBandCheck row masks u d = true := by
  by_cases hkeep : keepsCycle row d = true
  · simp only [rankBandCheck,hkeep,if_true,Bool.and_eq_true,decide_eq_true_eq] at h ⊢
    refine ⟨lt_of_lt_of_le h.1 hle,?_⟩
    apply List.all_eq_true.mpr
    intro k hk
    have hl := List.all_eq_true.mp h.2 k hk
    have H := tableCheck_rows_mono (row := rankRow row masks (l-cost d))
      (rs := masks (u-cost d)) (d := d) (k := d.first + k)
      (hm _ _ (Nat.sub_le_sub_right hle _)) hl
    exact H
  · simp [rankBandCheck,hkeep]

theorem checkRankDonor_mono {row : RowData} {masks : RankMasks} {l u : Nat}
    {box : Box} {don : Donated TraceDonor} (hm : MasksMono masks) (hle : l ≤ u)
    (h : checkRankDonor row masks l box don = true) :
    checkRankDonor row masks u box don = true := by
  obtain ⟨h1,h2⟩ := Bool.and_eq_true_iff.mp h
  exact Bool.and_eq_true_iff.mpr ⟨h1,rankBandCheck_mono hm hle h2⟩

theorem cover_check_mono {C : Type} {f g : Box → Donated C → Bool}
    (H : ∀ box d, f box d = true → g box d = true)
    {box : Box} {need : List Band} {tree : CoverTree C}
    (h : check f box need tree = true) :
    check g box need tree = true := by
  induction tree generalizing box need with
  | leaf ds =>
    simp only [check,Bool.and_eq_true] at h ⊢
    refine ⟨List.all_eq_true.mpr ?_,h.2⟩
    intro d hd
    exact H box d (List.all_eq_true.mp h.1 d hd)
  | split ds ax k a b iha ihb =>
    simp only [check,Bool.and_eq_true] at h ⊢
    refine ⟨⟨List.all_eq_true.mpr ?_,iha h.1.2⟩,ihb h.2⟩
    intro d hd
    exact H box d (List.all_eq_true.mp h.1.1 d hd)

theorem rank_tree_mono {row : RowData} {masks : RankMasks} {l u : Nat}
    {box : Box} {need : List Band} {tree : CoverTree TraceDonor}
    (hm : MasksMono masks) (hle : l ≤ u)
    (h : check (checkRankDonor row masks l) box need tree = true) :
    check (checkRankDonor row masks u) box need tree = true :=
  cover_check_mono (fun _ _ h => checkRankDonor_mono hm hle h) h

/-- If the current point is covered by its first-rank certificate, the
same tree yields a successor at any later level, with the later rank's
cost bound. No cumulative target replay is necessary for that point. -/
theorem earlier_rank_good {row : RowData} {masks : RankMasks} {l u : Nat}
    {box : Box} {need : List Band} {tree : CoverTree TraceDonor}
    {a b r x : ℝ} (hm : MasksMono masks) (hle : l ≤ u)
    (hv : ∀ l, validRows (masks l) = true)
    (hc : check (checkRankDonor row masks l) box need tree = true)
    (hbox : InBox box a b r) (hx : Covers need x)
    (hS1 : Encl sides[row.i]!.shape a) (hS2 : Encl sides[row.j]!.shape b) :
    RankGood row masks u a b r x :=
  rank_tree_sound hv (rank_tree_mono hm hle hc) hbox hx hS1 hS2

/-- Each point in a cumulative mask belongs to an earlier, accepted
first-rank band. The tree itself checks that band, not the entire
cumulative row. -/
def FirstRankCovers (rows : Array (List (Nat × Nat))) (masks : RankMasks)
    (maxLevel : Nat) : Prop :=
  ∀ id < 1478232, monitoredRow (canonicalRow rows id) = true →
    ∀ l, 0 < l → l ≤ maxLevel → ∀ x : ℝ,
      Covers (canonicalNeed (masks l) id) x →
      ∃ (r : Nat) (need : List Band) (tree : CoverTree TraceDonor),
        0 < r ∧ r ≤ l ∧ Covers need x ∧
        check (checkRankDonor (canonicalRow rows id) masks r)
          (canonicalBox (canonicalRow rows id) id) need tree = true

theorem first_rank_local {rows : Array (List (Nat × Nat))}
    {masks : RankMasks} {maxLevel : Nat} (hm : MasksMono masks)
    (hv : ∀ l, validRows (masks l) = true)
    (h : FirstRankCovers rows masks maxLevel) : RankLocalSound rows masks maxLevel := by
  intro id hi hmon l hl hmax a b r x hbox hx
  obtain ⟨level,need,tree,_,hle,hneed,hcheck⟩ := h id hi hmon l hl hmax x hx
  exact earlier_rank_good hm hle hv hcheck hbox hneed hbox.1 hbox.2.1

theorem infinite_ranked_rows_from_first {rows : Array (List (Nat × Nat))}
    {certs : Array (CoverTree TraceDonor)} {masks : RankMasks} {maxLevel : Nat}
    (hc : checkAll rows certs = true) (hm : MasksMono masks)
    (hv : ∀ l, validRows (masks l) = true)
    (hrank : FirstRankCovers rows masks maxLevel)
    (hfull : FullRankMask rows masks maxLevel)
    (hmax : 0 < maxLevel) {n : RankedNode} (hn : RankedAdmissible rows masks maxLevel n) :
    ∃ seq : Nat → RankedNode, seq 0 = n ∧
      (∀ k, RankedAdmissible rows masks maxLevel (seq k)) ∧
      (∀ k, RankedRel rows (seq k) (seq (k+1))) :=
  infinite_ranked_rows_local hc hv (first_rank_local hm hv hrank) hfull hmax hn

#print axioms tableCheck_rows_mono
#print axioms rank_tree_mono
#print axioms earlier_rank_good
#print axioms first_rank_local
#print axioms infinite_ranked_rows_from_first
end Berstein.HazelRankPilot
