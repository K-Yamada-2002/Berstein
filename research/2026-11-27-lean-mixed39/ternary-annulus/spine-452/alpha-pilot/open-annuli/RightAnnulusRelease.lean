import AnnulusSeedTemplate

namespace Berstein.RightAnnulus
open HallRay.ContinuedFraction Berstein.GuardTree Berstein.GuardCases
open Berstein.RightAnnulusWindow Berstein.ProtectedRightGuard
open Berstein.GraphCertificate Berstein.TernaryGraphLift Berstein.SemanticAtlas Berstein.FixedExceptionSuffix

def spectralTarget : Set ℝ :=
  { t | (∃ s : BiSequence, (∀ j, (s j).val ≤ 3) ∧ BddAbove (Set.range (localValue s)) ∧
    t = markovValue s) ∧ t ∈ Berstein.Perron.classicalSpectrum }

def annulusProfile : Profile := ⟨[],[],protectedBans,cap⟩
theorem five_bans : ∀ b ∈ annulusProfile.bans, b.length = 5 := by
  intro b hb
  simp [annulusProfile,protectedBans] at hb
  rcases hb with rfl|rfl|rfl <;> rfl
theorem ne_bans : ∀ b ∈ annulusProfile.bans, b ≠ [] := by
  intro b hb ee
  have H := five_bans b hb
  simp [ee] at H

structure CertifiedSeed where
  data : SeedPair
  guards : List (List (Int × String))

def sGuard (a : CertifiedSeed) (n : Nat) : List (Int × String) :=
  a.guards[n-1]?.getD []

def certifiedSeed (I : Input) (D : Atlas) (A : ByteArray) (a : CertifiedSeed) : Bool :=
  checkScaleAddresses I D annulusProfile A a.data && checkScaleRatio I D a.data &&
  checkHeightSeed I D a.data && a.guards.length == 5 &&
  (List.range 5).all (fun k => checkAll (a.data.template.profile (k+1) cap) (sGuard a (k+1)))

