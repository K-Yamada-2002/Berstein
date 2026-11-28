import Mixed39SpliceIndex
import Mixed39FiniteGuard

namespace Berstein.Mixed39.Splice
open HallRay.ContinuedFraction
open Guard
open Filter
open Berstein.Mixed39.Cell4 (box ternary_mem)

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

/-- Exact 1751/400 bound at an unmarked position with a legal radius-six window. -/
theorem oneSidedHeight_unmarked (s : Nat → PartialQuotient) (hs : ∀ k, (s k).val ≤ 3)
    (n : Nat) (hn : 8 ≤ n)
    (legal : hasBan ((natPrefix (backward s n) 6).reverse ++
      (s n).val :: natPrefix (forward s n) 6) = false) :
    oneSidedHeight s n ≤ (cutoff : ℝ) := by
  let u := backward s n
  let v := forward s n
  have hh : ∀ i, (u i).val ≤ 3 := fun i => hs _
  have hv : ∀ i, (v i).val ≤ 3 := fun i => hs _
  have hx : box.mem (exposedFold (fun k => u (6+k)) (n-6) 0) := by
    apply finite_backward_box
    · intro d hd
      obtain ⟨i,hi,rfl⟩ := List.mem_map.mp hd
      exact hh _
    · simp only [List.length_map,List.length_range]
      omega
  have hy := ternary_mem (fun k => v (6+k)) (fun _ => hv _)
  have h := residual_window_height u v (s n) _ _ hh hv (hs n) hx hy legal
  have hback : exposedFold u n 0 = exposedFold u 6 (exposedFold (fun k => u (6+k)) (n-6) 0) := by
    conv_lhs => rw [show n = 6+(n-6) by omega, exposed_split]
  have hforward : value 0 v = exposedFold v 6 (value 0 (fun k => v (6+k))) :=
    value_zero_eq_tailMap_prefix v 6
  change (s n).val + exposedFold u n 0 + value 0 v ≤ _
  rw [hback,hforward]
  exact h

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

/-- Analytic endgame, conditional only on the symbolic window dichotomy
and central-mark matching. No invocation of topological spectral closedness. -/
theorem splice_limsup_of_windows (s u v : Nat → PartialQuotient) (d : PartialQuotient)
    (t : ℝ) (hs : ∀ i, (s i).val ≤ 3)
    (hc : (d.val : ℝ) + value 0 u + value 0 v = t)
    (ht : (cutoff : ℝ) ≤ t)
    (windows : ∀ N ≥ 6, ∀ n ≥ start N + N,
      (hasBan ((natPrefix (backward s n) 6).reverse ++ (s n).val ::
         natPrefix (forward s n) 6) = false) ∨
      ∃ e w z, Matches s n N e w z ∧ (e.val : ℝ)+value 0 w+value 0 z ≤ t)
    (central : ∀ N k, N ≤ radius k → Matches s (mark k) N d u v) :
    Filter.limsup (oneSidedHeight s) atTop = t := by
  apply eventual_limsup_eq _ t 1 5 (fun n => (oneSidedHeight_bounds s hs n).1)
    (fun n => (oneSidedHeight_bounds s hs n).2)
  · intro ε hε
    obtain ⟨N,hN,herr⟩ := radius_error_small ε hε
    refine ⟨start N+N,?_⟩
    intro n hn
    rcases windows N hN n hn with hlegal | ⟨e,w,z,⟨h₁,h₂,h₃⟩,hbd⟩
    · have hn8 : 8 ≤ n := by have := self_le_start N; omega
      have h := oneSidedHeight_unmarked s hs n hn8 hlegal
      linarith
    · have h := oneSidedHeight_cmp s n N w z e (by omega) h₁ h₂ h₃
      have hhi := (abs_le.mp h).2
      linarith
  · intro ε hε
    obtain ⟨N,_,herr⟩ := radius_error_small ε hε
    refine ⟨N,?_⟩
    intro k hk
    have hr : N ≤ radius k := by unfold radius; omega
    obtain ⟨h₁,h₂,h₃⟩ := central N k hr
    have h := oneSidedHeight_cmp s (mark k) N u v d (hk.trans (mark_ge k)) h₁ h₂ h₃
    have hlo := (abs_le.mp h).1
    linarith

end Berstein.Mixed39.Splice
#print axioms Berstein.Mixed39.Splice.oneSidedHeight_unmarked
#print axioms Berstein.Mixed39.Splice.oneSidedHeight_cmp

#print axioms Berstein.Mixed39.Splice.splice_limsup_of_windows
