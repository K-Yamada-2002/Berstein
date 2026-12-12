import GapClassicalDigits
import GapNumbers

namespace Berstein.GapClassicalDigits
open HallRay.ContinuedFraction Perron Splice20 GapRecentering
open scoped Topology

def boundedShift (s : ℕ → PartialQuotient) (K n : ℕ) : BiSequence :=
  fun i => if (K:ℤ) ≤ (n:ℤ)+i then s ((n+i).toNat) else ⟨1, by decide⟩

theorem boundedShift_bound {s : ℕ → PartialQuotient} {K n : ℕ}
    (hs : ∀ j ≥ K, (s j).val ≤ 4) (i : ℤ) :
    (boundedShift s K n i).val ≤ 4 := by
  unfold boundedShift
  split
  · exact hs _ (by omega)
  · decide

theorem compare_shift (s : ℕ → PartialQuotient) (K n R : ℕ) (i : ℤ)
    (h : (K:ℤ)+R ≤ (n:ℤ)+i) :
    |oneSidedHeight s ((n+i).toNat) - localValue (boundedShift s K n) i| ≤ 2/4^(R/2) := by
  let m := ((n:ℤ)+i).toNat
  have hm : (m:ℤ) = (n:ℤ)+i := by dsimp [m]; omega
  have hmR : R ≤ m := by omega
  have hc : s m = boundedShift s K n i := by
    simp only [boundedShift, if_pos (show (K:ℤ) ≤ (n:ℤ)+i by omega), m]
  have hl : (List.range R).map (backward s m) =
      (List.range R).map (leftDigits (boundedShift s K n) i) := by
    apply List.map_congr_left
    intro j hj
    have hj' := List.mem_range.mp hj
    unfold backward leftDigits boundedShift
    rw [if_pos (by omega)]
    congr 1
    omega
  have hr : (List.range R).map (forward s m) =
      (List.range R).map (rightDigits (boundedShift s K n) i) := by
    apply List.map_congr_left
    intro j hj
    unfold forward rightDigits boundedShift
    rw [if_pos (by omega)]
    congr 1
    omega
  exact oneSidedHeight_cmp s m R _ _ _ hmR hc hl hr

noncomputable def eps (k : ℕ) : ℝ := 1 / ((k : ℝ) + 1)

theorem eps_pos (k : ℕ) : 0 < eps k := by unfold eps; positivity

theorem eps_anti (a b : ℕ) (h : a ≤ b) : eps b ≤ eps a := by
  have hh : (a : ℝ) ≤ b := by exact_mod_cast h
  unfold eps
  exact one_div_le_one_div_of_le (by positivity) (by linarith)

theorem eps_small {e : ℝ} (he : 0 < e) : ∃ k, eps k < e := by
  obtain ⟨k,hk⟩ := exists_nat_gt (1/e)
  refine ⟨k,?_⟩
  unfold eps
  have hk' := (div_lt_iff₀ he).1 hk
  apply (div_lt_iff₀ (by positivity : 0 < (k:ℝ)+1)).2
  linarith

def localBand (t : ℝ) (k : ℕ) : Set BiSequence :=
  {A | (∀ i, (A i).val ≤ 4) ∧ t-eps k ≤ localValue A 0 ∧
    ∀ i : ℤ, -(k:ℤ) ≤ i → i ≤ k → localValue A i ≤ t+eps k}

private def sector (t : ℝ) (k : ℕ) : Set BiSequence :=
  {A | t-eps k ≤ localValue A 0 ∧
    ∀ i : ℤ, -(k:ℤ) ≤ i → i ≤ k → localValue A i ≤ t+eps k}

private theorem closed_sector (t : ℝ) (k : ℕ) : IsClosed (sector t k) := by
  unfold sector
  simp only [Set.setOf_and]
  refine (isClosed_le continuous_const (continuous_local 0)).inter ?_
  rw [show {A : BiSequence | ∀ (i : ℤ), -(k:ℤ) ≤ i → i ≤ k → localValue A i ≤ t+eps k} =
        ⋂ i : ℤ, {A : BiSequence | -(k:ℤ) ≤ i → i ≤ k → localValue A i ≤ t+eps k} by
      ext A
      simp only [Set.mem_setOf_eq, Set.mem_iInter]]
  apply isClosed_iInter
  intro i
  by_cases h : -(k:ℤ) ≤ i ∧ i ≤ k
  · simpa only [h.1, h.2, true_implies] using
      (isClosed_le (continuous_local i) continuous_const (g := fun _ => t+eps k))
  · have hu : (-(k:ℤ) ≤ i → i ≤ k → ∀ A, localValue A i ≤ t+eps k) :=
      fun h₁ h₂ => False.elim (h ⟨h₁,h₂⟩)
    have he : {A : BiSequence | -(k:ℤ) ≤ i → i ≤ k → localValue A i ≤ t+eps k} =
        Set.univ := by ext A; simp only [Set.mem_setOf_eq, Set.mem_univ, iff_true]; exact fun h₁ h₂ => hu h₁ h₂ A
    rw [he]
    exact isClosed_univ

private theorem boundedCompact : IsCompact {A : BiSequence | ∀ i, (A i).val ≤ 4} := by
  have hf : Set.Finite {a : PartialQuotient | a.val ≤ 4} :=
    (Set.finite_Iic 4).preimage (fun _ _ _ _ h => Subtype.ext h)
  exact isCompact_pi_infinite (fun _ => hf.isCompact)

