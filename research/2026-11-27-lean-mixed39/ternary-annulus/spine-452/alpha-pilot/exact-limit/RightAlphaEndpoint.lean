import RightAlphaPeak

namespace Berstein.RightAnnulus
open HallRay.ContinuedFraction Berstein.GuardTree Berstein.GuardCases Berstein.PeriodicLabels
open Berstein.RightProtectedSplice Berstein.ProtectedRightGuard Berstein.RightAnnulusWindow
open Berstein.GraphCertificate Berstein.TernaryGraphLift Berstein.SemanticAtlas Berstein.FixedExceptionSuffix

theorem initial_periodic (a : SeedArm) (u : Nat → PartialQuotient)
    (hh : a.head.length = 15) (hu : pref u (a.word 5).length = a.word 5)
    (i : Nat) (h : i < 51) :
    u i = digit (prepend a.head repeated) i := by
  have PL : period.length = 12 := by decide +kernel
  have H : i < (a.word 5).length := by
    simp only [SeedArm.word,List.length_append,repeatWord_length,hh,PL]
    omega
  have E := congrArg (fun l : Word => l[i]?) hu
  have U : u i = (a.word 5)[i] := by
    simpa only [pref,List.getElem?_map,List.getElem?_range H,Option.map_some,
      List.getElem?_eq_getElem H,Option.some.injEq] using E
  rw [U]
  unfold SeedArm.word
  rw [List.getElem_append_left (by rw [List.length_append,repeatWord_length,hh,PL]; omega)]
  by_cases hk : i < 15
  · have hh' : i < a.head.length := by omega
    rw [List.getElem_append_left hh']
    simp only [digit,prepend,repeated,List.append_nil,if_pos hh',List.getElem?_eq_getElem hh',
      Option.getD_some]
  · rw [List.getElem_append_right (by omega : a.head.length ≤ i),repeatWord_get]
    have hn : ¬i<a.head.length := by omega
    simp only [digit,prepend,repeated,List.append_nil,if_neg hn]
    rw [List.getElem?_eq_getElem (Nat.mod_lt _ (by omega)),Option.getD_some]

theorem reference_for_alpha {I : Input} {D : Atlas} {A : ByteArray}
    (G : Good I D annulusProfile)
    (prep : ∀ i < I.states, SparseGraph.checkRatios (side I i) = true)
    (cells : Nat → List Cell)
    (checks : ∀ g < I.states*I.states, SparseGrouped.checkGeometry I A g (cells g) = true)
    (a : CertifiedSeed) (ok : certifiedSeed I D A a = true) :
    ∃ U V : Nat → PartialQuotient, ∃ p : Profile, ∃ ts : List (Int × String),
      (∀ i < 51, alphaL i = U i) ∧ (∀ i < 51, alphaR i = V i) ∧ p.cap = cap ∧
      75 ≤ p.leftRoot.length ∧ 75 ≤ p.rightRoot.length ∧ checkAll p ts = true ∧
      (∀ j d, rootAt p j = some d → (rooted U V j).val = d) ∧
      NewBanFree p (fun j => (rooted U V j).val) := by
  simp only [certifiedSeed,Bool.and_eq_true,beq_iff_eq] at ok
  obtain ⟨⟨⟨⟨addr,ratio⟩,height⟩,_⟩,guards⟩ := ok
  have hh := (Bool.and_eq_true_iff.mp (Bool.and_eq_true_iff.mp height).1).1
  obtain ⟨el,er⟩ := by simpa only [Bool.and_eq_true,beq_iff_eq] using hh
  have chain := Bool.and_eq_true_iff.mp addr
  have ⟨both,bounds⟩ := Bool.and_eq_true_iff.mp chain.1
  have ⟨gl,gr⟩ := Bool.and_eq_true_iff.mp both
  obtain ⟨left,cutl,_⟩ := all_scale_arm a.data.left five_bans gl 4
  obtain ⟨right,cutr,_⟩ := all_scale_arm a.data.right five_bans gr 4
  have kb : a.data.bin < I.bins := (of_decide_eq_true bounds).2.1
  have order : a.data.bandsLo ≤ a.data.bandsHi := (of_decide_eq_true bounds).2.2.2
  have lb : a.data.left.state < I.states := left.2.2.2.2.2
  have rb : a.data.right.state < I.states := right.2.2.2.2.2
  have H := scale_ratio_certificate (numerical_atlas G) a.data lb rb kb ratio 4
  let M := (numerical_atlas G).model
  let x := joinAt M a.data.left.state a.data.right.state (a.data.left.word 5) (a.data.right.word 5) a.data.bandsLo
  have hx : x ∈ Set.Icc x (joinAt M a.data.left.state a.data.right.state
      (a.data.left.word 5) (a.data.right.word 5) a.data.bandsHi) :=
    ⟨le_rfl,joinAt_mono M _ _ _ _ left right (Rat.cast_le.mpr order)⟩
  obtain ⟨u,v,ul,vr,_,_,lu,lv,_⟩ :=
    realize_scale_address G five_bans ne_bans prep cells checks a.data addr 4 H hx
  let p := mkProfile ((a.data.left.word 5).map Subtype.val) ((a.data.right.word 5).map Subtype.val) cap
  have p5 : p = a.data.template.profile 5 cap := by
    obtain ⟨l,r⟩ := seed_template I D a.data height 5
    simp only [p,Template.profile,l,r]
  have HHl : a.data.left.head.length = 15 := by rw [el]; decide +kernel
  have HHr : a.data.right.head.length = 15 := by rw [er]; decide +kernel
  have L : ∀ i < 51, alphaL i = u i := by
    intro i hi
    have q := initial_periodic a.data.left u HHl ul i hi
    rwa [el,← alphaL,eq_comm] at q
  have R : ∀ i < 51, alphaR i = v i := by
    intro i hi
    have q := initial_periodic a.data.right v HHr vr i hi
    rwa [er,← alphaR,eq_comm] at q
  have PL : period.length = 12 := by decide +kernel
  have pl : 75 ≤ p.leftRoot.length := by
    simp [p,mkProfile,SeedArm.word,repeatWord_length,PL,HHl]
    omega
  have pr : 75 ≤ p.rightRoot.length := by
    simp [p,mkProfile,SeedArm.word,repeatWord_length,PL,HHr]
    omega
  have pass : checkAll p (sGuard a 5) = true := by
    rw [p5]
    exact List.all_eq_true.mp guards 4 (by decide)
  have cl : (a.data.left.frozen 4).length = p.leftRoot.length-4 := by
    have z := congrArg List.length cutl
    have C : a.data.left.collar.length=4 := by
      simp only [checkArm,Bool.and_eq_true,decide_eq_true_eq,beq_iff_eq] at gl
      exact gl.1.1.1.1.1.1.1.2.2
    simp only [List.length_map,List.length_append,C] at z
    change (a.data.left.word 5).length = (a.data.left.frozen 4).length+4 at z
    simp only [p,mkProfile,List.length_map]
    omega
  have cr : (a.data.right.frozen 4).length = p.rightRoot.length-4 := by
    have z := congrArg List.length cutr
    have C : a.data.right.collar.length=4 := by
      simp only [checkArm,Bool.and_eq_true,decide_eq_true_eq,beq_iff_eq] at gr
      exact gr.1.1.1.1.1.1.1.2.2
    simp only [List.length_map,List.length_append,C] at z
    change (a.data.right.word 5).length = (a.data.right.frozen 4).length+4 at z
    simp only [p,mkProfile,List.length_map]
    omega
  refine ⟨u,v,p,sGuard a 5,L,R,rfl,pl,pr,pass,?_,?_⟩
  · exact rooted_fixed p u v (by simpa only [p,mkProfile,List.length_map] using congrArg (List.map Subtype.val) ul)
      (by simpa only [p,mkProfile,List.length_map] using congrArg (List.map Subtype.val) vr)
  · apply from_arm_collars
    · change ∀ k, Avoids p (((pref u k).map Subtype.val).drop (p.leftRoot.length-4))
      rw [← cl]
      exact lu
    · change ∀ k, Avoids p (((pref v k).map Subtype.val).drop (p.rightRoot.length-4))
      rw [← cr]
      exact lv

theorem alpha_guard_of (U V : Nat → PartialQuotient) (p : Profile) (ts : List (Int × String))
    (capE : p.cap = cap) (pl : 75 ≤ p.leftRoot.length) (pr : 75 ≤ p.rightRoot.length)
    (pass : checkAll p ts = true)
    (fixed : ∀ j d, rootAt p j = some d → (rooted U V j).val = d)
    (legal : NewBanFree p (fun j => (rooted U V j).val))
    (u v : Nat → PartialQuotient)
    (hu : ∀ i, (u i).val ≤ 3) (hv : ∀ i, (v i).val ≤ 3)
    (l : ∀ i < 51, u i = U i) (r : ∀ i < 51, v i = V i)
    (pu : phasedArm u) (pv : phasedArm v) (j : Int) (hj : j ≠ 0) :
    ((rooted u v j).val : ℝ) + value 0 (outwardLeft (rooted u v) j) +
      value 0 (outwardRight (rooted u v) j) ≤ (cap : ℝ) := by
  by_cases h : -27 ≤ j ∧ j ≤ 27
  · exact near_peak u v U V hu hv l r p capE pl pr ts pass fixed legal j hj h.1 h.2
  · exact far_peak u v hu hv pu pv j (by omega)

theorem alpha_member {I : Input} {D : Atlas} {A : ByteArray}
    (G : Good I D annulusProfile)
    (prep : ∀ i < I.states, SparseGraph.checkRatios (side I i) = true)
    (cells : Nat → List Cell)
    (checks : ∀ g < I.states*I.states, SparseGrouped.checkGeometry I A g (cells g) = true)
    (a : CertifiedSeed) (ok : certifiedSeed I D A a = true) :
    limitHeight ∈ spectralTarget := by
  obtain ⟨U,V,p,ts,L,R,c,pl,pr,pass,F,legal⟩ := reference_for_alpha G prep cells checks a ok
  have H := alpha_mark_bracket
  rw [alpha_mark_value] at H
  have hc : (cap : ℝ) ≤ limitHeight := by
    unfold limitHeight cap
    push_cast
    linarith only [H.1]
  have c2 : (2 : ℝ) < limitHeight := lt_of_lt_of_le (by norm_num [cap]) hc
  have hu : ∀ i, (alphaL i).val ≤ 3 := digit_ternary _ (by decide +revert) (by decide +revert)
  have hv : ∀ i, (alphaR i).val ≤ 3 := digit_ternary _ (by decide +revert) (by decide +revert)
  have h0 : 3+value 0 alphaL+value 0 alphaR = limitHeight := alpha_mark_value
  apply both_of_padding 45 alphaL alphaR hu hv c2 h0
  · intro j hj
    exact (alpha_guard_of U V p ts c pl pr pass F legal alphaL alphaR hu hv L R
      (phased_uncut alphaL alphaL_cyclic) (phased_uncut alphaR alphaR_cyclic) j hj).trans hc
  · intro k
    dsimp only
    intro j hj
    let N := radius 45 k
    have big : 51 ≤ N := by unfold N radius; omega
    have sync : (N-15)%12 = 0 := by unfold N radius; omega
    have pL (i : Nat) (hi : i < 51) : padAt alphaL N i = U i := by
      rw [padAt,if_pos (by omega),L i hi]
    have pR (i : Nat) (hi : i < 51) : padAt alphaR N i = V i := by
      rw [padAt,if_pos (by omega),R i hi]
    exact (alpha_guard_of U V p ts c pl pr pass F legal _ _ (padAt_digits alphaL hu N)
      (padAt_digits alphaR hv N) pL pR (phased_cut alphaL alphaL_cyclic N sync)
      (phased_cut alphaR alphaR_cyclic N sync) j hj).trans hc

theorem right_with_exact_limit {I : Input} {D : Atlas} {A : ByteArray} (G : Good I D annulusProfile)
    (prep : ∀ i < I.states, SparseGraph.checkRatios (side I i) = true)
    (cells : Nat → List Cell)
    (checks : ∀ g < I.states*I.states, SparseGrouped.checkGeometry I A g (cells g) = true)
    (a : CertifiedSeed) (as : List CertifiedSeed) (pass : checkClosedData I D A a as = true)
    (lo : ℝ) (finite : Set.Icc lo (finiteRight : ℝ) ⊆ spectralTarget) :
    Set.Icc lo limitHeight ⊆ spectralTarget := by
  have Aok : certifiedSeed I D A a = true := by
    simp only [checkClosedData,Bool.and_eq_true,List.all_cons] at pass
    exact pass.1.1.1.1
  exact closed_right G prep cells checks a as pass lo finite (alpha_member G prep cells checks a Aok)

#print axioms alpha_member
#print axioms right_with_exact_limit
end Berstein.RightAnnulus
