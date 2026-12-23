import GuardedFamilyPerron
import OutwardSharpReceipt

namespace Berstein.GuardedFamily
open HallRay.ContinuedFraction Berstein.GuardTree Berstein.GuardCases Berstein.OutwardGuard
open Berstein.GraphCertificate Berstein.TernaryGraphLift Berstein.SemanticAtlas
open Berstein.RootBridge Berstein.PrefixPath Berstein.ProfilePaths Berstein.TernaryMarkovReceipt
open Berstein.SuffixTransport Berstein.Pad20
set_option maxHeartbeats 1200000

theorem realize_of_rows {p : Profile} (A : Ready p) {I : Input} {M : Model I p} {alive : ByteArray}
    (tr : Transports M)
    (prep : ∀ i < I.states, SparseGraph.checkRatios (side I i) = true)
    (cells : Nat → List Cell)
    (checks : ∀ g < I.states*I.states,
      SparseGrouped.checkGeometry I alive g (cells g) = true ∨
        sparseGeometry I alive g (cells g) = true)
    (order : ∀ j < I.types, (band I j).lo ≤ (band I j).hi)
    (s : RealRow I M alive) {x : ℝ} (hx : x ∈ s.target)
    (hl : p.leftRoot <+: s.left.map Subtype.val)
    (hr : p.rightRoot <+: s.right.map Subtype.val) :
    ∃ a : BiSequence, (∀ k, (a k).val ≤ 3) ∧
      (∀ z d, rootAt p z = some d → (a z).val = d) ∧
      ArmWindows p (fun z => (a z).val) ∧
      (∀ n, Avoids p ((pref (outwardLeft a 0) n).map Subtype.val)) ∧
      (∀ n, Avoids p ((pref (outwardRight a 0) n).map Subtype.val)) ∧
      localValue a 0 = x := by
  let S := fun v : RealRow I M alive => x ∈ v.target
  obtain ⟨u,v,uf,vf,ul,vl,ua,va,he⟩ := realize_of_closed p x s.arms S RealRow.arms
    ⟨s,hx,rfl⟩ (fun c hc => c.physical hc order)
    (fun c hc => by
      have step := match checks c.geometry c.gbound with
        | Or.inl ha => SparseGrouped.next_of_grouped tr prep cells c ha hc
        | Or.inr hb => next_of_sparse tr prep cells c hb hc
      obtain ⟨d,e,g,h⟩ := step
      exact ⟨d,h,e,g⟩)
  let a := rooted u v
  have a0 : (a 0).val = 3 := by
    change (rooted u v 0).val = 3
    rw [root_center]
    rfl
  have E : leftDigits a 0 = u := by
    have A : leftDigits a 0 = outwardLeft a 0 := by
      funext i
      unfold leftDigits outwardLeft
      congr 1
      omega
    exact A.trans (root_left u v)
  have F : rightDigits a 0 = v := by
    have A : rightDigits a 0 = outwardRight a 0 := by
      funext i
      unfold rightDigits outwardRight
      congr 1
    exact A.trans (root_right u v)
  exact ⟨a,root_ternary u v ul vl,
    root_fixed p u v (smallerRoot p.leftRoot s.left u hl uf)
      (smallerRoot p.rightRoot s.right v hr vf),
    rooted_windows p u v A.ne ua va,
    (by simpa only [a,root_left] using ua),
    (by simpa only [a,root_right] using va),
    (by simpa only [localValue,a0,E,F,Nat.cast_ofNat] using he)⟩

theorem fixed_left_exact {p : Profile} (s : BiSequence)
    (h : ∀ z d, rootAt p z = some d → (s z).val = d) :
    (pref (outwardLeft s 0) p.leftRoot.length).map Subtype.val = p.leftRoot := by
  apply List.ext_getElem (by simp [pref])
  intro n h₁ h₂
  simp only [pref,List.getElem_map,List.getElem_range,outwardLeft]
  apply h
  have E : (0 : ℤ) - (↑n+1) ≠ 0 := by omega
  have F : (0 : ℤ) - (↑n+1) < 0 := by omega
  rw [rootAt,if_neg E,if_pos F,show (-(0 - ((n : ℤ)+1))-1).toNat = n by omega]
  exact List.getElem?_eq_getElem h₂

theorem fixed_right_exact {p : Profile} (s : BiSequence)
    (h : ∀ z d, rootAt p z = some d → (s z).val = d) :
    (pref (outwardRight s 0) p.rightRoot.length).map Subtype.val = p.rightRoot := by
  apply List.ext_getElem (by simp [pref])
  intro n h₁ h₂
  simp only [pref,List.getElem_map,List.getElem_range,outwardRight]
  apply h
  have E : (0 : ℤ) + (↑n+1) ≠ 0 := by omega
  have F : ¬ (0 : ℤ) + (↑n+1) < 0 := by omega
  rw [rootAt,if_neg E,if_neg F,show (0 + ((n : ℤ)+1)-1).toNat = n by omega]
  exact List.getElem?_eq_getElem h₂


/-- A single semantic atlas serves all roots with the same forbidden words. -/
theorem atlas_same_bans (I : Input) (D : Atlas) (p q : Profile) (h : p.bans = q.bans) :
    checkAtlas I D p = checkAtlas I D q := by
  have step (c e d : List Nat) : checkStep p c e d = checkStep q c e d := by
    simp only [checkStep,checkSummary,suffixStates,hasBan,h]
  have tr (i : Nat) : checkTransition I D p i = checkTransition I D q i := by
    funext e
    simp only [checkTransition]
    split <;> simp only [step]
  simp only [checkAtlas,tr]