theorem certified_seed_sound {I : Input} {D : Atlas} {A : ByteArray}
    (G : Good I D annulusProfile)
    (prep : ∀ i < I.states, SparseGraph.checkRatios (side I i) = true)
    (cells : Nat → List Cell)
    (checks : ∀ g < I.states*I.states, SparseGrouped.checkGeometry I A g (cells g) = true)
    (a : CertifiedSeed) (ok : certifiedSeed I D A a = true) (n : Nat)
    {x : ℝ}
    (hx : x ∈ Set.Icc
      (joinAt (numerical_atlas G).model a.data.left.state a.data.right.state
        (a.data.left.word (n+1)) (a.data.right.word (n+1)) a.data.bandsLo)
      (joinAt (numerical_atlas G).model a.data.left.state a.data.right.state
        (a.data.left.word (n+1)) (a.data.right.word (n+1)) a.data.bandsHi)) :
    x ∈ spectralTarget := by
  simp only [certifiedSeed,Bool.and_eq_true,beq_iff_eq] at ok
  obtain ⟨⟨⟨⟨addr,ratio⟩,height⟩,_⟩,guards⟩ := ok
  have head := Bool.and_eq_true_iff.mp addr
  have ⟨both,bounds⟩ := Bool.and_eq_true_iff.mp head.1
  have ⟨gl,gr⟩ := Bool.and_eq_true_iff.mp both
  have left := (all_scale_arm a.data.left five_bans gl n).1
  have right := (all_scale_arm a.data.right five_bans gr n).1
  have kb : a.data.bin < I.bins := (of_decide_eq_true bounds).2.1
  have lb : a.data.left.state < I.states := left.2.2.2.2.2
  have rb : a.data.right.state < I.states := right.2.2.2.2.2
  have H := scale_ratio_certificate (numerical_atlas G) a.data lb rb kb ratio n
  obtain ⟨u,v,ul,vr,hu,hv,lu,lv,C⟩ :=
    realize_scale_address G five_bans ne_bans prep cells checks a.data addr n H hx
  obtain ⟨el,er⟩ := seed_template I D a.data height (n+1)
  have EL : (a.data.template.profile (n+1) cap).leftRoot = (a.data.left.word (n+1)).map Subtype.val := by
    simp only [Template.profile,mkProfile,el]
  have ER : (a.data.template.profile (n+1) cap).rightRoot = (a.data.right.word (n+1)).map Subtype.val := by
    simp only [Template.profile,mkProfile,er]
  have ql : (a.data.left.frozen n).length = (a.data.template.profile (n+1) cap).leftRoot.length-4 := by
    have F := congrArg List.length (all_scale_arm a.data.left five_bans gl n).2.1
    have c : a.data.left.collar.length = 4 := by
      simp only [checkArm,Bool.and_eq_true,decide_eq_true_eq,beq_iff_eq] at gl
      exact gl.1.1.1.1.1.1.1.2.2
    rw [EL,List.length_map]; simp only [List.length_append,List.length_map,c] at F
    omega
  have qr : (a.data.right.frozen n).length = (a.data.template.profile (n+1) cap).rightRoot.length-4 := by
    have F := congrArg List.length (all_scale_arm a.data.right five_bans gr n).2.1
    have c : a.data.right.collar.length = 4 := by
      simp only [checkArm,Bool.and_eq_true,decide_eq_true_eq,beq_iff_eq] at gr
      exact gr.1.1.1.1.1.1.1.2.2
    rw [ER,List.length_map]; simp only [List.length_append,List.length_map,c] at F
    omega
  let j := min (n+1) 5
  have ji : j-1 ∈ List.range 5 := List.mem_range.mpr (by dsimp [j]; omega)
  have gv := List.all_eq_true.mp guards (j-1) ji
  rw [show j-1+1=j by dsimp [j]; omega] at gv
  have c0 : (cap : ℝ) ≤ x := (cap_height (numerical_atlas G) a.data lb rb n height).trans hx.1
  have c2 : (2 : ℝ) < x := lt_of_lt_of_le (by norm_num [cap]) c0
  exact template_height_both a.data.template (n+1) cap (sGuard a j) gv u v hu hv
    (by rw [EL,List.length_map,ul])
    (by rw [ER,List.length_map,vr])
    (by rw [← ql]; simpa only [Avoids,annulusProfile,Template.profile,mkProfile] using lu)
    (by rw [← qr]; simpa only [Avoids,annulusProfile,Template.profile,mkProfile] using lv)
    c0 c2 C

#print axioms certified_seed_sound
end Berstein.RightAnnulus

namespace Berstein.RightAnnulus
open HallRay.ContinuedFraction Berstein.GuardTree Berstein.GuardCases
open Berstein.RightAnnulusWindow Berstein.ProtectedRightGuard
open Berstein.GraphCertificate Berstein.TernaryGraphLift Berstein.SemanticAtlas Berstein.FixedExceptionSuffix
open Berstein.QBounds Set

def lastOf (a : CertifiedSeed) : List CertifiedSeed → CertifiedSeed
  | [] => a
  | b::rest => lastOf b rest

def checkLinks (I : Input) (D : Atlas) (a : CertifiedSeed) : List CertifiedSeed → Bool
  | [] => true
  | b::rest => checkNeighbors I D a.data b.data && checkLinks I D b rest

def finiteRight : ℚ := 22603971129460006888483/5000000000000000000000

def checkClosedData (I : Input) (D : Atlas) (A : ByteArray) (a : CertifiedSeed) (as : List CertifiedSeed) : Bool :=
  (a::as).all (certifiedSeed I D A) && checkLinks I D a as &&
  checkScaleLink I D a.data (lastOf a as).data && checkFirst I D a.data finiteRight

