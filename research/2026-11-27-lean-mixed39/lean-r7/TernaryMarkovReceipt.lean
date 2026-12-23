import R7Receipt
import W13Receipt
import ProfilePaths

namespace Berstein.TernaryMarkovReceipt
open HallRay.ContinuedFraction Berstein.GuardTree Berstein.GuardCases Berstein.Splice20 Berstein.Pad20
open Berstein.TernaryGraphLift Berstein.GraphCertificate Berstein.PrefixPath
open Berstein.SemanticAtlas Berstein.ProfilePaths

/-- Ternary Markov witnesses are explicit in the statement, rather than
only implicit in the proof of membership in the unrestricted spectrum. -/
def ternaryMarkovSpectrum : Set ℝ :=
  {t | ∃ s : BiSequence, (∀ k, (s k).val ≤ 3) ∧
    BddAbove (Set.range (localValue s)) ∧ t = markovValue s}

theorem ternary_subset_markov : ternaryMarkovSpectrum ⊆ markovSpectrum := by
  rintro x ⟨s,_,h,e⟩
  exact ⟨s,h,e⟩

theorem ternary_markov_of_rooted (p : Profile) (s : BiSequence)
    (hs : ∀ z, (s z).val ≤ 3)
    (fixed : ∀ z d, rootAt p z = some d → (s z).val = d)
    (bans : ArmAvoidance p (fun z => (s z).val))
    (small : (18/5 : ℚ) ≤ p.cap)
    (receipt : ∀ k : Int, k ≠ 0 → ∃ enc, replay p (regionalCase k) enc = true)
    (t : ℝ) (ht : (p.cap : ℝ) ≤ t)
    (center : (3 : ℝ) + value 0 (outwardLeft s 0) + value 0 (outwardRight s 0) = t) :
    t ∈ ternaryMarkovSpectrum := by
  have hc : (s 0).val = 3 := fixed 0 3 (by simp [rootAt])
  have E (z : Int) : leftDigits s z = outwardLeft s z := by
    funext k; unfold leftDigits outwardLeft; congr 1; omega
  have F (z : Int) : rightDigits s z = outwardRight s z := by
    funext k; unfold rightDigits outwardRight; congr 1; omega
  have H : localValue s 0 = t := by
    simp only [localValue,E,F,hc,Nat.cast_ofNat]
    exact center
  have peak (k : ℤ) : localValue s k ≤ localValue s 0 := by
    by_cases hk : k = 0
    · subst k; rfl
    rw [H]
    apply le_trans _ ht
    simpa only [localValue,E,F] using all_noncentral p s hs fixed bans small receipt k hk
  exact ⟨s,hs,⟨localValue s 0,by rintro y ⟨k,rfl⟩; exact peak k⟩,
    H.symm.trans (markovValue_eq_of_dominant s 0 peak).symm⟩

theorem ternary_spectra_of_prefix_roots (p : Profile) (t : ℝ) (root : Arms)
    {σ : Type} (S : σ → Prop) (words : σ → Arms)
    (entry : ∃ s, S s ∧ words s = root)
    (physical : ∀ s, S s → Physical p t (words s))
    (step : ∀ s, S s → ∃ z, S z ∧ Extends (words s) (words z) ∧
      totalLength (words s) < totalLength (words z))
    (hl : p.leftRoot <+: root.left.map Subtype.val)
    (hr : p.rightRoot <+: root.right.map Subtype.val)
    (long : Bool) (ne : ∀ b ∈ p.bans, b ≠ [])
    (rev : ∀ b ∈ p.bans, b.reverse ∈ p.bans)
    (seamLaw : ∀ u v, Avoids p u → Avoids p v → Avoids p (seam long u v))
    (small : (18/5 : ℚ) ≤ p.cap)
    (receipts : ∀ k : Int, k ≠ 0 → ∃ enc, replay p (regionalCase k) enc = true)
    (ht : (p.cap : ℝ) ≤ t) :
    t ∈ ternaryMarkovSpectrum ∩ ternaryPerronSpectrum := by
  obtain ⟨u,v,uf,vf,ul,vl,ua,va,he⟩ := realize_of_closed p t root S words entry physical step
  let s := rooted u v
  have s0 := root_ternary u v ul vl
  have s1 := root_fixed p u v (smallerRoot p.leftRoot root.left u hl uf)
    (smallerRoot p.rightRoot root.right v hr vf)
  have s2 := root_avoids p u v ne rev ua va
  have s3 : (3 : ℝ) + value 0 (outwardLeft s 0) + value 0 (outwardRight s 0) = t := by
    simpa [s,root_left,root_right] using he
  exact ⟨ternary_markov_of_rooted p s s0 s1 s2 small receipts t ht s3,
    perron_of_rooted p s s0 s1 s2 long ne rev seamLaw small receipts t s3 ht⟩