private theorem closed_band (t : ℝ) (k : ℕ) : IsClosed (localBand t k) :=
  boundedCompact.isClosed.inter (closed_sector t k)

private theorem compact_band (t : ℝ) (k : ℕ) : IsCompact (localBand t k) :=
  boundedCompact.inter_right (closed_sector t k)

private theorem band_desc (t : ℝ) (k : ℕ) : localBand t (k+1) ⊆ localBand t k := by
  intro A h
  have hp := eps_anti k (k+1) (by omega)
  have hh : t-eps k ≤ t-eps (k+1) := by linarith
  refine ⟨h.1, hh.trans h.2.1,?_⟩
  intro i h₁ h₂
  have hmax := h.2.2 i (by omega) (by omega)
  linarith

private theorem band_nonempty {s : ℕ → PartialQuotient} {t : ℝ}
    (ht : IsLUB {c : ℝ | 0 < c ∧ UnboundedApprox (value 0 s) c} t)
    (ht2 : 2 < t) (ht5 : t < 5) (k : ℕ) : (localBand t k).Nonempty := by
  let δ := min (eps k/3) (min ((t-2)/2) ((5-t)/2))
  have hd : 0 < δ := by
    dsimp [δ]
    exact lt_min (by linarith [eps_pos k]) (lt_min (by linarith) (by linarith))
  have hdk : δ ≤ eps k/3 := min_le_left _ _
  have hd2 : δ ≤ (t-2)/2 := (min_le_right _ _).trans (min_le_left _ _)
  have hd5 : δ ≤ (5-t)/2 := (min_le_right _ _).trans (min_le_right _ _)
  obtain ⟨K, hK⟩ := eventually_upper ht (show t < t+δ by linarith) (by linarith)
  have hdigit (n : ℕ) (hn : K ≤ n) : (s n).val ≤ 4 := by
    have hh := (above_digit s n).trans (hK n hn)
    have h' : ((s n).val : ℝ) < 5 := hh.trans_lt (by linarith)
    exact Nat.lt_succ_iff.mp (by exact_mod_cast h')
  obtain ⟨R, _, hR⟩ := radius_error_small δ hd
  obtain ⟨n, hn, hh⟩ := arbitrarily_high ht (show t-δ < t by linarith)
    (show 2 < t-δ by linarith) (K+k+R)
  refine ⟨boundedShift s K n, boundedShift_bound hdigit, ?_, ?_⟩
  · have h0 := (abs_le.mp (compare_shift s K n R 0 (by omega))).2
    simp only [add_zero, Int.toNat_natCast] at h0
    linarith
  · intro i hi₁ hi₂
    have hh' := (abs_le.mp (compare_shift s K n R i (by omega))).1
    have hcap := hK (((n:ℤ)+i).toNat) (by omega)
    linarith

/-- Below 5 and above 2, the classical rational-approximation definition
has no extra spectrum points beyond the actual bilateral Markov definition. -/
theorem classical_mem_markov {t : ℝ} (ht : t ∈ classicalSpectrum)
    (ht2 : 2 < t) (ht5 : t < 5) : t ∈ markovSpectrum := by
  obtain ⟨s,h⟩ := stream_of_classical ht
  obtain ⟨A,hA⟩ := IsCompact.nonempty_iInter_of_sequence_nonempty_isCompact_isClosed
    (localBand t) (band_desc t) (band_nonempty h ht2 ht5) (compact_band t 0) (closed_band t)
  have hb (k : ℕ) : A ∈ localBand t k := Set.mem_iInter.mp hA k
  have hhi (i : ℤ) : localValue A i ≤ t := by
    by_contra! hc
    obtain ⟨k,hk⟩ := eps_small (sub_pos.mpr hc)
    let j := max k i.natAbs
    have hj : eps j ≤ eps k := eps_anti k j (le_max_left _ _)
    have H : i.natAbs ≤ j := le_max_right _ _
    have hh := (hb j).2.2 i (by omega) (by omega)
    linarith
  have hlo : t ≤ localValue A 0 := by
    by_contra! hc
    obtain ⟨k,hk⟩ := eps_small (sub_pos.mpr hc)
    have hh := (hb k).2.1
    linarith
  have he : localValue A 0 = t := le_antisymm (hhi 0) hlo
  rw [← he]
  exact mem_markovSpectrum_of_dominant A 0 (fun i => (hhi i).trans hlo)

theorem open_gap_classical :
    Disjoint (Set.Ioo GapExclusion.alpha GapExclusion.beta) classicalSpectrum := by
  rw [Set.disjoint_left]
  intro t h ht
  have ht2 : (2 : ℝ) < t :=
    (by norm_num [GapWindows.band] : (2:ℝ) < (GapWindows.band.lo:ℝ)).trans
      (GapExclusion.gapOrder.1.trans h.1)
  have ht5 : t < (5 : ℝ) :=
    h.2.trans (GapExclusion.gapOrder.2.2.trans (by norm_num [GapWindows.band]))
  exact Set.disjoint_left.mp GapExclusion.open_gap_markov h (classical_mem_markov ht ht2 ht5)

#print axioms classical_mem_markov
#print axioms open_gap_classical
end Berstein.GapClassicalDigits