private theorem address_parts {I : Input} {D : Atlas} {A : ByteArray} {a : CertifiedSeed}
    (ok : certifiedSeed I D A a = true) :
    a.data.left.state < I.states ∧ a.data.right.state < I.states ∧
    checkHeightSeed I D a.data = true ∧ pairOK I D a.data unitScaleBox = true := by
  simp only [certifiedSeed,Bool.and_eq_true] at ok
  obtain ⟨⟨⟨⟨ha,hr⟩,ht⟩,hg⟩,hg'⟩ := ok
  have ha₀ := (Bool.and_eq_true_iff.mp ha).1
  have ha₁ := (Bool.and_eq_true_iff.mp ha₀).1
  have ⟨gl,gr⟩ := Bool.and_eq_true_iff.mp ha₁
  have hl : a.data.left.state < I.states := (all_scale_arm a.data.left five_bans gl 0).1.2.2.2.2.2
  have hh : a.data.right.state < I.states := (all_scale_arm a.data.right five_bans gr 0).1.2.2.2.2.2
  have v := (Bool.and_eq_true_iff.mp (Bool.and_eq_true_iff.mp ht).1).2
  exact ⟨hl,hh,ht,v⟩

private theorem last_mem (a : CertifiedSeed) (x : List CertifiedSeed) :
    lastOf a x ∈ a::x := by
  induction x generalizing a with
  | nil => simp [lastOf]
  | cons b t ih => exact List.mem_cons.mpr (Or.inr (ih b))

noncomputable def realEdge {I : Input} {p : Profile} (M : Model I p) (a : CertifiedSeed)
    (q : ℚ) (n : Nat) : ℝ :=
  joinAt M a.data.left.state a.data.right.state (a.data.left.word (n+1)) (a.data.right.word (n+1)) q

theorem edge_eq {I : Input} {D : Atlas} {p : Profile} (M : Model I p) (a : CertifiedSeed)
    (h : checkHeightSeed I D a.data = true) (q : ℚ) (n : Nat) :
    realEdge M a q n = limitHeight + (scale mP pP)^(n+1)*totalOffset M a.data ((scale mP pP)^(n+1)) q := by
  simp only [checkHeightSeed,Bool.and_eq_true,beq_iff_eq] at h
  obtain ⟨⟨⟨l,r⟩,_⟩,_⟩ := h
  rw [realEdge,actual_height_eq,l,r,limitHeight]

theorem fixed_level {I : Input} {D : Atlas} {A : ByteArray} (G : Good I D annulusProfile)
    (prep : ∀ i < I.states, SparseGraph.checkRatios (side I i) = true)
    (cells : Nat → List Cell)
    (checks : ∀ g < I.states*I.states, SparseGrouped.checkGeometry I A g (cells g) = true)
    (n : Nat) (a : CertifiedSeed) (as : List CertifiedSeed)
    (ok : (a::as).all (certifiedSeed I D A) = true) (links : checkLinks I D a as = true) :
    Set.Icc (realEdge (numerical_atlas G).model a a.data.bandsLo n)
      (realEdge (numerical_atlas G).model (lastOf a as) (lastOf a as).data.bandsHi n) ⊆ spectralTarget := by
  induction as generalizing a with
  | nil =>
    intro x hx
    exact certified_seed_sound G prep cells checks a (List.all_eq_true.mp ok _ (by simp)) n hx
  | cons b rest ih =>
    intro x hx
    have oka := List.all_eq_true.mp ok a (by simp)
    have okb := List.all_eq_true.mp ok b (by simp)
    by_cases h : x ≤ realEdge (numerical_atlas G).model a a.data.bandsHi n
    · exact certified_seed_sound G prep cells checks a oka n ⟨hx.1,h⟩
    · have ⟨la,ra,ha,pa⟩ := address_parts oka
      have ⟨lb,rb,hb,pb⟩ := address_parts okb
      have ⟨nd,tl⟩ := Bool.and_eq_true_iff.mp links
      have Z := unit_scale_mem (scale_range n)
      have H := neighbors_sound (numerical_atlas G) a.data b.data la ra lb rb pa pb nd Z
      have link : realEdge (numerical_atlas G).model b b.data.bandsLo n ≤
          realEdge (numerical_atlas G).model a a.data.bandsHi n := by
        rw [edge_eq _ _ hb,edge_eq _ _ ha]
        exact add_le_add (le_refl _) (mul_le_mul_of_nonneg_left H (scale_range n).1)
      have ok' : (b::rest).all (certifiedSeed I D A) = true := (Bool.and_eq_true_iff.mp ok).2
      exact ih b ok' tl ⟨link.trans (lt_of_not_ge h).le,hx.2⟩