theorem ternary_of_mixed_rows {I : Input} {p : Profile} {M : Model I p} {alive : ByteArray}
    (tr : Transports M)
    (prep : ∀ i < I.states, SparseGraph.checkRatios (side I i) = true)
    (cells : Nat → List Cell)
    (checks : ∀ g < I.states*I.states,
      SparseGrouped.checkGeometry I alive g (cells g) = true ∨
        sparseGeometry I alive g (cells g) = true)
    (order : ∀ j < I.types, (band I j).lo ≤ (band I j).hi)
    (s : RealRow I M alive) {x : ℝ} (hx : x ∈ s.target)
    (hl : p.leftRoot <+: s.left.map Subtype.val) (hr : p.rightRoot <+: s.right.map Subtype.val)
    (long : Bool) (ne : ∀ b ∈ p.bans, b ≠ []) (rev : ∀ b ∈ p.bans, b.reverse ∈ p.bans)
    (seamLaw : ∀ u v, Avoids p u → Avoids p v → Avoids p (seam long u v))
    (small : (18/5 : ℚ) ≤ p.cap)
    (receipt : ∀ k : Int, k ≠ 0 → ∃ enc, replay p (regionalCase k) enc = true)
    (ht : (p.cap : ℝ) ≤ x) :
    x ∈ ternaryMarkovSpectrum ∩ ternaryPerronSpectrum := by
  refine ternary_spectra_of_prefix_roots p x s.arms (fun v : RealRow I M alive => x ∈ v.target)
    RealRow.arms ⟨s,hx,rfl⟩ (fun c hc => c.physical hc order) ?_ hl hr long ne rev seamLaw small receipt ht
  intro c hc
  have H : ∃ d : RealRow I M alive, Extends c.arms d.arms ∧ totalLength c.arms < totalLength d.arms ∧ x ∈ d.target := by
    rcases checks c.geometry c.gbound with ha | hb
    · exact SparseGrouped.next_of_grouped tr prep cells c ha hc
    · exact next_of_sparse tr prep cells c hb hc
  obtain ⟨d,e,g,h⟩ := H
  exact ⟨d,h,e,g⟩

theorem r7_sound (I : Input) (D : Atlas) (alive : ByteArray) (cells : Nat → List Cell)
    (h : R7Receipt.accept I D alive cells = true) :
    Set.Icc (R7Entry.releaseLo : ℝ) (R7Entry.releaseHi : ℝ) ⊆
      ternaryMarkovSpectrum ∩ ternaryPerronSpectrum := by
  simp only [R7Receipt.accept,Bool.and_eq_true,decide_eq_true_eq,List.all_eq_true,List.mem_range,
    Bool.or_eq_true] at h
  rcases h with ⟨⟨⟨⟨_,ha⟩,hr⟩,hp⟩,hc⟩
  let G := checkAtlas_sound I D r7 ha
  intro t ht
  obtain ⟨s,l,r,mem⟩ := R7Assemble.entry_of_check G hr ht
  have order (j : Nat) (hj : j < I.types) : (band I j).lo ≤ (band I j).hi := by
    have h : 0 ≤ (band I j).lo ∧ (band I j).lo ≤ (band I j).hi ∧ (band I j).hi ≤ 1 :=
      of_decide_eq_true (G.bands j hj)
    exact h.2.1
  have ne : ∀ b ∈ r7.bans, b ≠ [] := by simp [r7]
  have rev : ∀ b ∈ r7.bans, b.reverse ∈ r7.bans := by
    intro b hb
    simp [r7] at hb
    rcases hb with rfl | rfl | rfl | rfl | rfl | rfl | rfl <;> decide +kernel
  refine ternary_of_mixed_rows (G.transports ne) hp cells hc order s mem ?_ ?_
    false ne rev r7_seam (by decide +kernel) (receipts_of_totalReplay _ _ r7_guard_kernel) ?_
  · rw [l]; decide +kernel
  · rw [r]; decide +kernel
  · have eq : (r7.cap : ℝ) = (R7Entry.releaseLo : ℝ) := by norm_num [r7,R7Entry.releaseLo]
    rw [eq]; exact ht.1

theorem w13_sound (I : Input) (D : Atlas) (alive : ByteArray) (cells : Nat → List Cell)
    (h : W13Receipt.accept I D alive cells = true) :
    Set.Icc (W13RootData.span.lo : ℝ) (W13RootData.span.hi : ℝ) ⊆
      ternaryMarkovSpectrum ∩ ternaryPerronSpectrum := by
  simp only [W13Receipt.accept,Bool.and_eq_true,decide_eq_true_eq,List.all_eq_true,List.mem_range,
    Bool.or_eq_true] at h
  rcases h with ⟨⟨⟨⟨_,ha⟩,hr⟩,hp⟩,hc⟩
  let G := checkAtlas_sound I D w13 ha
  intro t ht
  obtain ⟨s,l,r,mem⟩ := RootBridge.entry_of_roots G W13RootData.span W13RootData.roots hr ht
  have order (j : Nat) (hj : j < I.types) : (band I j).lo ≤ (band I j).hi := by
    have h : 0 ≤ (band I j).lo ∧ (band I j).lo ≤ (band I j).hi ∧ (band I j).hi ≤ 1 :=
      of_decide_eq_true (G.bands j hj)
    exact h.2.1
  have ne : ∀ b ∈ w13.bans, b ≠ [] := by simp [w13]
  have rev : ∀ b ∈ w13.bans, b.reverse ∈ w13.bans := by
    intro b hb
    simp [w13] at hb
    rcases hb with rfl | rfl | rfl | rfl | rfl | rfl | rfl <;> decide +kernel
  refine ternary_of_mixed_rows (G.transports ne) hp cells hc order s mem l r
    true ne rev w13_seam (by decide +kernel) w13_guard_receipts ?_
  have eq : (w13.cap : ℝ) = (W13RootData.span.lo : ℝ) := by norm_num [w13,W13RootData.span]
  rw [eq]; exact ht.1

#print axioms r7_sound
#print axioms w13_sound
end Berstein.TernaryMarkovReceipt
