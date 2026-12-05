import FiniteGuardTree
import Mathlib.Order.LiminfLimsup

namespace Berstein.Splice20
open HallRay.ContinuedFraction Filter Berstein.GuardTree Berstein.GuardCases

def radius (k : Nat) : Nat := 20 + 2*k
def blockLength (k : Nat) : Nat := 2 * radius k + 16
def start (k : Nat) : Nat := 2*k*k + 54*k
def mark (k : Nat) : Nat := start k + radius k + 1

theorem start_succ (k : Nat) : start (k+1) = start k + blockLength k := by
  unfold start blockLength radius
  ring

theorem mark_gap (k : Nat) : mark (k+1) = mark k + (4*k + 58) := by
  rw [mark, start_succ]
  unfold mark blockLength radius
  omega

theorem mark_ge (k : Nat) : k ≤ mark k := by
  unfold mark start radius
  omega

noncomputable def exposedFold (u : Nat → PartialQuotient) (i : Nat) (x : ℝ) : ℝ :=
  tailMap ((List.range i).map u) x

theorem exposed_split (u : Nat → PartialQuotient) (i j : Nat) (x : ℝ) :
    exposedFold u (i+j) x = exposedFold u i (exposedFold (fun k => u (i+k)) j x) := by
  simp [exposedFold, List.range_add, List.map_map, Function.comp_def, tailMap_append]

def backward (s : Nat → PartialQuotient) (n k : Nat) : PartialQuotient :=
  s (n - 1 - k)

def forward (s : Nat → PartialQuotient) (n k : Nat) : PartialQuotient :=
  s (n + 1 + k)

noncomputable def oneSidedHeight (s : Nat → PartialQuotient) (n : Nat) : ℝ :=
  (s n).val + exposedFold (backward s n) n 0 + value 0 (forward s n)

theorem reverse_backward (s : Nat → PartialQuotient) (n : Nat) :
    (List.range n).map (backward s n) = ((List.range n).map s).reverse := by
  apply List.ext_getElem (by simp)
  intro i hi hj
  simp [backward]

theorem oneSidedHeight_bounds (s : Nat → PartialQuotient)
    (hs : ∀ k, (s k).val ≤ 3) (n : Nat) :
    1 ≤ oneSidedHeight s n ∧ oneSidedHeight s n ≤ 5 := by
  have h₀ : (1 : ℝ) ≤ (s n).val := by exact_mod_cast (s n).property
  have h₁ : ((s n).val : ℝ) ≤ 3 := by exact_mod_cast hs n
  have hb := tailMap_mem_Icc ((List.range n).map (backward s n)) (by norm_num : (0:ℝ) ∈ Set.Icc 0 1)
  have hf := value_zero_mem_Icc (forward s n)
  simp only [oneSidedHeight, exposedFold]
  exact ⟨by linarith [hb.1,hf.1], by linarith [hb.2,hf.2]⟩

/-- When the exposed words match, the actual finite backward tail and
infinite forward tail together differ from a two-sided reference by at most
the sum of the two common cylinder diameters. -/
theorem oneSidedHeight_cmp (s : Nat → PartialQuotient) (n N : Nat)
    (u v : Nat → PartialQuotient) (d : PartialQuotient) (hn : N ≤ n) (hc : s n = d)
    (hb : (List.range N).map (backward s n) = (List.range N).map u)
    (hf : (List.range N).map (forward s n) = (List.range N).map v) :
    |oneSidedHeight s n - ((d.val : ℝ) + value 0 u + value 0 v)| ≤ 2 / 4^(N/2) := by
  let x := exposedFold (fun k => backward s n (N+k)) (n-N) 0
  have hx : x ∈ Set.Icc (0 : ℝ) 1 := tailMap_mem_Icc _ (by norm_num)
  have ha := abs_value_zero_sub_tailMap_prefix_le u N hx
  have hv := abs_value_zero_sub_le_of_common_prefix (forward s n) v N hf
  have hback : exposedFold (backward s n) n 0 = exposedFold (backward s n) N x := by
    dsimp only [x]
    rw [← exposed_split, show N+(n-N)=n by omega]
  rw [oneSidedHeight,hc,hback]
  simp only [exposedFold,hb]
  have hrew : (d.val : ℝ) + tailMap ((List.range N).map u) x + value 0 (forward s n) -
      ((d.val : ℝ) + value 0 u + value 0 v) =
        (tailMap ((List.range N).map u) x - value 0 u) + (value 0 (forward s n) - value 0 v) := by ring
  rw [hrew]
  have ha' := abs_add_le (tailMap ((List.range N).map u) x - value 0 u) (value 0 (forward s n) - value 0 v)
  rw [abs_sub_comm (tailMap ((List.range N).map u) x) (value 0 u)] at ha'
  refine ha'.trans ((add_le_add ha hv).trans ?_)
  ring_nf
  exact le_rfl

