import OutwardRooted
import TernaryMarkovReceipt

/-! The outward-only profile does not require closure under reversal. The
finite transition semantics are unchanged. This module covers the Markov
side; the separate Lagrange padding argument is not part of this lemma. -/
namespace Berstein.OutwardGuard
open HallRay.ContinuedFraction Berstein.GuardTree Berstein.GuardCases
open Berstein.GraphCertificate Berstein.TernaryGraphLift Berstein.PrefixPath
open Berstein.ProfilePaths Berstein.TernaryMarkovReceipt

theorem ternary_markov_of_outward_prefixes (u v : ℕ → PartialQuotient)
    (hu : ∀ k, (u k).val ≤ 3) (hv : ∀ k, (v k).val ≤ 3)
    (hl : (pref u profile.leftRoot.length).map Subtype.val = profile.leftRoot)
    (hr : (pref v profile.rightRoot.length).map Subtype.val = profile.rightRoot)
    (hal : ∀ n, Avoids profile ((pref u n).map Subtype.val))
    (har : ∀ n, Avoids profile ((pref v n).map Subtype.val))
    {t : ℝ} (ht : (profile.cap : ℝ) ≤ t)
    (center : (3 : ℝ) + value 0 u + value 0 v = t) :
    t ∈ ternaryMarkovSpectrum := by
  let s := rooted u v
  have hs : ∀ z, (s z).val ≤ 3 := root_ternary u v hu hv
  have fixed := root_fixed profile u v hl hr
  have ne : ∀ b ∈ profile.bans, b ≠ [] := by simp [profile]
  have bans := rooted_windows profile u v ne hal har
  have hc : (s 0).val = 3 := fixed 0 3 (by simp [rootAt])
  have E (z : Int) : leftDigits s z = outwardLeft s z := by
    funext k
    unfold leftDigits outwardLeft
    congr 1
    omega
  have F (z : Int) : rightDigits s z = outwardRight s z := by
    funext k
    unfold rightDigits outwardRight
    congr 1
    omega
  have H : localValue s 0 = t := by
    simpa only [localValue,E,F,hc,Nat.cast_ofNat,s,root_left,root_right] using center
  have peak (k : ℤ) : localValue s k ≤ localValue s 0 := by
    by_cases hk : k = 0
    · subst k
      rfl
    rw [H]
    apply le_trans _ ht
    simpa only [localValue,E,F] using noncentral_bound s hs fixed bans k hk
  exact ⟨s,hs,⟨localValue s 0,by rintro y ⟨k,rfl⟩; exact peak k⟩,
    H.symm.trans (markovValue_eq_of_dominant s 0 peak).symm⟩

theorem ternary_of_outward_rows {I : Input} {M : Model I profile} {alive : ByteArray}
    (tr : Transports M)
    (prep : ∀ i < I.states, SparseGraph.checkRatios (side I i) = true)
    (cells : Nat → List Cell)
    (checks : ∀ g < I.states*I.states,
      SparseGrouped.checkGeometry I alive g (cells g) = true ∨
        sparseGeometry I alive g (cells g) = true)
    (order : ∀ j < I.types, (band I j).lo ≤ (band I j).hi)
    (s : RealRow I M alive) {x : ℝ} (hx : x ∈ s.target)
    (hl : profile.leftRoot <+: s.left.map Subtype.val)
    (hr : profile.rightRoot <+: s.right.map Subtype.val)
    (ht : (profile.cap : ℝ) ≤ x) :
    x ∈ ternaryMarkovSpectrum := by
  have step (c : RealRow I M alive) (hc : x ∈ c.target) :=
    match checks c.geometry c.gbound with
    | Or.inl ha => SparseGrouped.next_of_grouped tr prep cells c ha hc
    | Or.inr hb => next_of_sparse tr prep cells c hb hc
  let S := fun v : RealRow I M alive => x ∈ v.target
  obtain ⟨u,v,uf,vf,ul,vl,ua,va,he⟩ := realize_of_closed profile x s.arms S RealRow.arms
    ⟨s,hx,rfl⟩ (fun c hc => c.physical hc order)
    (fun c hc => by
      obtain ⟨d,e,g,h⟩ := step c hc
      exact ⟨d,h,e,g⟩)
  exact ternary_markov_of_outward_prefixes u v ul vl
    (smallerRoot profile.leftRoot s.left u hl uf)
    (smallerRoot profile.rightRoot s.right v hr vf) ua va ht he

#print axioms ternary_markov_of_outward_prefixes
#print axioms ternary_of_outward_rows
end Berstein.OutwardGuard