private theorem offset_continuous (h s : Word) (x : ℝ)
    (nonzero : affineDen (cfM h) (cfM s) pP qP x 0 ≠ 0) :
    ContinuousAt (endpointOffset h s x) 0 := by
  unfold endpointOffset
  apply continuousAt_const.div _ nonzero
  unfold affineDen
  exact continuousAt_const.add ((continuousAt_id.mul continuousAt_const).mul continuousAt_const)

private theorem high_continuous {I : Input} {D : Atlas} {A : ByteArray} (G : Good I D annulusProfile)
    (a : CertifiedSeed) (ok : certifiedSeed I D A a = true) :
    ContinuousAt (fun z => totalOffset (numerical_atlas G).model a.data z a.data.bandsHi) 0 := by
  have ⟨lc,rc,ht,pa⟩ := address_parts ok
  let M := (numerical_atlas G).model
  have H := (Bool.and_eq_true_iff.mp pa)
  have J := (Bool.and_eq_true_iff.mp H.1)
  have K := (Bool.and_eq_true_iff.mp J.1)
  have Z : unitScaleBox.mem (0 : ℝ) := unit_scale_mem ⟨le_rfl,period_scale_bounds.1.le⟩
  have endpoint (s : SeedArm) (hs : s.state < I.states) (k : Nat) (hk : k < (side I s.state).tails.size)
      (ok : endOK s.head s.post (tightRaw D s.state k) unitScaleBox = true) :
      ContinuousAt (endpointOffset s.head s.post (M.raw s.state k)) 0 := by
    apply offset_continuous
    have A := den_box s.head s.post _ _ (tight_raw_sound (numerical_atlas G) _ _ hs hk) Z
    exact (positiveTest_sound _ _ A (Bool.and_eq_true_iff.mp ok).2).ne'
  have u (s : SeedArm) (hs : s.state < I.states)
      (l : endOK s.head s.post (tightRaw D s.state (lowerID I s)) unitScaleBox = true)
      (r : endOK s.head s.post (tightRaw D s.state (upperID I s)) unitScaleBox = true) :
      ContinuousAt (fun z => armOffset M s z a.data.bandsHi) 0 := by
    have hf := G.side_facts s.state hs
    have lo : lowerID I s < (side I s.state).tails.size := by rw [lowerID,hf.header.2.1]; exact hf.header.1
    have hi : upperID I s < (side I s.state).tails.size := hf.header.2.2.1
    unfold armOffset Berstein.DirectChart.mix
    exact (continuousAt_const.mul (endpoint s hs _ lo l)).add
      (continuousAt_const.mul (endpoint s hs _ hi r))
  exact (u a.data.left lc K.1 K.2).add (u a.data.right rc J.2 H.2)

