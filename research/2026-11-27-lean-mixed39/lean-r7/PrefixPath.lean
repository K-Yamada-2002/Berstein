import PrefixPathGrowth
import FiniteGuardTree

namespace Berstein.PrefixPath
open HallRay.ContinuedFraction Berstein.GuardTree Berstein.GuardCases

structure Arms where
  left : Word
  right : Word

def Extends (a b : Arms) : Prop :=
  a.left <+: b.left ∧ a.right <+: b.right

def totalLength (a : Arms) : Nat := a.left.length + a.right.length

/-- These hypotheses mention physical cylinders, not the chart's
normalized coordinates. The finite checker must imply them separately. -/
structure Physical (p : Profile) (t : ℝ) (w : Arms) : Prop where
  leftTernary : ∀ d ∈ w.left, d.val ≤ 3
  rightTernary : ∀ d ∈ w.right, d.val ≤ 3
  leftLegal : Avoids p (w.left.map Subtype.val)
  rightLegal : Avoids p (w.right.map Subtype.val)
  ratio : ∃ a b : ℝ, a ∈ Set.Icc 0 1 ∧ b ∈ Set.Icc 0 1 ∧
    Berstein.Normalization.scale w.right b / Berstein.Normalization.scale w.left a
      ∈ Set.Icc (1/25 : ℝ) 25
  inHull : ∃ x y : ℝ, x ∈ Set.Icc 0 1 ∧ y ∈ Set.Icc 0 1 ∧
    3 + tailMap w.left x + tailMap w.right y = t

theorem lower_lengths (w : ℕ → Arms) (h : ∀ n, totalLength (w n) < totalLength (w (n+1))) :
    ∀ n, n ≤ totalLength (w n) := by
  intro n
  induction n with
  | zero => omega
  | succ n ih => have := h n; omega

theorem arbitrarily_long (p : Profile) (t : ℝ) (w : ℕ → Arms)
    (h : ∀ n, Physical p t (w n))
    (grow : ∀ n, totalLength (w n) < totalLength (w (n+1))) (k : ℕ) :
    ∃ n, k ≤ (w n).left.length ∧ k ≤ (w n).right.length := by
  let n := 22 * 4^k + 1
  let q := w n
  have hn : n ≤ q.left.length + q.right.length := lower_lengths w grow n
  have hl := len_le_sum q.left
  have hr := len_le_sum q.right
  have hld := mobius_D_le_C q.left
  have hrd := mobius_D_le_C q.right
  have hlb := (rowSums_le_pow q.left (h n).leftTernary).2
  have hrb := (rowSums_le_pow q.right (h n).rightTernary).2
  obtain ⟨a,b,ha,hb,hab⟩ := (h n).ratio
  obtain ⟨hlr,hrl⟩ := comparable_C q.left q.right ha hb hab
  refine ⟨n,?_⟩
  constructor
  · by_contra! hk
    have hp : 4^q.left.length ≤ 4^k := Nat.pow_le_pow_right (by decide) hk.le
    dsimp [n] at hn
    omega
  · by_contra! hk
    have hp : 4^q.right.length ≤ 4^k := Nat.pow_le_pow_right (by decide) hk.le
    dsimp [n] at hn
    omega

theorem prefix_mono (w : ℕ → Word) (step : ∀ n, w n <+: w (n+1))
    {i j : ℕ} (h : i ≤ j) : w i <+: w j := by
  induction j, h using Nat.le_induction with
  | base => exact List.prefix_refl _
  | succ j h ih => exact ih.trans (step j)

noncomputable def stream (w : ℕ → Word) (long : ∀ k, ∃ n, k < (w n).length)
    (k : ℕ) : PartialQuotient :=
  (w (Classical.choose (long k)))[k]'(Classical.choose_spec (long k))

theorem stream_get (w : ℕ → Word) (step : ∀ n, w n <+: w (n+1))
    (long : ∀ k, ∃ n, k < (w n).length) (n k : ℕ) (hk : k < (w n).length) :
    stream w long k = (w n)[k] := by
  let j := Classical.choose (long k)
  have hj : k < (w j).length := Classical.choose_spec (long k)
  change (w j)[k] = (w n)[k]
  rcases le_total j n with h | h
  · exact (prefix_mono w step h).getElem hj
  · exact ((prefix_mono w step h).getElem hk).symm

