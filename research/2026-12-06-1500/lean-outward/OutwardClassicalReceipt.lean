import OutwardPerron
import OutwardReceipt
import OutwardPoint

namespace Berstein.OutwardGuard
open HallRay.ContinuedFraction Berstein.GuardTree Berstein.GuardCases
open Berstein.GraphCertificate Berstein.TernaryGraphLift Berstein.SemanticAtlas
open Berstein.RootBridge Berstein.PrefixPath Berstein.ProfilePaths
open Berstein.Splice20 Berstein.TernaryMarkovReceipt Berstein.Perron

theorem classical_of_outward_arms (u v : ℕ → PartialQuotient)
    (hu : ∀ k, (u k).val ≤ 3) (hv : ∀ k, (v k).val ≤ 3)
    (hl : (Berstein.GuardTree.pref u profile.leftRoot.length).map Subtype.val = profile.leftRoot)
    (hr : (Berstein.GuardTree.pref v profile.rightRoot.length).map Subtype.val = profile.rightRoot)
    (hal : ∀ n, Avoids profile ((Berstein.GuardTree.pref u n).map Subtype.val))
    (har : ∀ n, Avoids profile ((Berstein.GuardTree.pref v n).map Subtype.val))
    {t : ℝ} (ht : (profile.cap : ℝ) ≤ t)
    (center : (3 : ℝ) + value 0 u + value 0 v = t) :
    t ∈ classicalSpectrum := by
  let s := rooted u v
  have hs : ∀ z, (s z).val ≤ 3 := root_ternary u v hu hv
  have fixed := root_fixed profile u v hl hr
  have ne : ∀ b ∈ profile.bans, b ≠ [] := by simp [profile]
  have b := rooted_windows profile u v ne hal har
  have left : ∀ n, Avoids profile (Berstein.OutwardSplice.natPrefix (outwardLeft s 0) n) := by
    intro n
    simpa [s,root_left,Berstein.OutwardSplice.natPrefix,Berstein.GuardTree.pref,List.map_map,
      Function.comp_def] using hal n
  have right : ∀ n, Avoids profile (Berstein.OutwardSplice.natPrefix (outwardRight s 0) n) := by
    intro n
    simpa [s,root_right,Berstein.OutwardSplice.natPrefix,Berstein.GuardTree.pref,List.map_map,
      Function.comp_def] using har n
  have hcenter : (3 : ℝ) + value 0 (outwardLeft s 0) + value 0 (outwardRight s 0) = t := by
    simpa only [s,root_left,root_right] using center
  have h2 : (2 : ℝ) < profile.cap := by norm_num [profile]
  exact perron_gt_two_subset_classical (h2.trans_le ht)
    (Berstein.OutwardSplice.perron_of_outward_rooted s hs fixed b left right t hcenter ht)

theorem classical_of_outward_rows {I : Input} {M : Model I profile} {alive : ByteArray}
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
    x ∈ classicalSpectrum := by
  let S := fun v : RealRow I M alive => x ∈ v.target
  obtain ⟨u,v,uf,vf,ul,vl,ua,va,he⟩ := realize_of_closed profile x s.arms S RealRow.arms
    ⟨s,hx,rfl⟩ (fun c hc => c.physical hc order)
    (fun c hc => by
      have step := match checks c.geometry c.gbound with
        | Or.inl ha => SparseGrouped.next_of_grouped tr prep cells c ha hc
        | Or.inr hb => next_of_sparse tr prep cells c hb hc
      obtain ⟨d,e,g,h⟩ := step
      exact ⟨d,h,e,g⟩)
  exact classical_of_outward_arms u v ul vl (smallerRoot profile.leftRoot s.left u hl uf)
    (smallerRoot profile.rightRoot s.right v hr vf) ua va ht he

/-- Same acceptance Boolean as the Markov-only proof. This is not an
assertion that the full numerical graph has been executed in Lean. -/
theorem both_sound (I : Input) (D : Atlas) (alive : ByteArray) (cells : ℕ → List Cell)
    (h : acceptMarkov I D alive cells = true) :
    Set.Icc (OutwardRootData.span.lo : ℝ) (OutwardRootData.span.hi : ℝ) ⊆
      ternaryMarkovSpectrum ∩ classicalSpectrum := by
  have hm := markov_sound I D alive cells h
  simp only [acceptMarkov,Bool.and_eq_true,decide_eq_true_eq,List.all_eq_true,List.mem_range,
    Bool.or_eq_true] at h
  rcases h with ⟨⟨⟨⟨_,ha⟩,hr⟩,hp⟩,hc⟩
  let G := checkAtlas_sound I D profile ha
  intro t ht
  refine ⟨hm ht,?_⟩
  obtain ⟨s,l,r,mem⟩ := entry_of_roots G OutwardRootData.span OutwardRootData.roots hr ht
  have order (j : ℕ) (hj : j < I.types) : (band I j).lo ≤ (band I j).hi := by
    have h : 0 ≤ (band I j).lo ∧ (band I j).lo ≤ (band I j).hi ∧ (band I j).hi ≤ 1 :=
      of_decide_eq_true (G.bands j hj)
    exact h.2.1
  have ne : ∀ b ∈ profile.bans, b ≠ [] := by simp [profile]
  refine classical_of_outward_rows (G.transports ne) hp cells hc order s mem l r ?_
  have eq : (profile.cap : ℝ) = (OutwardRootData.span.lo : ℝ) := by
    norm_num [profile,OutwardRootData.span]
  rw [eq]
  exact ht.1

theorem example_classical : outwardPoint ∈ classicalSpectrum := by
  open Berstein.R7Point in
  apply classical_of_outward_arms (digits pointLeft) (digits pointRight)
    (digits_ternary _ (by decide +kernel)) (digits_ternary _ (by decide +kernel))
    (by decide +kernel) (by decide +kernel)
    (tail_profile _ (by decide +kernel) (by decide +kernel))
    (tail_profile _ (by decide +kernel) (by decide +kernel))
  · have h : profile.cap ≤ lower := by decide +kernel
    exact (Rat.cast_le (K := ℝ) |>.mpr h).trans in_bracket.1
  · rfl

#print axioms classical_of_outward_arms
#print axioms both_sound
#print axioms example_classical
end Berstein.OutwardGuard
