import AdaptivePhysicalSample
import HallRay.ContinuedFraction.Basic

namespace Berstein.AdaptiveQuarter
open Berstein QBounds HallRay.ContinuedFraction

set_option maxRecDepth 50000
set_option maxHeartbeats 12000000

def periodicNat (p : PeriodDigits) (i : Nat) : Nat :=
  (p.pre[i]?).getD ((p.period[(i - p.pre.length) % p.period.length]?).getD 1)

def ternaryDigit (n : ℕ) : PartialQuotient :=
  ⟨if 1 ≤ n ∧ n ≤ 3 then n else 1, by split <;> omega⟩

theorem ternaryDigit_le (n : ℕ) : (ternaryDigit n).val ≤ 3 := by
  change (if 1 ≤ n ∧ n ≤ 3 then n else 1) ≤ 3
  split <;> omega

def periodStream (p : PeriodDigits) (n : ℕ) : PartialQuotient :=
  ternaryDigit (periodicNat p n)

noncomputable def periodValue (p : PeriodDigits) : ℝ :=
  value 0 (periodStream p)

theorem tailMap_nat (w : Word) (x : ℝ) :
    tailMap w x = prefixValue (w.map Subtype.val) x := by
  induction w with
  | nil => rfl
  | cons d w ih =>
    simp only [tailMap_cons, List.map_cons, prefixValue, ih]
    rw [add_comm]

theorem value_nat_prefix (u : ℕ → PartialQuotient) (n : ℕ) :
    value 0 u = prefixValue ((List.range n).map fun i => (u i).val)
      (value 0 (fun k => u (n+k))) := by
  rw [value_zero_eq_tailMap_prefix u n, tailMap_nat, List.map_map]
  rfl

/-- The residual bound applies to every infinite ternary tail, not just to
    the 52-digit table entries. Two actual digits suffice. -/
theorem ternary_value_mem (u : ℕ → PartialQuotient)
    (hu : ∀ i, (u i).val ≤ 3) : suffixBounds.mem (value 0 u) := by
  rw [value_nat_prefix u 2]
  change suffixBounds.mem (1 / (1 / (value 0 (fun k => u (2+k)) + (u 1).val) + (u 0).val))
  have hv := value_zero_mem_Icc (fun k => u (2+k))
  have h0 : (1 : ℝ) ≤ (u 0).val := by exact_mod_cast (u 0).property
  have h1 : (1 : ℝ) ≤ (u 1).val := by exact_mod_cast (u 1).property
  have h0' : ((u 0).val : ℝ) ≤ 3 := by exact_mod_cast hu 0
  have h1' : ((u 1).val : ℝ) ≤ 3 := by exact_mod_cast hu 1
  let s : ℝ := value 0 (fun k => u (2+k)) + (u 1).val
  have hs : 1 ≤ s := by dsimp [s]; linarith [hv.1]
  have hs' : s ≤ 4 := by dsimp [s]; linarith [hv.2]
  have hir : (1 : ℝ)/4 ≤ 1/s := one_div_le_one_div_of_le (by linarith) hs'
  have hir' : (1 : ℝ)/s ≤ 1 := by simpa using one_div_le_one_div_of_le (by norm_num : (0 : ℝ) < 1) hs
  have lo : (5/4 : ℝ) ≤ 1/s + (u 0).val := by linarith
  have hi : (1 : ℝ)/s + (u 0).val ≤ 4 := by linarith
  change (↑suffixBounds.lo : ℝ) ≤ 1/(1/s+(u 0).val) ∧ 1/(1/s+(u 0).val) ≤ (↑suffixBounds.hi : ℝ)
  constructor
  · norm_num [suffixBounds]
    simpa only [one_div] using one_div_le_one_div_of_le (by linarith) hi
  · norm_num [suffixBounds]
    simpa using one_div_le_one_div_of_le (by norm_num : (0 : ℝ) < 5/4) lo

def PeriodDigits.prefixMatches (p : PeriodDigits) : Prop :=
  (List.range 52).map (fun i => (periodStream p i).val) = tailWord p

instance (p : PeriodDigits) : Decidable p.prefixMatches :=
  inferInstanceAs (Decidable ((List.range 52).map (fun i => (periodStream p i).val) = tailWord p))

theorem periodValue_decompose {p : PeriodDigits} (h : p.prefixMatches) :
    ∃ r, suffixBounds.mem r ∧ periodValue p = prefixValue (tailWord p) r := by
  refine ⟨value 0 (fun k => periodStream p (52+k)), ternary_value_mem _ (fun _ => ternaryDigit_le _), ?_⟩
  rw [periodValue, value_nat_prefix (periodStream p) 52, h]

def dictionaryOK (p : Option PeriodDigits) : Bool :=
  match p with
  | none => true
  | some q => decide q.prefixMatches

theorem tailDictionary_checked :
    (List.range 77).all (fun i => dictionaryOK (tailDigits i)) = true := by decide +kernel

noncomputable def physicalTail (i : ℕ) : ℝ :=
  match tailDigits i with
  | none => 0
  | some p => periodValue p

theorem physicalTail_conforms (i : ℕ) : tailConforms i (physicalTail i) := by
  rcases h : tailDigits i with _ | p
  · norm_num [tailConforms, physicalTail, h, QBounds.mem]
  have hi : i < 77 := by
    by_contra! hn
    obtain ⟨k, hk⟩ : ∃ k, i = k + 77 := ⟨i-77, by omega⟩
    subst i
    change none = some p at h
    contradiction
  have hd := (List.all_eq_true.mp tailDictionary_checked) i (List.mem_range.mpr hi)
  rw [h] at hd
  simpa only [tailConforms, physicalTail, h] using
    (periodValue_decompose (of_decide_eq_true hd))

noncomputable def physicalChild (i : ℕ) : ℝ :=
  match derivMove i with
  | none => 0
  | some m => periodValue m.child

def Hop.childPrefixesOK (h : Hop) : Bool :=
  [h.lm, h.rm].all fun j => match derivMove j with
    | none => false
    | some m => decide m.child.prefixMatches

theorem childDictionary_checked :
    samples.all (fun p => p.hops.all Hop.childPrefixesOK) = true := by decide +kernel

theorem conformingChildren {p : Piece} (hp : p ∈ samples) {h : Hop} (hh : h ∈ p.hops)
    {i : ℕ} (hi : i ∈ [h.lm,h.rm]) :
    childConforms i (physicalChild i) := by
  have a := (List.all_eq_true.mp ((List.all_eq_true.mp childDictionary_checked) p hp)) h hh
  have hd := (List.all_eq_true.mp a) i hi
  cases hm : derivMove i with
  | none => simp [hm] at hd
  | some m =>
    simp only [hm] at hd
    simpa only [childConforms, physicalChild, hm] using
      periodValue_decompose (of_decide_eq_true hd)

#print axioms ternary_value_mem
#print axioms physicalTail_conforms
#print axioms conformingChildren
end Berstein.AdaptiveQuarter
