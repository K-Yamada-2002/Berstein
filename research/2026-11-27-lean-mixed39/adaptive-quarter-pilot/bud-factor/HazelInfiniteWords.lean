import HazelHeightInvariant

namespace Berstein.AdaptiveHazelTraceCheck
open Berstein.AdaptiveHazelPacket
open Berstein.AdaptiveWidthGeometry
open Berstein.AdaptiveBudCoverTree
open HallRay.ContinuedFraction
open Filter
open scoped Topology
noncomputable local instance (p : Prop) : Decidable p := Classical.propDecidable p

def swapPair (w : PairWords) : PairWords := ⟨w.right,w.left⟩
theorem swap_swap (w : PairWords) : swapPair (swapPair w) = w := by cases w; rfl

def PrefixPair (u v : PairWords) : Prop := u.left <+: v.left ∧ u.right <+: v.right

theorem pairRel_prefix {rows : Array (List (Nat × Nat))} {n m : Node} {u v : PairWords}
    (h : PairRel rows n m u v) : PrefixPair u v ∨ PrefixPair u (swapPair v) := by
  unfold PairRel at h
  obtain ⟨d,q,k,_,_,_,_,_,_,_,_,_,_,_,_,_,hv⟩ := h
  rw [hv]
  by_cases hk : k<0
  · left
    simp only [hk,if_true,PrefixPair]
    exact ⟨⟨d.left,rfl⟩,⟨d.right,rfl⟩⟩
  · right
    simp only [hk,if_false,swapPair,PrefixPair]
    exact ⟨⟨d.left,rfl⟩,⟨d.right,rfl⟩⟩

theorem swapped_prefix {u v : PairWords} (h : PrefixPair u v) :
    PrefixPair (swapPair u) (swapPair v) := ⟨h.2,h.1⟩

theorem align_next {u v a : PairWords} (ha : a=u ∨ a=swapPair u)
    (h : PrefixPair u v ∨ PrefixPair u (swapPair v)) :
    PrefixPair a v ∨ PrefixPair a (swapPair v) := by
  rcases ha with rfl|rfl
  · exact h
  · rcases h with h|h
    · exact Or.inr (swapped_prefix h)
    · exact Or.inl (by simpa [swap_swap] using swapped_prefix h)

noncomputable def alignPair (w : Nat → PairWords) : Nat → PairWords
  | 0 => w 0
  | n+1 => if PrefixPair (alignPair w n) (w (n+1)) then w (n+1) else swapPair (w (n+1))

theorem aligned_perm (w : Nat → PairWords) (n : Nat) :
    alignPair w n = w n ∨ alignPair w n = swapPair (w n) := by
  cases n with
  | zero => exact Or.inl rfl
  | succ n =>
    rw [alignPair]
    split
    · exact Or.inl rfl
    · exact Or.inr rfl

theorem aligned_prefix {w : Nat → PairWords}
    (h : ∀ n, PrefixPair (w n) (w (n+1)) ∨ PrefixPair (w n) (swapPair (w (n+1)))) (n : Nat) :
    PrefixPair (alignPair w n) (alignPair w (n+1)) := by
  have H := align_next (aligned_perm w n) (h n)
  rw [alignPair]
  split
  · assumption
  · exact H.resolve_left (by assumption)

theorem aligned_digits {w : Nat → PairWords}
    (h : ∀ n, goodDigits (w n).left ∧ goodDigits (w n).right) :
    ∀ n, goodDigits (alignPair w n).left ∧ goodDigits (alignPair w n).right := by
  intro n
  rcases aligned_perm w n with h1|h1
  · rw [h1]; exact h n
  · rw [h1]; exact ⟨(h n).2,(h n).1⟩

theorem aligned_lengths {w : Nat → PairWords}
    (hl : Tendsto (fun n => (w n).left.length) atTop atTop)
    (hr : Tendsto (fun n => (w n).right.length) atTop atTop) :
    Tendsto (fun n => (alignPair w n).left.length) atTop atTop ∧
    Tendsto (fun n => (alignPair w n).right.length) atTop atTop := by
  have H (k : Nat) : ∀ᶠ n in atTop,
      k ≤ (alignPair w n).left.length ∧ k ≤ (alignPair w n).right.length := by
    filter_upwards [tendsto_atTop.1 hl k,tendsto_atTop.1 hr k] with n h1 h2
    rcases aligned_perm w n with h|h
    · rw [h]; exact ⟨h1,h2⟩
    · rw [h]; exact ⟨h2,h1⟩
  exact ⟨tendsto_atTop.2 (fun k => (H k).mono (fun _ h => h.1)),
    tendsto_atTop.2 (fun k => (H k).mono (fun _ h => h.2))⟩

structure GrowingWord where
  words : Nat → List Nat
  good : ∀ n, goodDigits (words n)
  extendsNext : ∀ n, words n <+: words (n+1)
  growth : Tendsto (fun n => (words n).length) atTop atTop

theorem GrowingWord.prefix_le (g : GrowingWord) {n m : Nat} (h : n ≤ m) :
    g.words n <+: g.words m := by
  induction m, h using Nat.le_induction with
  | base => exact ⟨[],by simp⟩
  | succ m h ih => exact ih.trans (g.extendsNext m)

theorem GrowingWord.long_stage (g : GrowingWord) (k : Nat) : ∃ n, k < (g.words n).length := by
  obtain ⟨N,hN⟩ := eventually_atTop.1 (tendsto_atTop.1 g.growth (k+1))
  exact ⟨N,hN N le_rfl⟩

noncomputable def GrowingWord.stage (g : GrowingWord) (k : Nat) := Classical.choose (g.long_stage k)

noncomputable def GrowingWord.stream (g : GrowingWord) (k : Nat) : PartialQuotient :=
  let n := g.stage k
  let hk := Classical.choose_spec (g.long_stage k)
  ⟨(g.words n)[k]'hk,(g.good n _ (List.getElem_mem hk)).1⟩

theorem GrowingWord.stream_prefix (g : GrowingWord) (n k : Nat) (hk : k < (g.words n).length) :
    (g.stream k).val = (g.words n)[k] := by
  classical
  unfold GrowingWord.stream
  let s := g.stage k
  have hs : k < (g.words s).length := Classical.choose_spec (g.long_stage k)
  change (g.words s)[k]'hs = (g.words n)[k]'hk
  rcases le_total s n with h | h
  · exact (g.prefix_le h).getElem hs
  · exact ((g.prefix_le h).getElem hk).symm

theorem GrowingWord.prefix_map (g : GrowingWord) (n : Nat) :
    ((List.range (g.words n).length).map g.stream) = positiveWord (g.words n) (g.good n) := by
  apply List.ext_getElem
  · simp [positiveWord]
  · intro i h1 h2
    simp only [List.getElem_map,List.getElem_range,positiveWord,List.getElem_attach]
    apply Subtype.ext
    exact g.stream_prefix n i (by simpa using h1)

theorem GrowingWord.approx (g : GrowingWord) (n : Nat) {x : ℝ} (hx : x ∈ Set.Icc (0:ℝ) 1) :
    |value 0 g.stream-wordImage (g.words n) x| ≤ 1/4^((g.words n).length/2) := by
  have H := abs_value_zero_sub_tailMap_prefix_le g.stream (g.words n).length hx
  rw [g.prefix_map n, ← word_eq_tailMap (g.words n) (g.good n)] at H
  exact H

#print axioms aligned_prefix
#print axioms GrowingWord.approx
end Berstein.AdaptiveHazelTraceCheck
