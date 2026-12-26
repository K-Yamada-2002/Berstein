import HazelGuard35
namespace Berstein.HazelMarkov35
open Berstein Berstein.HazelGuard35
open Berstein.PrefixPath Berstein.GuardCases Berstein.GuardTree
open Berstein.HazelRankMarkov (local_reflect)
open HallRay.ContinuedFraction
theorem markov_of_arms {m : Manifest} (hg : allGuards m = true)
    (u v : Nat → PartialQuotient)
    (hu : ∀ k, (u k).val ≤ 3) (hv : ∀ k, (v k).val ≤ 3)
    (huBan : ∀ k b, b ∈ bans → ((List.range b.length).map (fun j => (u (k+j)).val)) ≠ b)
    (hvBan : ∀ k b, b ∈ bans → ((List.range b.length).map (fun j => (v (k+j)).val)) ≠ b)
    (huRoot : (List.range 6).map (fun k => (u k).val) = [1,1,1,1,1,1])
    (hvRoot : (List.range 4).map (fun k => (v k).val) = [1,2,3,1])
    {t : ℝ} (ht : (cap:ℝ) ≤ t) (hheight : 3+value 0 u+value 0 v=t) :
    t ∈ Berstein.markovSpectrum := by
  have hUR (n : Nat) := stream_avoids_for rightProfile u huBan n
  have hVR (n : Nat) := stream_avoids_for rightProfile v hvBan n
  have hUL (n : Nat) := stream_avoids_for leftProfile u huBan n
  have hVL (n : Nat) := stream_avoids_for leftProfile v hvBan n
  have hbR := root_avoids_directional rightProfile u v bans_ne hUR hVR
  have hbL := root_avoids_directional leftProfile v u bans_ne hVL hUL
  have hfR := root_fixed rightProfile u v
    (by simpa [rightProfile,pref,List.map_map,Function.comp_def] using huRoot)
    (by simpa [rightProfile,pref,List.map_map,Function.comp_def] using hvRoot)
  have hfL := root_fixed leftProfile v u
    (by simpa [leftProfile,pref,List.map_map,Function.comp_def] using hvRoot)
    (by simpa [leftProfile,pref,List.map_map,Function.comp_def] using huRoot)
  have hL (s : Int → PartialQuotient) (z : Int) : leftDigits s z = outwardLeft s z := by
    funext k; unfold leftDigits outwardLeft; congr 1; omega
  have hR (s : Int → PartialQuotient) (z : Int) : rightDigits s z = outwardRight s z := by
    funext k; unfold rightDigits outwardRight; congr 1; omega
  have H : localValue (rooted u v) 0 = t := by
    simp only [localValue,hL,hR,root_center,root_left,root_right]
    exact hheight
  rw [← H]
  apply mem_markovSpectrum_of_dominant
  intro k
  by_cases hk : k=0
  · subst k; rfl
  rw [H]
  apply le_trans _ ht
  by_cases hp : 0<k
  · simpa only [localValue,hL,hR] using
      positive_guard35 hg false (rooted u v) (root_ternary u v hu hv) hfR hbR k hp
  · have hp' : 0< -k := by omega
    have H' := positive_guard35 hg true (rooted v u) (root_ternary v u hv hu) hfL hbL (-k) hp'
    have H'' : localValue (rooted v u) (-k) ≤ (cap:ℝ) := by
      simpa only [localValue,hL,hR] using H'
    have HR := local_reflect u v (-k)
    simpa using HR.le.trans H''


#print axioms markov_of_arms
end Berstein.HazelMarkov35
