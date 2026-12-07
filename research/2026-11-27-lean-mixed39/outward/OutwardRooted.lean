import OutwardAll
import PrefixSpectra

namespace Berstein.OutwardGuard
open HallRay.ContinuedFraction Berstein.GuardTree Berstein.GuardCases
open Berstein.PrefixPath Berstein.Splice20 Berstein.Pad20

theorem reverse_ne (p : Profile) (ne : ∀ w ∈ p.bans, w ≠ []) :
    ∀ b ∈ (reversed p).bans, b ≠ [] := by
  intro b hb
  change b ∈ p.bans.map List.reverse at hb
  obtain ⟨d,hd,rfl⟩ := List.mem_map.mp hb
  simpa using ne d hd

theorem avoids_reverse_direction (p : Profile) (w : List Nat)
    (ne : ∀ d ∈ p.bans, d ≠ []) (h : Avoids p w) :
    Avoids (reversed p) w.reverse := by
  apply (avoids_iff_infix _ _ (reverse_ne p ne)).2
  intro b hb hf
  change b ∈ p.bans.map List.reverse at hb
  obtain ⟨d,hd,rfl⟩ := List.mem_map.mp hb
  exact (avoids_iff_infix p w ne).1 h d hd (by simpa using hf.reverse)

theorem rooted_windows (p : Profile) (u v : Nat → PartialQuotient)
    (ne : ∀ b ∈ p.bans, b ≠ [])
    (hl : ∀ n, Avoids p ((pref u n).map Subtype.val))
    (hr : ∀ n, Avoids p ((pref v n).map Subtype.val)) :
    ArmWindows p (fun z => (rooted u v z).val) := by
  constructor
  · intro z b hb hlft
    have bl : 0 < b.length := List.length_pos_iff.mpr (reverse_ne p ne b hb)
    let n := (-z).toNat
    have nn : (n : Int) = -z := Int.toNat_of_nonneg (by omega)
    have hbn : b.length ≤ n := by omega
    have hA := avoids_reverse_direction p _ ne (hl n)
    have hA' : Avoids (reversed p) (natPrefix u n).reverse := by
      simpa [natPrefix, pref, List.map_map, Function.comp_def] using hA
    rw [← root_left u v,natPrefix_left_window] at hA'
    have hstart : -(n : Int) = z := by omega
    rw [hstart] at hA'
    have H := hA' 0 (by simp; omega) b hb
    simpa only [List.drop_zero,take_window,min_eq_left hbn] using H
  · intro z b hb hrgt
    have bl : 0 < b.length := List.length_pos_iff.mpr (ne b hb)
    let i := (z-1).toNat
    have zi : (i : Int) = z-1 := Int.toNat_of_nonneg (by omega)
    let n := i + b.length
    have hA : Avoids p (natPrefix v n) := by
      simpa [natPrefix, pref, List.map_map, Function.comp_def] using hr n
    rw [← root_right u v,natPrefix_right_window] at hA
    have H := hA i (by simp [n,bl]) b hb
    have nsub : n-i = b.length := by simp [n]
    have start : (1:Int)+(i : Int) = z := by omega
    simpa only [drop_window,take_window,start,nsub,min_self] using H

theorem markov_of_outward_arms (u v : Nat → PartialQuotient)
    (hu : ∀ j, (u j).val ≤ 3) (hv : ∀ j, (v j).val ≤ 3)
    (hl : (pref u profile.leftRoot.length).map Subtype.val = profile.leftRoot)
    (hr : (pref v profile.rightRoot.length).map Subtype.val = profile.rightRoot)
    (hal : ∀ n, Avoids profile ((pref u n).map Subtype.val))
    (har : ∀ n, Avoids profile ((pref v n).map Subtype.val))
    {t : ℝ} (ht : (profile.cap : ℝ) ≤ t)
    (center : (3 : ℝ) + value 0 u + value 0 v = t) :
    t ∈ Berstein.markovSpectrum := by
  let s := rooted u v
  have hs : ∀ z, (s z).val ≤ 3 := root_ternary u v hu hv
  have fixed := root_fixed profile u v hl hr
  have ne : ∀ b ∈ profile.bans, b ≠ [] := by simp [profile]
  have bans : ArmWindows profile (fun z => (s z).val) := rooted_windows _ u v ne hal har
  have hc : (s 0).val = 3 := fixed 0 3 (by simp [rootAt])
  have E (z : Int) : leftDigits s z = outwardLeft s z := by
    funext k; unfold leftDigits outwardLeft; congr 1; omega
  have F (z : Int) : rightDigits s z = outwardRight s z := by
    funext k; unfold rightDigits outwardRight; congr 1; omega
  have H : localValue s 0 = t := by
    simp only [localValue,E,F,hc,Nat.cast_ofNat,s,root_left,root_right]
    exact center
  rw [← H]
  apply mem_markovSpectrum_of_dominant
  intro k
  by_cases hk : k = 0
  · subst k; rfl
  rw [H]
  apply le_trans _ ht
  simpa only [localValue,E,F] using noncentral_bound s hs fixed bans k hk

#print axioms rooted_windows
#print axioms markov_of_outward_arms
end Berstein.OutwardGuard
