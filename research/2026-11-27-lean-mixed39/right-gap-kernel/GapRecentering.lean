import Berstein.Markov

namespace Berstein.GapRecentering
open HallRay.ContinuedFraction
open scoped Topology

/-- Continued-fraction evaluation is continuous on streams over any discrete
alphabet, for any map from that alphabet to positive partial quotients. -/
private theorem continuous_cfValue {A : Type*} [TopologicalSpace A] [DiscreteTopology A]
    (digit : A → PartialQuotient) :
    Continuous (fun u : ℕ → A => value 0 (fun n => digit (u n))) := by
  apply continuous_iff_continuousAt.mpr
  intro u
  apply Metric.continuousAt_iff'.mpr
  intro ε hε
  obtain ⟨k, hk⟩ := exists_pow_lt_of_lt_one hε (by norm_num : (1 / 4 : ℝ) < 1)
  let S : Set (ℕ → A) := {v | ∀ i : Fin (2*k), v i = u i}
  have hS : IsOpen S := by
    change IsOpen {v : ℕ → A | ∀ i : Fin (2*k), v i = u i}
    simp only [Set.setOf_forall]
    apply isOpen_iInter_of_finite
    intro i
    change IsOpen ((fun v : ℕ → A => v i) ⁻¹' {u i})
    exact (isOpen_discrete {u i}).preimage (continuous_apply (i : ℕ))
  have hneigh : S ∈ 𝓝 u := hS.mem_nhds (fun _ => rfl)
  filter_upwards [hneigh] with v hv
  have hpref : (List.range (2 * k)).map (fun n => digit (v n)) =
      (List.range (2 * k)).map (fun n => digit (u n)) := by
    apply List.map_congr_left
    intro i hi
    rw [hv ⟨i, List.mem_range.mp hi⟩]
  have hbound := abs_value_zero_sub_le_of_common_prefix
    (fun n => digit (v n)) (fun n => digit (u n)) (2 * k) hpref
  rw [Real.dist_eq]
  apply hbound.trans_lt
  simpa only [Nat.mul_div_cancel_left _ (by omega : 0 < 2), one_div_pow] using hk



/-- Reindex a word without changing its set of local heights. -/
def shift (A : BiSequence) (k : ℤ) : BiSequence := fun i => A (i+k)

theorem local_shift (A : BiSequence) (k n : ℤ) :
    localValue (shift A k) n = localValue A (n+k) := by
  unfold localValue leftDigits rightDigits shift
  rw [show (fun j : ℕ => A (n - (j : ℤ) - 1 + k)) =
    (fun j : ℕ => A (n+k-(j : ℤ)-1)) by funext j; congr 1; omega]
  rw [show (fun j : ℕ => A (n + (j : ℤ) + 1 + k)) =
    (fun j : ℕ => A (n+k+(j : ℤ)+1)) by funext j; congr 1; omega]

theorem continuous_local (n : ℤ) :
    Continuous (fun A : BiSequence => localValue A n) := by
  have hl : Continuous (fun A : BiSequence => leftDigits A n) :=
    continuous_pi fun i => continuous_apply _
  have hr : Continuous (fun A : BiSequence => rightDigits A n) :=
    continuous_pi fun i => continuous_apply _
  have hd : Continuous (fun A : BiSequence => ((A n).val : ℝ)) :=
    (continuous_of_discreteTopology (f := fun a : PartialQuotient => (a.val : ℝ))).comp
      (continuous_apply n)
  have hleft : Continuous (fun A : BiSequence => value 0 (leftDigits A n)) :=
    (continuous_cfValue id).comp hl
  have hright : Continuous (fun A : BiSequence => value 0 (rightDigits A n)) :=
    (continuous_cfValue id).comp hr
  unfold localValue
  exact (hd.fun_add hleft).fun_add hright

def capped (B : ℕ) (t : ℝ) : Set BiSequence :=
  {A | (∀ i, (A i).val ≤ B) ∧ ∀ i, localValue A i ≤ t}

theorem isCompact_capped (B : ℕ) (t : ℝ) : IsCompact (capped B t) := by
  have hf : Set.Finite {a : PartialQuotient | a.val ≤ B} :=
    (Set.finite_Iic B).preimage (fun _ _ _ _ h => Subtype.ext h)
  have hp : IsCompact {A : BiSequence | ∀ i, (A i).val ≤ B} :=
    isCompact_pi_infinite (fun _ => hf.isCompact)
  have hc : IsClosed {A : BiSequence | ∀ i, localValue A i ≤ t} := by
    simp only [Set.setOf_forall]
    exact isClosed_iInter (fun i => isClosed_le (continuous_local i) continuous_const)
  exact hp.inter_right hc

/-- Every Markov value below the next integer has a centered representative
over the bounded alphabet, without assuming the original supremum is attained. -/
theorem centered_of_mem {t : ℝ} {B : ℕ} (ht : t ∈ markovSpectrum)
    (hB : t < (B : ℝ) + 1) :
    ∃ C : BiSequence, (∀ i, (C i).val ≤ B) ∧
      (∀ i, localValue C i ≤ t) ∧ localValue C 0 = t := by
  obtain ⟨A, hb, he⟩ := ht
  have hA (i : ℤ) : localValue A i ≤ t := by rw [he]; exact le_ciSup hb i
  have hD (i : ℤ) : (A i).val ≤ B := by
    by_contra! hi
    have hle : B + 1 ≤ (A i).val := by omega
    have hle' : (B : ℝ) + 1 ≤ ((A i).val : ℝ) := by exact_mod_cast hle
    exact (not_le_of_gt hB) (hle'.trans ((digit_le_localValue A i).trans (hA i)))
  have hmem (i : ℤ) : shift A i ∈ capped B t := by
    exact ⟨fun j => hD (j+i), fun j => (local_shift A i j).symm ▸ hA (j+i)⟩
  obtain ⟨C, hC, hmax⟩ := (isCompact_capped B t).exists_isMaxOn
    ⟨A, hD, hA⟩ (continuous_local 0).continuousOn
  refine ⟨C, hC.1, hC.2, le_antisymm (hC.2 0) ?_⟩
  rw [he]
  apply ciSup_le
  intro j
  have h := hmax (hmem j)
  change localValue (shift A j) 0 ≤ localValue C 0 at h
  simpa only [local_shift, zero_add] using h

#print axioms centered_of_mem
end Berstein.GapRecentering