theorem stream_pref (w : ℕ → Word) (step : ∀ n, w n <+: w (n+1))
    (long : ∀ k, ∃ n, k < (w n).length) (n : ℕ) :
    pref (stream w long) (w n).length = w n := by
  apply List.ext_getElem (by simp)
  intro k hk h
  simpa [pref] using stream_get w step long n k h

theorem pref_nested (u : ℕ → PartialQuotient) {m n : ℕ} (h : m ≤ n) :
    pref u m <+: pref u n := by
  rw [List.prefix_iff_getElem]
  refine ⟨by simpa,?_⟩
  intro i hi
  simp [pref]

theorem avoids_prefix (p : Profile) {u v : List Nat} (pre : u <+: v)
    (h : Avoids p v) : Avoids p u := by
  intro i hi b hb eq
  have hin : u <+: v := pre
  obtain ⟨s,rfl⟩ := pre
  have hlen : b.length ≤ u.length-i := by
    have := congrArg List.length eq
    simp at this
    omega
  apply h i (by have := hin.length_le; omega) b hb
  rw [List.drop_append_of_le_length hi.le, List.take_append_of_le_length]
  · exact eq
  · simpa

theorem pow_ge_succ (n : ℕ) : (n : ℝ) + 1 ≤ 4^n := by
  induction n with
  | zero => norm_num
  | succ n ih =>
    rw [pow_succ, Nat.cast_succ]
    have hn : (0 : ℝ) ≤ n := by positivity
    nlinarith

theorem realize_path (p : Profile) (t : ℝ) (w : ℕ → Arms)
    (physical : ∀ n, Physical p t (w n))
    (nested : ∀ n, Extends (w n) (w (n+1)))
    (grow : ∀ n, totalLength (w n) < totalLength (w (n+1))) :
    ∃ u v : ℕ → PartialQuotient,
      pref u (w 0).left.length = (w 0).left ∧
      pref v (w 0).right.length = (w 0).right ∧
      (∀ k, (u k).val ≤ 3) ∧ (∀ k, (v k).val ≤ 3) ∧
      (∀ k, Avoids p ((pref u k).map Subtype.val)) ∧
      (∀ k, Avoids p ((pref v k).map Subtype.val)) ∧
      (3 : ℝ) + value 0 u + value 0 v = t := by
  have both := arbitrarily_long p t w physical grow
  have hl (k : ℕ) : ∃ n, k < (w n).left.length := by
    obtain ⟨n,h,_⟩ := both (k+1); exact ⟨n, by omega⟩
  have hr (k : ℕ) : ∃ n, k < (w n).right.length := by
    obtain ⟨n,_,h⟩ := both (k+1); exact ⟨n, by omega⟩
  let u := stream (fun n => (w n).left) hl
  let v := stream (fun n => (w n).right) hr
  have ul (n : ℕ) : pref u (w n).left.length = (w n).left :=
    stream_pref _ (fun n => (nested n).1) hl n
  have vr (n : ℕ) : pref v (w n).right.length = (w n).right :=
    stream_pref _ (fun n => (nested n).2) hr n
  refine ⟨u,v,ul 0,vr 0,?_,?_,?_,?_,?_⟩
  · intro k
    obtain ⟨n,hk⟩ := hl k
    rw [show u k = (w n).left[k] from stream_get _ (fun n => (nested n).1) hl n k hk]
    exact (physical n).leftTernary _ (List.getElem_mem hk)
  · intro k
    obtain ⟨n,hk⟩ := hr k
    rw [show v k = (w n).right[k] from stream_get _ (fun n => (nested n).2) hr n k hk]
    exact (physical n).rightTernary _ (List.getElem_mem hk)
  · intro k
    obtain ⟨n,h,_⟩ := both k
    apply avoids_prefix p ((pref_nested u h).map _)
    rw [ul]
    exact (physical n).leftLegal
  · intro k
    obtain ⟨n,_,h⟩ := both k
    apply avoids_prefix p ((pref_nested v h).map _)
    rw [vr]
    exact (physical n).rightLegal
  · set e : ℝ := 3 + value 0 u + value 0 v - t
    have bound (k : ℕ) : |e| ≤ 2 / (k + 1 : ℝ) := by
      obtain ⟨n,hu,hv⟩ := both (2*k)
      obtain ⟨x,y,hx,hy,he⟩ := (physical n).inHull
      have El := value_zero_eq_tailMap_prefix u (w n).left.length
      have Er := value_zero_eq_tailMap_prefix v (w n).right.length
      change value 0 u = tailMap (pref u _) _ at El
      change value 0 v = tailMap (pref v _) _ at Er
      rw [ul] at El
      rw [vr] at Er
      have Bl := abs_tailMap_le_cylinder (w n).left
        (value_zero_mem_Icc (fun i => u ((w n).left.length+i))) hx
      have Br := abs_tailMap_le_cylinder (w n).right
        (value_zero_mem_Icc (fun i => v ((w n).right.length+i))) hy
      rw [← El] at Bl
      rw [← Er] at Br
      have q (m : Nat) (hm : 2*k ≤ m) : 1 / (4 : ℝ)^(m/2) ≤ 1/(k+1 : ℝ) := by
        apply one_div_le_one_div_of_le (by positivity)
        exact (pow_ge_succ k).trans (pow_le_pow_right₀ (by norm_num) (by omega))
      have H := abs_add_le (value 0 u - tailMap (w n).left x) (value 0 v - tailMap (w n).right y)
      have eq : e = (value 0 u - tailMap (w n).left x) +
          (value 0 v - tailMap (w n).right y) := by dsimp [e]; linarith
      rw [eq]
      calc
        _ ≤ _ := H
        _ ≤ 1/(k+1 : ℝ)+1/(k+1 : ℝ) := add_le_add (Bl.trans (q _ hu)) (Br.trans (q _ hv))
        _ = _ := by ring
    by_contra! H
    have he : 0 < |e| := abs_pos.mpr (sub_ne_zero.mpr H)
    obtain ⟨k,hk⟩ := exists_nat_gt (2/|e|)
    have xx := (le_div_iff₀ (show 0 < (k : ℝ)+1 by positivity)).mp (bound k)
    have yy := (div_lt_iff₀ he).mp hk
    nlinarith

