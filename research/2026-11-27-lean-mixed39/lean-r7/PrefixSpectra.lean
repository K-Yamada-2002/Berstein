import PrefixPath
import GuardSpliceRealization20
import Berstein.Markov

namespace Berstein.PrefixPath
open HallRay.ContinuedFraction Berstein.GuardTree Berstein.GuardCases
open Berstein.Splice20 Berstein.Pad20

def rooted (u v : ℕ → PartialQuotient) (z : Int) : PartialQuotient :=
  if z = 0 then three else if z < 0 then u ((-z-1).toNat) else v ((z-1).toNat)

theorem root_center (u v : ℕ → PartialQuotient) : rooted u v 0 = three := by simp [rooted]

theorem root_left (u v : ℕ → PartialQuotient) : outwardLeft (rooted u v) 0 = u := by
  funext n
  have h₁ : (0 : Int) - (n+1) ≠ 0 := by omega
  have h₂ : (0 : Int) - (n+1) < 0 := by omega
  have h₃ : (-(0 - ((n : Int)+1))-1).toNat = n := by omega
  unfold outwardLeft rooted
  rw [if_neg h₁, if_pos h₂, h₃]

theorem root_right (u v : ℕ → PartialQuotient) : outwardRight (rooted u v) 0 = v := by
  funext n
  have h₁ : (n : Int)+1 ≠ 0 := by omega
  have h₂ : ¬ (n : Int)+1 < 0 := by omega
  have h₃ : (((n : Int)+1)-1).toNat = n := by omega
  unfold outwardRight rooted
  simp only [Int.zero_add]
  rw [if_neg h₁, if_neg h₂, h₃]

theorem root_ternary (u v : ℕ → PartialQuotient) (hu : ∀ k, (u k).val ≤ 3)
    (hv : ∀ k, (v k).val ≤ 3) (z : Int) : (rooted u v z).val ≤ 3 := by
  unfold rooted
  split
  · decide
  split
  · exact hu _
  · exact hv _

theorem root_fixed (p : Profile) (u v : ℕ → PartialQuotient)
    (hl : (pref u p.leftRoot.length).map Subtype.val = p.leftRoot)
    (hr : (pref v p.rightRoot.length).map Subtype.val = p.rightRoot) :
    ∀ z d, rootAt p z = some d → (rooted u v z).val = d := by
  intro z d h
  by_cases hz : z = 0
  · subst z
    simp [rootAt] at h
    rw [root_center]
    change 3 = d
    exact h
  by_cases hn : z < 0
  · simp only [rootAt,hz,if_false,hn,if_true] at h
    rw [← hl] at h
    simp only [pref,List.map_map,List.getElem?_map] at h
    unfold rooted
    rw [if_neg hz, if_pos hn]
    by_cases hi : (-z-1).toNat < (List.range p.leftRoot.length).length
    · rw [List.getElem?_eq_getElem hi] at h
      simpa [Function.comp_def, List.getElem_range] using h
    · rw [List.getElem?_eq_none (by omega)] at h
      contradiction
  · simp only [rootAt,hz,if_false,hn] at h
    rw [← hr] at h
    simp only [pref,List.map_map,List.getElem?_map] at h
    unfold rooted
    rw [if_neg hz, if_neg hn]
    by_cases hi : (z-1).toNat < (List.range p.rightRoot.length).length
    · rw [List.getElem?_eq_getElem hi] at h
      simpa [Function.comp_def, List.getElem_range] using h
    · rw [List.getElem?_eq_none (by omega)] at h
      contradiction

theorem root_avoids (p : Profile) (u v : ℕ → PartialQuotient)
    (ne : ∀ b ∈ p.bans, b ≠ [])
    (rev : ∀ b ∈ p.bans, b.reverse ∈ p.bans)
    (hl : ∀ n, Avoids p ((pref u n).map Subtype.val))
    (hr : ∀ n, Avoids p ((pref v n).map Subtype.val)) :
    ArmAvoidance p (fun z => (rooted u v z).val) := by
  intro z b hb side
  have bl : 0 < b.length := List.length_pos_iff.mpr (ne b hb)
  rcases side with hlft | hrgt
  · let n := (-z).toNat
    have nn : (n : Int) = -z := Int.toNat_of_nonneg (by omega)
    have hbn : b.length ≤ n := by omega
    have hA := avoids_reverse p _ rev ne (hl n)
    have hA' : Avoids p (natPrefix u n).reverse := by
      simpa [natPrefix, pref, List.map_map, Function.comp_def] using hA
    clear hA

    rw [← root_left u v,natPrefix_left_window] at hA'
    have hstart : -(n : Int) = z := by omega
    rw [hstart] at hA'
    have H := hA' 0 (by simp; omega) b hb
    simpa only [List.drop_zero,take_window,min_eq_left hbn] using H
  · let i := (z-1).toNat
    have zi : (i : Int) = z-1 := Int.toNat_of_nonneg (by omega)
    let n := i + b.length
    have hA : Avoids p (natPrefix v n) := by
      simpa [natPrefix, pref, List.map_map, Function.comp_def] using hr n
    rw [← root_right u v,natPrefix_right_window] at hA
    have H := hA i (by simp [n,bl]) b hb
    have nsub : n-i = b.length := by simp [n]
    have start : (1:Int)+(i : Int) = z := by omega
    simpa only [drop_window,take_window,start,nsub,min_self] using H