/-- All positive levels are covered, and the only endpoint hypothesis is
membership of the exact limit itself. `open_right` below does not use it. -/
theorem closed_right {I : Input} {D : Atlas} {A : ByteArray} (G : Good I D annulusProfile)
    (prep : ∀ i < I.states, SparseGraph.checkRatios (side I i) = true)
    (cells : Nat → List Cell)
    (checks : ∀ g < I.states*I.states, SparseGrouped.checkGeometry I A g (cells g) = true)
    (a : CertifiedSeed) (as : List CertifiedSeed) (pass : checkClosedData I D A a as = true)
    (lo : ℝ) (finite : Set.Icc lo (finiteRight : ℝ) ⊆ spectralTarget) (alpha : limitHeight ∈ spectralTarget) :
    Set.Icc lo limitHeight ⊆ spectralTarget := by
  simp only [checkClosedData,Bool.and_eq_true] at pass
  obtain ⟨⟨⟨ok,links⟩,scaleLink⟩,first⟩ := pass
  let b := lastOf a as
  let M := (numerical_atlas G).model
  have Aok := List.all_eq_true.mp ok a (by simp)
  have Bok := List.all_eq_true.mp ok b (last_mem a as)
  obtain ⟨al,ar,ha,pa⟩ := address_parts Aok
  obtain ⟨bl,br,hb,pb⟩ := address_parts Bok
  let L := fun z => totalOffset M a.data z a.data.bandsLo
  let H := fun z => totalOffset M b.data z b.data.bandsHi
  apply positive_stack_glue limitHeight lo (finiteRight : ℝ) L H finite alpha
  · exact first_sound (numerical_atlas G) a.data al ar finiteRight first
  · exact high_continuous G b Bok
  · intro n
    rw [← edge_eq M a ha,← edge_eq M b hb]
    exact fixed_level G prep cells checks n a as ok links
  · intro z hz
    exact scale_link_sound (numerical_atlas G) a.data b.data al ar bl br pa pb scaleLink hz

theorem open_right {I : Input} {D : Atlas} {A : ByteArray} (G : Good I D annulusProfile)
    (prep : ∀ i < I.states, SparseGraph.checkRatios (side I i) = true)
    (cells : Nat → List Cell)
    (checks : ∀ g < I.states*I.states, SparseGrouped.checkGeometry I A g (cells g) = true)
    (a : CertifiedSeed) (as : List CertifiedSeed) (pass : checkClosedData I D A a as = true)
    (lo : ℝ) (finite : Set.Icc lo (finiteRight : ℝ) ⊆ spectralTarget) :
    Set.Ico lo limitHeight ⊆ spectralTarget := by
  simp only [checkClosedData,Bool.and_eq_true] at pass
  obtain ⟨⟨⟨ok,links⟩,scaleLink⟩,first⟩ := pass
  let b := lastOf a as
  let M := (numerical_atlas G).model
  have Aok := List.all_eq_true.mp ok a (by simp)
  have Bok := List.all_eq_true.mp ok b (last_mem a as)
  obtain ⟨al,ar,ha,pa⟩ := address_parts Aok
  obtain ⟨bl,br,hb,pb⟩ := address_parts Bok
  let L := fun z => totalOffset M a.data z a.data.bandsLo
  let H := fun z => totalOffset M b.data z b.data.bandsHi
  have result : Set.Icc lo limitHeight ⊆ spectralTarget ∪ {limitHeight} := by
    apply positive_stack_glue limitHeight lo (finiteRight : ℝ) L H
    · exact finite.trans Set.subset_union_left
    · exact Or.inr rfl
    · exact first_sound (numerical_atlas G) a.data al ar finiteRight first
    · exact high_continuous G b Bok
    · intro n
      rw [← edge_eq M a ha,← edge_eq M b hb]
      exact (fixed_level G prep cells checks n a as ok links).trans Set.subset_union_left
    · intro z hz
      exact scale_link_sound (numerical_atlas G) a.data b.data al ar bl br pa pb scaleLink hz
  intro x hx
  exact (result ⟨hx.1,hx.2.le⟩).resolve_right hx.2.ne

#print axioms open_right
#print axioms fixed_level
#print axioms closed_right
end Berstein.RightAnnulus