def Matches (s : Nat → PartialQuotient) (n N : Nat)
    (d : PartialQuotient) (u v : Nat → PartialQuotient) : Prop :=
  s n = d ∧
  (List.range N).map (backward s n) = (List.range N).map u ∧
  (List.range N).map (forward s n) = (List.range N).map v

theorem radius_error_small (ε : ℝ) (hε : 0 < ε) :
    ∃ N ≥ 6, (2 : ℝ)/4^(N/2) < ε := by
  obtain ⟨k,hk⟩ := exists_pow_lt_of_lt_one (show 0 < ε/2 by linarith)
    (by norm_num : (1/4 : ℝ) < 1)
  refine ⟨2*(k+3),by omega,?_⟩
  have hle : (1/4 : ℝ)^(k+3) ≤ (1/4 : ℝ)^k :=
    pow_le_pow_of_le_one (by norm_num) (by norm_num) (by omega)
  have h := hle.trans_lt hk
  rw [show 2*(k+3)/2=k+3 by omega]
  have hh : (2 : ℝ)/4^(k+3) = 2 * (1/4 : ℝ)^(k+3) := by
    rw [one_div_pow, div_eq_mul_inv, one_div]
  rw [hh]
  linarith


theorem eventual_limsup_eq (U : Nat → ℝ) (t : ℝ) (a b : ℝ)
    (hlo : ∀ n, a ≤ U n) (hhi : ∀ n, U n ≤ b)
    (upper : ∀ ε > 0, ∃ n₀, ∀ n ≥ n₀, U n ≤ t + ε)
    (marks : ∀ ε > 0, ∃ k₀, ∀ k ≥ k₀, t - ε ≤ U (mark k)) :
    Filter.limsup U atTop = t := by
  have hbounded : atTop.IsBoundedUnder (· ≤ ·) U :=
    ⟨b, by rw [Filter.eventually_map]; exact Filter.Eventually.of_forall hhi⟩
  have hcobounded : atTop.IsCoboundedUnder (· ≤ ·) U :=
    Filter.IsBoundedUnder.isCoboundedUnder_le ⟨a, by rw [Filter.eventually_map]; exact Filter.Eventually.of_forall hlo⟩
  apply le_antisymm
  · refine (Filter.limsup_le_iff' hcobounded hbounded).2 ?_
    intro y hy
    obtain ⟨n,hn⟩ := upper (y-t) (by linarith)
    exact Filter.eventually_atTop.2 ⟨n,fun i hi => by linarith [hn i hi]⟩
  · refine (Filter.le_limsup_iff' hcobounded hbounded).2 ?_
    intro y hy
    obtain ⟨k,hk⟩ := marks (t-y) (by linarith)
    rw [Filter.frequently_atTop]
    intro n
    let j := max n k
    have hjn : n ≤ j := le_max_left _ _
    have hjk : k ≤ j := le_max_right _ _
    exact ⟨mark j,hjn.trans (mark_ge j),by linarith [hk j hjk]⟩



/-- Use only the observed prefixes of the totalized backward stream. The
error from replacing a finite tail by that totalized stream vanishes. -/
theorem oneSidedHeight_le_of_receipt (p : Profile) (s : Nat → PartialQuotient)
    (hs : ∀ i, (s i).val ≤ 3) (n : Nat) (hc : (s n).val = 3)
    (ctr : Option Int) (enc : String) (receipt : replay p ctr enc = true)
    (legal : ∀ i ≤ 20, ∀ j ≤ 20,
      impossible p ctr (pref (backward s n) i) (pref (forward s n) j) = false) :
    oneSidedHeight s n ≤ (p.cap : ℝ) + 2 / 4^(n/2) := by
  have h := replay_sound p ctr enc receipt (backward s n) (forward s n)
    (fun _ ↦ hs _) (fun _ ↦ hs _) legal
  have he := oneSidedHeight_cmp s n n (backward s n) (forward s n) (s n)
    le_rfl rfl rfl rfl
  have hu := (abs_le.mp he).2
  rw [hc] at hu
  linarith

theorem mark_strict : StrictMono mark := by
  apply strictMono_nat_of_lt_succ
  intro k
  rw [mark_gap]
  omega

theorem error_antitone {n N : Nat} (h : N ≤ n) :
    (2 : ℝ) / 4^(n/2) ≤ 2 / 4^(N/2) := by
  apply div_le_div_of_nonneg_left (by norm_num) (by positivity)
  exact pow_le_pow_right₀ (by norm_num) (by omega)

/-- Analytic endgame for the shared splice, conditional on the symbolic
construction. No need for a new finite backward-tail soundness checker. -/
theorem limsup_of_guard_receipts
    (p : Profile) (s u v : Nat → PartialQuotient) (d : PartialQuotient)
    (hs : ∀ i, (s i).val ≤ 3)
    (hcap : (18 / 5 : ℚ) ≤ p.cap)
    (t : ℝ) (ht : (p.cap : ℝ) ≤ t)
    (hcenter : (d.val : ℝ) + value 0 u + value 0 v = t)
    (central : ∀ N k, N ≤ radius k → Matches s (mark k) N d u v)
    (other : ∃ n₀ : Nat, ∀ n ≥ n₀, (∀ k, n ≠ mark k) → (s n).val = 3 →
      ∃ (ctr : Option Int) (enc : String), replay p ctr enc = true ∧
        ∀ i ≤ 20, ∀ j ≤ 20,
          impossible p ctr (pref (backward s n) i) (pref (forward s n) j) = false) :
    Filter.limsup (oneSidedHeight s) atTop = t := by
  apply eventual_limsup_eq _ t 1 5 (fun n ↦ (oneSidedHeight_bounds s hs n).1)
    (fun n ↦ (oneSidedHeight_bounds s hs n).2)
  · intro ε hε
    obtain ⟨N, _, hN⟩ := radius_error_small ε hε
    obtain ⟨n₀, hn₀⟩ := other
    refine ⟨max (mark N) n₀, ?_⟩
    intro n hn
    have hnN : N ≤ n := (mark_ge N).trans ((le_max_left _ _).trans hn)
    by_cases hm : ∃ k, n = mark k
    · obtain ⟨k, rfl⟩ := hm
      have hk : N ≤ k := by
        apply mark_strict.le_iff_le.mp
        exact (le_max_left _ _).trans hn
      have hr : N ≤ radius k := by unfold radius; omega
      obtain ⟨a,b,c⟩ := central N k hr
      have hu := (abs_le.mp (oneSidedHeight_cmp s (mark k) N u v d hnN a b c)).2
      linarith
    · have hnmark : ∀ k, n ≠ mark k := fun k h ↦ hm ⟨k,h⟩
      by_cases hc : (s n).val = 3
      · obtain ⟨ctr,enc,rec,legal⟩ := hn₀ n ((le_max_right _ _).trans hn) hnmark hc
        have hu := oneSidedHeight_le_of_receipt p s hs n hc ctr enc rec legal
        linarith [error_antitone hnN]
      · have h₂ : (s n).val ≤ 2 := by have := hs n; omega
        have h₂R : ((s n).val : ℝ) ≤ 2 := by exact_mod_cast h₂
        have hL := (Berstein.UnrestrictedTail.ternaryTail_mem (backward s n) (fun _ ↦ hs _)).2
        have hR := (Berstein.UnrestrictedTail.ternaryTail_mem (forward s n) (fun _ ↦ hs _)).2
        have hcmp := (abs_le.mp (oneSidedHeight_cmp s n n (backward s n) (forward s n) (s n)
          le_rfl rfl rfl rfl)).2
        have hp : (((18 / 5 : ℚ) : ℝ)) ≤ (p.cap : ℝ) := by exact_mod_cast hcap
        push_cast at hp
        linarith [error_antitone hnN]
  · intro ε hε
    obtain ⟨N, _, hN⟩ := radius_error_small ε hε
    refine ⟨N, ?_⟩
    intro k hk
    obtain ⟨a,b,c⟩ := central N k (by unfold radius; omega)
    have hl := (abs_le.mp (oneSidedHeight_cmp s (mark k) N u v d (hk.trans (mark_ge k)) a b c)).1
    linarith

#print axioms oneSidedHeight_le_of_receipt
#print axioms limsup_of_guard_receipts
end Berstein.Splice20