theorem markov_of_rooted (p : Profile) (s : ℤ → PartialQuotient)
    (hs : ∀ z, (s z).val ≤ 3)
    (fixed : ∀ z d, rootAt p z = some d → (s z).val = d)
    (bans : ArmAvoidance p (fun z => (s z).val))
    (small : (18/5 : ℚ) ≤ p.cap)
    (receipt : ∀ k : Int, k ≠ 0 → ∃ enc, replay p (regionalCase k) enc = true)
    (t : ℝ)
    (ht : (p.cap : ℝ) ≤ t)
    (center : (3 : ℝ) + value 0 (outwardLeft s 0) + value 0 (outwardRight s 0) = t) :
    t ∈ Berstein.markovSpectrum := by
  have hc : (s 0).val = 3 := fixed 0 3 (by simp [rootAt])
  have E (z : Int) : leftDigits s z = outwardLeft s z := by
    funext k; unfold leftDigits outwardLeft; congr 1; omega
  have F (z : Int) : rightDigits s z = outwardRight s z := by
    funext k; unfold rightDigits outwardRight; congr 1; omega
  have H : localValue s 0 = t := by
    simp only [localValue,E,F,hc,Nat.cast_ofNat]
    exact center
  rw [← H]
  apply mem_markovSpectrum_of_dominant
  intro k
  by_cases hk : k = 0
  · subst k; rfl
  rw [H]
  apply le_trans _ ht
  simpa only [localValue,E,F]
    using all_noncentral p s hs fixed bans small receipt k hk

/-- The final analytic bridge, supplied only with a rooted legal real path
and the radius-20 guard replay, with no extra covering assumptions. -/
theorem spectra_of_rooted_path (p : Profile) (t : ℝ) (root : Arms)
    {σ : Type} (S : σ → Prop) (words : σ → Arms)
    (entry : ∃ s, S s ∧ words s = root)
    (physical : ∀ s, S s → Physical p t (words s))
    (step : ∀ s, S s → ∃ z, S z ∧ Extends (words s) (words z) ∧
      totalLength (words s) < totalLength (words z))
    (hl : root.left.map Subtype.val = p.leftRoot)
    (hr : root.right.map Subtype.val = p.rightRoot)
    (long : Bool) (ne : ∀ b ∈ p.bans, b ≠ [])
    (rev : ∀ b ∈ p.bans, b.reverse ∈ p.bans)
    (seamLaw : ∀ u v, Avoids p u → Avoids p v → Avoids p (seam long u v))
    (small : (18/5 : ℚ) ≤ p.cap)
    (receipts : ∀ k : Int, k ≠ 0 → ∃ enc, replay p (regionalCase k) enc = true)
    (ht : (p.cap : ℝ) ≤ t) :
    t ∈ Berstein.markovSpectrum ∩ ternaryPerronSpectrum := by
  obtain ⟨u,v,uf,vf,ul,vl,ua,va,he⟩ := realize_of_closed p t root S words entry physical step
  let s := rooted u v
  have s0 := root_ternary u v ul vl
  have s1 : ∀ z d, rootAt p z = some d → (s z).val = d := by
    apply root_fixed p u v
    · rw [← hl, List.length_map,uf]
    · rw [← hr, List.length_map,vf]
  have s2 := root_avoids p u v ne rev ua va
  have s3 : (3 : ℝ) + value 0 (outwardLeft s 0) + value 0 (outwardRight s 0) = t := by
    simpa [s,root_left,root_right] using he
  exact ⟨markov_of_rooted p s s0 s1 s2 small receipts t ht s3,
    perron_of_rooted p s s0 s1 s2 long ne rev seamLaw small receipts t s3 ht⟩

#print axioms root_avoids
#print axioms markov_of_rooted
#print axioms spectra_of_rooted_path
end Berstein.PrefixPath