structure Graft where
  profile : Profile
  entry : RootBand

def checkGrafts (I : Input) (D : Atlas) (alive : ByteArray) (p : Profile)
    (span : QBounds) (roots : List Graft) : Bool :=
  FiniteCover.check (fun B : Graft => ⟨B.entry.physical.lo,B.entry.physical.hi⟩)
    (fun l r : ℚ => decide (l ≤ r))
    (fun B => decide (B.profile.bans = p.bans ∧ B.profile.cap ≤ span.lo) &&
      checkBandRoot I D alive B.profile B.entry)
    span.lo span.hi roots

def accept (I : Input) (D : Atlas) (alive : ByteArray) (P : Profile) (span : QBounds)
    (roots : List Graft) (cells : ℕ → List Cell) : Bool :=
  decide (alive.size = I.states*I.states*I.bins*I.types) &&
  checkAtlas I D P && checkGrafts I D alive P span roots &&
  (List.range I.states).all (fun i => SparseGraph.checkRatios (side I i)) &&
  (List.range (I.states*I.states)).all (fun g =>
    SparseGrouped.checkGeometry I alive g (cells g) || sparseGeometry I alive g (cells g))

theorem rooted_both {p : Profile} (A : Ready p) (s : BiSequence)
    (hs : ∀ k, (s k).val ≤ 3)
    (fixed : ∀ z d, rootAt p z = some d → (s z).val = d)
    (bans : ArmWindows p (fun z => (s z).val))
    (ul : ∀ n, Avoids p ((pref (outwardLeft s 0) n).map Subtype.val))
    (vr : ∀ n, Avoids p ((pref (outwardRight s 0) n).map Subtype.val))
    {t : ℝ} (ht : (p.cap : ℝ) ≤ t) (center : localValue s 0 = t) :
    t ∈ ternaryMarkovSpectrum ∩ Berstein.Perron.classicalSpectrum := by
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
  have hc : (s 0).val = 3 := fixed 0 3 (by simp [rootAt])
  have S : (3 : ℝ) + value 0 (outwardLeft s 0) + value 0 (outwardRight s 0) = t := by
    simpa only [localValue,E,F,hc,Nat.cast_ofNat] using center
  have peak (k : ℤ) : localValue s k ≤ localValue s 0 := by
    by_cases h : k = 0
    · subst k; rfl
    rw [center]
    apply le_trans _ ht
    simpa only [localValue,E,F] using A.peak s hs fixed bans k h
  refine ⟨⟨s,hs,⟨localValue s 0,by rintro y ⟨k,rfl⟩; exact peak k⟩,
    center.symm.trans (markovValue_eq_of_dominant s 0 peak).symm⟩,?_⟩
  exact Berstein.Perron.perron_gt_two_subset_classical (A.gtTwo.trans_le ht)
    (perron_of_arms A (outwardLeft s 0) (outwardRight s 0) (fun _ => hs _) (fun _ => hs _)
      (fixed_left_exact s fixed) (fixed_right_exact s fixed) ul vr t ht S)

theorem family_sound (I : Input) (D : Atlas) (alive : ByteArray) (P : Profile)
    (span : QBounds) (roots : List Graft) (cells : ℕ → List Cell)
    (proofs : ∀ v ∈ roots, Ready v.profile)
    (ok : accept I D alive P span roots cells = true) :
    Set.Icc (span.lo : ℝ) (span.hi : ℝ) ⊆ ternaryMarkovSpectrum ∩ Berstein.Perron.classicalSpectrum := by
  intro x hx
  simp only [accept,Bool.and_eq_true,decide_eq_true_eq,List.all_eq_true,List.mem_range,
    Bool.or_eq_true] at ok
  rcases ok with ⟨⟨⟨⟨_,ha⟩,hr⟩,hp⟩,hc⟩
  obtain ⟨B,hb,pass,hit⟩ := FiniteCover.check_sound
    (fun B : Graft => ⟨B.entry.physical.lo,B.entry.physical.hi⟩)
    (fun l r : ℚ => decide (l≤r))
    (fun B => decide (B.profile.bans = P.bans ∧ B.profile.cap ≤ span.lo) &&
      checkBandRoot I D alive B.profile B.entry)
    (fun q => (q:ℝ)) (fun _ _ h => Rat.cast_le.mpr (of_decide_eq_true h))
    span.lo span.hi roots hr x hx
  obtain ⟨H,hr'⟩ := Bool.and_eq_true_iff.mp pass
  have H' := of_decide_eq_true H
  let G := checkAtlas_sound I D B.profile (by rw [atlas_same_bans I D B.profile P H'.1]; exact ha)
  obtain ⟨s,l,r,mem⟩ := entry_of_root G B.entry hr' hit
  have order (j : ℕ) (hj : j < I.types) : (band I j).lo ≤ (band I j).hi :=
    (of_decide_eq_true (G.bands j hj)).2.1
  let A := proofs B hb
  obtain ⟨a,hd,hf,hw,ul,vr,hh⟩ :=
    realize_of_rows A (G.transports A.ne) hp cells hc order s mem l r
  exact rooted_both A a hd hf hw ul vr ((Rat.cast_le.mpr H'.2).trans hx.1) hh

#print axioms atlas_same_bans
#print axioms family_sound
end Berstein.GuardedFamily