/-- The only search hypothesis is a closed move system in physical coordinates.
No fairness requirement is imposed: strict total-length growth and the ratio
bound force growth of both arms. -/
theorem realize_of_closed (p : Profile) (t : ℝ) (root : Arms)
    {σ : Type} (S : σ → Prop) (words : σ → Arms)
    (entry : ∃ s, S s ∧ words s = root)
    (physical : ∀ s, S s → Physical p t (words s))
    (step : ∀ s, S s → ∃ z, S z ∧ Extends (words s) (words z) ∧
      totalLength (words s) < totalLength (words z)) :
    ∃ u v : ℕ → PartialQuotient,
      pref u root.left.length = root.left ∧ pref v root.right.length = root.right ∧
      (∀ k, (u k).val ≤ 3) ∧ (∀ k, (v k).val ≤ 3) ∧
      (∀ k, Avoids p ((pref u k).map Subtype.val)) ∧
      (∀ k, Avoids p ((pref v k).map Subtype.val)) ∧
      (3 : ℝ) + value 0 u + value 0 v = t := by
  classical
  obtain ⟨s,hs,eq⟩ := entry
  let next (a : {s // S s}) : {s // S s} :=
    ⟨Classical.choose (step a.val a.property), (Classical.choose_spec (step a.val a.property)).1⟩
  let path : ℕ → {s // S s} := Nat.rec ⟨s,hs⟩ (fun _ a => next a)
  have move (n : ℕ) := (Classical.choose_spec (step (path n).val (path n).property)).2
  have r := realize_path p t (fun n => words (path n).val)
    (fun n => physical _ (path n).property) (fun n => (move n).1) (fun n => (move n).2)
  change words (path 0).val = root at eq
  rw [eq] at r
  exact r

#print axioms arbitrarily_long
#print axioms realize_path
#print axioms realize_of_closed
end Berstein.PrefixPath
