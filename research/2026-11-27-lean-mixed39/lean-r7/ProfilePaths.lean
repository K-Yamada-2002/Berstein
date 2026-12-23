import SparseGrouped

/-! A chart entry may extend the nominal guard roots. This is needed for
the five genuine physical grafts of W13. No guard assumption is strengthened
to require exclusions across the mark. -/
namespace Berstein.ProfilePaths
open HallRay.ContinuedFraction Berstein.GuardTree Berstein.GuardCases
open Berstein.PrefixPath Berstein.Pad20 Berstein.Splice20

theorem smallerRoot (p : List Nat) (root : Word) (u : ℕ → PartialQuotient)
    (hroot : p <+: root.map Subtype.val) (h : pref u root.length = root) :
    (pref u p.length).map Subtype.val = p := by
  have hlen : p.length ≤ root.length := by simpa using hroot.length_le
  have H := (pref_nested u hlen).map Subtype.val
  rw [h] at H
  have E := List.prefix_iff_eq_take.mp H
  have F := List.prefix_iff_eq_take.mp hroot
  calc
    _ = (root.map Subtype.val).take p.length := by simpa only [List.length_map,prefix_length] using E
    _ = p := F.symm

theorem spectra_of_prefix_roots (p : Profile) (t : ℝ) (root : Arms)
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
    t ∈ Berstein.markovSpectrum ∩ ternaryPerronSpectrum := by
  obtain ⟨u,v,uf,vf,ul,vl,ua,va,he⟩ := realize_of_closed p t root S words entry physical step
  let s := rooted u v
  have s0 := root_ternary u v ul vl
  have s1 := root_fixed p u v (smallerRoot p.leftRoot root.left u hl uf)
    (smallerRoot p.rightRoot root.right v hr vf)
  have s2 := root_avoids p u v ne rev ua va
  have s3 : (3 : ℝ) + value 0 (outwardLeft s 0) + value 0 (outwardRight s 0) = t := by
    simpa [s,root_left,root_right] using he
  exact ⟨markov_of_rooted p s s0 s1 s2 small receipts t ht s3,
    perron_of_rooted p s s0 s1 s2 long ne rev seamLaw small receipts t s3 ht⟩

#print axioms spectra_of_prefix_roots
end Berstein.ProfilePaths
