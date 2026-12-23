import AnnulusScaleSeed

namespace Berstein.RightAnnulus
open HallRay.ContinuedFraction Berstein.GraphCertificate Berstein.TernaryGraphLift
open Berstein.SemanticAtlas Berstein.FixedExceptionSuffix Berstein.GuardCases Berstein.GuardTree

structure SeedPair where
  left : SeedArm
  right : SeedArm
  geometry : Nat
  exp : Int
  bin : Nat
  bandsLo : ℚ
  bandsHi : ℚ
  types : List Nat

def checkScaleAddresses (I : Input) (D : Atlas) (p : Profile) (A : ByteArray) (s : SeedPair) : Bool :=
  checkArm I D p s.left && checkArm I D p s.right &&
  decide (s.left.state*I.states+s.right.state = s.geometry ∧
    s.bin < I.bins ∧ I.firstExponent+(s.bin : Int) = s.exp ∧
    s.bandsLo ≤ s.bandsHi) &&
  rootBands I A s.left.state s.right.state s.bin s.bandsLo s.bandsHi s.types

/-- The actual 45 unchanged graph addresses give every height between
their algebraic band edges once the uniform-scale ratio is certified.
This theorem leaves numerical inequality checking separate. -/
theorem realize_scale_address {I : Input} {D : Atlas} {p : Profile} {A : ByteArray}
    (G : Good I D p)
    (five : ∀ b ∈ p.bans, b.length = 5)
    (ne : ∀ b ∈ p.bans, b ≠ [])
    (prep : ∀ i < I.states, SparseGraph.checkRatios (side I i) = true)
    (cells : Nat → List Cell)
    (checks : ∀ g < I.states*I.states, SparseGrouped.checkGeometry I A g (cells g) = true)
    (s : SeedPair) (pass : checkScaleAddresses I D p A s = true) (n : Nat)
    (ratio : TernaryGraphLift.scale (numerical_atlas G).model s.right.state (s.right.word (n+1)) /
      TernaryGraphLift.scale (numerical_atlas G).model s.left.state (s.left.word (n+1)) ∈
        Set.Icc ((numerical_atlas G).model.cuts s.bin) ((numerical_atlas G).model.cuts (s.bin+1)))
    {x : ℝ}
    (hx : x ∈ Set.Icc (joinAt (numerical_atlas G).model s.left.state s.right.state
                      (s.left.word (n+1)) (s.right.word (n+1)) s.bandsLo)
                      (joinAt (numerical_atlas G).model s.left.state s.right.state
                      (s.left.word (n+1)) (s.right.word (n+1)) s.bandsHi)) :
    ∃ u v : Nat → PartialQuotient,
      pref u (s.left.word (n+1)).length = s.left.word (n+1) ∧
      pref v (s.right.word (n+1)).length = s.right.word (n+1) ∧
      (∀ j, (u j).val ≤ 3) ∧ (∀ j, (v j).val ≤ 3) ∧
      (∀ j, Avoids p (((pref u j).map Subtype.val).drop (s.left.frozen n).length)) ∧
      (∀ j, Avoids p (((pref v j).map Subtype.val).drop (s.right.frozen n).length)) ∧
      (3 : ℝ) + value 0 u + value 0 v = x := by
  simp only [checkScaleAddresses,Bool.and_eq_true,decide_eq_true_eq] at pass
  obtain ⟨⟨⟨lc,rc⟩,_,kb,_,ord⟩,bands⟩ := pass
  have na := numerical_atlas G
  obtain ⟨lw,lcut,ls⟩ := all_scale_arm s.left five lc n
  obtain ⟨rw,rcut,rs⟩ := all_scale_arm s.right five rc n
  have L : s.left.state < I.states := lw.2.2.2.2.2
  have R : s.right.state < I.states := rw.2.2.2.2.2
  obtain ⟨a,aL,aR,il,ir,mem⟩ := exact_address s.left.state s.right.state s.bin L R kb _ _ lw rw ratio
    s.bandsLo s.bandsHi ord s.types bands hx
  have scl : a.left.map Subtype.val = (s.left.frozen n).map Subtype.val ++ (s.left.collar.map Subtype.val ++ []) := by
    rw [List.append_nil,aL,lcut]
  have scr : a.right.map Subtype.val = (s.right.frozen n).map Subtype.val ++ (s.right.collar.map Subtype.val ++ []) := by
    rw [List.append_nil,aR,rcut]
  have al : LegalCut p ((s.left.frozen n).map Subtype.val) (s.left.collar.map Subtype.val) []
      (desc D a.li).suffix := il ▸ ls
  have ar : LegalCut p ((s.right.frozen n).map Subtype.val) (s.right.collar.map Subtype.val) []
      (desc D a.ri).suffix := ir ▸ rs
  have order (j : Nat) (hj : j < I.types) : (band I j).lo ≤ (band I j).hi :=
    (of_decide_eq_true (G.bands j hj)).2.1
  let c : CutRow G A ((s.left.frozen n).map Subtype.val) (s.left.collar.map Subtype.val)
      ((s.right.frozen n).map Subtype.val) (s.right.collar.map Subtype.val) :=
    ⟨a,[],[],scl,scr,al,ar⟩
  simpa only [c,aL,aR,List.length_map] using realize_cut G ne prep cells checks order c mem

#print axioms realize_scale_address
end Berstein.RightAnnulus
