import R46Guard
import R46RootData
import OutwardSharpReceipt

namespace Berstein.R46Guard
open Berstein.OutwardGuard
open HallRay.ContinuedFraction Berstein.GuardTree Berstein.GuardCases
open Berstein.GraphCertificate Berstein.TernaryGraphLift Berstein.SemanticAtlas
open Berstein.RootBridge Berstein.PrefixPath Berstein.ProfilePaths Berstein.TernaryMarkovReceipt

def sharpSpan : QBounds := R46RootData.span

def sharpRoots : List RootBand := R46RootData.roots

def acceptSharp (I : Input) (D : Atlas) (alive : ByteArray) (cells : ℕ → List Cell) : Bool :=
  decide (alive.size = I.states*I.states*I.bins*I.types) &&
  checkAtlas I D profile &&
  checkRoots I D alive profile sharpSpan sharpRoots &&
  (List.range I.states).all (fun i => SparseGraph.checkRatios (side I i)) &&
  (List.range (I.states*I.states)).all (fun g =>
    SparseGrouped.checkGeometry I alive g (cells g) || sparseGeometry I alive g (cells g))

theorem sharp_markov_of_rooted (s : BiSequence) (hs : ∀ k, (s k).val ≤ 3)
    (fixed : ∀ z d, rootAt profile z = some d → (s z).val = d)
    (bans : ArmWindows profile (fun z => (s z).val))
    {t : ℝ} (ht : (profile.cap : ℝ) ≤ t) (hc : localValue s 0 = t) :
    t ∈ ternaryMarkovSpectrum := by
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
  have peak (k : ℤ) : localValue s k ≤ localValue s 0 := by
    by_cases he : k = 0
    · subst k
      rfl
    rw [hc]
    apply le_trans _ ht
    simpa only [localValue,E,F] using noncentral s hs fixed bans k he
  exact ⟨s,hs,⟨localValue s 0,by rintro y ⟨k,rfl⟩; exact peak k⟩,
    hc.symm.trans (markovValue_eq_of_dominant s 0 peak).symm⟩

theorem sharp_realize_of_rows {I : Input} {M : Model I profile} {alive : ByteArray}
    (tr : Transports M)
    (prep : ∀ i < I.states, SparseGraph.checkRatios (side I i) = true)
    (cells : Nat → List Cell)
    (checks : ∀ g < I.states*I.states,
      SparseGrouped.checkGeometry I alive g (cells g) = true ∨
        sparseGeometry I alive g (cells g) = true)
    (order : ∀ j < I.types, (band I j).lo ≤ (band I j).hi)
    (s : RealRow I M alive) {x : ℝ} (hx : x ∈ s.target)
    (hl : profile.leftRoot <+: s.left.map Subtype.val)
    (hr : profile.rightRoot <+: s.right.map Subtype.val) :
    ∃ a : BiSequence, (∀ k, (a k).val ≤ 3) ∧
      (∀ z d, rootAt profile z = some d → (a z).val = d) ∧
      ArmWindows profile (fun z => (a z).val) ∧
      (∀ n, Avoids profile ((pref (outwardLeft a 0) n).map Subtype.val)) ∧
      (∀ n, Avoids profile ((pref (outwardRight a 0) n).map Subtype.val)) ∧
      localValue a 0 = x := by
  let S := fun v : RealRow I M alive => x ∈ v.target
  obtain ⟨u,v,uf,vf,ul,vl,ua,va,he⟩ := realize_of_closed profile x s.arms S RealRow.arms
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
    root_fixed profile u v (smallerRoot profile.leftRoot s.left u hl uf)
      (smallerRoot profile.rightRoot s.right v hr vf),
    rooted_windows profile u v ne ua va,
    (by simpa only [a,root_left] using ua),
    (by simpa only [a,root_right] using va),
    (by simpa only [localValue,a0,E,F,Nat.cast_ofNat] using he)⟩

theorem sharp_realize (I : Input) (D : Atlas) (alive : ByteArray) (cells : ℕ → List Cell)
    (ok : acceptSharp I D alive cells = true) (x : ℝ)
    (hx : x ∈ Set.Icc (profile.cap : ℝ) (sharpSpan.hi : ℝ)) :
    ∃ a : BiSequence, (∀ k, (a k).val ≤ 3) ∧
      (∀ z d, rootAt profile z = some d → (a z).val = d) ∧
      ArmWindows profile (fun z => (a z).val) ∧
      (∀ n, Avoids profile ((pref (outwardLeft a 0) n).map Subtype.val)) ∧
      (∀ n, Avoids profile ((pref (outwardRight a 0) n).map Subtype.val)) ∧
      localValue a 0 = x := by
  simp only [acceptSharp,Bool.and_eq_true,decide_eq_true_eq,List.all_eq_true,List.mem_range,
    Bool.or_eq_true] at ok
  rcases ok with ⟨⟨⟨⟨_,ha⟩,hr⟩,hp⟩,hc⟩
  let G := checkAtlas_sound I D profile ha
  obtain ⟨s,l,r,mem⟩ := entry_of_roots G sharpSpan sharpRoots hr
    (show sharpSpan.mem x from ⟨by simpa [sharpSpan,R46RootData.span,profile] using hx.1,hx.2⟩)
  have order (j : ℕ) (hj : j < I.types) : (band I j).lo ≤ (band I j).hi := by
    have h : 0 ≤ (band I j).lo ∧ (band I j).lo ≤ (band I j).hi ∧ (band I j).hi ≤ 1 :=
      of_decide_eq_true (G.bands j hj)
    exact h.2.1
  exact sharp_realize_of_rows (G.transports ne) hp cells hc order s mem l r

theorem sharp_markov_sound (I : Input) (D : Atlas) (alive : ByteArray) (cells : ℕ → List Cell)
    (ok : acceptSharp I D alive cells = true) :
    Set.Icc (profile.cap : ℝ) (sharpSpan.hi : ℝ) ⊆ ternaryMarkovSpectrum := by
  intro x hx
  obtain ⟨a,hd,hf,hb,_,_,hh⟩ := sharp_realize I D alive cells ok x hx
  exact sharp_markov_of_rooted a hd hf hb hx.1 hh

#print axioms sharp_realize
#print axioms sharp_markov_sound
end Berstein.R46Guard
