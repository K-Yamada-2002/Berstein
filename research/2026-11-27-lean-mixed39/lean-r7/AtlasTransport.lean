import AtlasProof

namespace Berstein.SemanticAtlas
open HallRay.ContinuedFraction Berstein.GraphCertificate Berstein.GuardCases
open Berstein.PeriodicLabels Berstein.TernaryGraphLift Berstein.SuffixTransport
open Berstein.ActualShape Berstein.TagPolynomial Berstein.DirectChart
variable {I : Input} {D : Atlas} {p : Profile}

structure MoveFacts (I : Input) (D : Atlas) (p : Profile) (i e : ℕ) : Prop where
  indices : let T := move I i e
    T.state.toNat < I.states ∧ T.lowerId < (side I i).tails.size ∧ T.upperId < (side I i).tails.size
  suffix : let j := (move I i e).state.toNat
    checkStep p (desc D i).suffix ((ext D e).map Subtype.val) (desc D j).suffix = true
  parity : let j := (move I i e).state.toNat
    (side I j).parity = ((side I i).parity != decide ((ext D e).length % 2 = 1))
  shape : let j := (move I i e).state.toNat
    qSub (CFPrefixBounds.enclose (ext D e).reverse (desc D i).shape) (desc D j).shape = true
  lo : let T := move I i e; let j := T.state.toNat
    equalDigits (label D (idx D i T.lowerId))
      (prepend (ext D e) (label D (idx D j (move I j 0).lowerId))) = true
  hi : let T := move I i e; let j := T.state.toNat
    equalDigits (label D (idx D i T.upperId))
      (prepend (ext D e) (label D (idx D j (move I j 0).upperId))) = true
  factor : let T := move I i e; let j := T.state.toNat
    let A := lbox D (anchorId I D i); let B := lbox D (anchorId I D j)
    if T.constant = 0 then qSub (factorBounds (ext D e) (desc D i).shape A B) T.derivative = true
    else ∃ t, tag D T.constant = some t ∧
      equalDigits (label D (anchorId I D i))
        (prepend (ext D e) (label D (idx D j (move I j 0).lowerId))) = true ∧
      checkTag (ext D e) (label D (idx D j (move I j 0).lowerId)) B t = true ∧
      qSub (fixedBounds (ext D e) B) T.derivative = true

theorem Good.move_facts (G : Good I D p) (i : ℕ) (hi : i < I.states) (e : ℕ)
    (he : e < (side I i).transitions.size) (ha : 0 ≤ (move I i e).state) : MoveFacts I D p i e := by
  have he' : e < I.extensions := by rw [← (G.side_facts i hi).header.2.2.2.2.1]; exact he
  have h := G.steps i hi e he'
  simp only [checkTransition,not_lt.mpr ha,if_false,Bool.and_eq_true,decide_eq_true_eq,beq_iff_eq] at h
  obtain ⟨⟨⟨⟨⟨⟨ix,su⟩,par⟩,sh⟩,l⟩,r⟩,fac⟩ := h
  refine ⟨ix,su,par,sh,l,r,?_⟩
  dsimp only
  by_cases hz : (move I i e).constant = 0
  · rw [if_pos hz]
    simpa only [hz,if_true] using fac
  · rw [if_neg hz]
    simp only [hz,if_false] at fac
    cases ht : tag D (move I i e).constant with
    | none => simp [ht] at fac
    | some t =>
      have hf := fac
      simp only [ht,Bool.and_eq_true] at hf
      exact ⟨t,rfl,hf.1.1,hf.1.2,hf.2⟩

theorem qsub_mem (a b : QBounds) (h : qSub a b = true) {x : ℝ} (hx : a.mem x) :
    b.mem x :=
  let s : b.lo ≤ a.lo ∧ a.hi ≤ b.hi := of_decide_eq_true h
  ⟨(Rat.cast_le.mpr s.1).trans hx.1,hx.2.trans (Rat.cast_le.mpr s.2)⟩

theorem Good.word_via_move (G : Good I D p) (ne : ∀ b ∈ p.bans, b ≠ [])
    (i : Nat) (hi : i < I.states) (w : Word) (hw : WellWord I D p i w)
    (e : Nat) (he : e < (side I i).transitions.size) (ha : 0 ≤ (move I i e).state) :
    WellWord I D p (move I i e).state.toNat (w ++ ext D e) := by
  let j := (move I i e).state.toNat
  have F := G.move_facts i hi e he ha
  have hj : j < I.states := F.indices.1
  have hx : e < I.extensions := by rw [← (G.side_facts i hi).header.2.2.2.2.1]; exact he
  have hd : ∀ d ∈ ext D e, d.val ≤ 3 := by
    simpa only [allDigits,List.all_eq_true,decide_eq_true_eq] using G.extensions e hx
  obtain ⟨hw1,hw2,hw3,hw4,hw5,_⟩ := hw
  have upd := checkStep_sound p _ _ _ (w.map Subtype.val) F.suffix hw2 hw3 ne
  refine ⟨?_,?_,?_,?_,shape_step w (ext D e) _ _ hw5 (G.side_facts i hi).shape.1 F.shape,hj⟩
  · intro d h; exact (List.mem_append.mp h).elim (hw1 d) (hd d)
  · simpa only [List.map_append] using upd.1
  · simpa only [List.map_append] using upd.2
  · rw [F.parity,hw4,List.length_append]
    by_cases a : w.length % 2 = 1 <;> by_cases b : (ext D e).length % 2 = 1
    · have p : ¬ (w.length+(ext D e).length)%2=1 := by omega
      simp [a,b,p]
    · have p : (w.length+(ext D e).length)%2=1 := by omega
      simp [a,b,p]
    · have p : (w.length+(ext D e).length)%2=1 := by omega
      simp [a,b,p]
    · have p : ¬ (w.length+(ext D e).length)%2=1 := by omega
      simp [a,b,p]

theorem Good.factor_transport (G : Good I D p)
    (i : Nat) (hi : i < I.states) (w : Word) (hw : WellWord I D p i w)
    (e : Nat) (he : e < (side I i).transitions.size)
    (ha : 0 ≤ (move I i e).state) :
    (move I i e).derivative.mem (factor G.model i e w) ∧
    ((move I i e).constant ≠ 0 → factor G.model i e w = G.model.tags (move I i e).constant) := by
  let T := move I i e
  let j := T.state.toNat
  let W := ext D e
  have F := G.move_facts i hi e he ha
  have hj := F.indices.1
  let la := label D (anchorId I D i)
  let lb := label D (anchorId I D j)
  let A := lbox D (anchorId I D i)
  let B := lbox D (anchorId I D j)
  have fa := G.raw_facts i hi (side I i).anchor (G.side_facts i hi).header.1
  have fb := G.raw_facts j hj (side I j).anchor (G.side_facts j hj).header.1
  have E := F.factor
  change (if T.constant = 0 then _ else _) at E
  have hshape := hw.2.2.2.2.1
  change T.derivative.mem (Normalization.scale (w++W) (val lb)/Normalization.scale w (val la)) ∧
    (T.constant ≠ 0 → Normalization.scale (w++W) (val lb)/Normalization.scale w (val la) =
      ((tag D T.constant).getD default).factor)
  by_cases hc : T.constant = 0
  · rw [if_pos hc] at E
    exact ⟨qsub_mem _ _ E (factor_bounds_sound w W _ A B hshape (G.side_facts i hi).shape.1
      fa.2.1 fb.2.1 fa.2.2.1 fb.2.2.1),fun h => (h hc).elim⟩
  · rw [if_neg hc] at E
    obtain ⟨t,ht,eqAnchor,hcheck,sub⟩ := E
    have empty := (G.side_facts j hj).header.2.1
    change equalDigits la (prepend W (label D (idx D j (move I j 0).lowerId))) = true at eqAnchor
    rw [empty] at eqAnchor hcheck
    have anchorEq : val la = tailMap W (val lb) :=
      (equalValues _ _ eqAnchor).trans (val_prepend _ _)
    rw [anchorEq,factor_anchored w W (val_unit lb).1 (val_unit lb).2,ht]
    exact ⟨qsub_mem _ _ sub (fixedBounds_sound W lb B fb.2.1 fb.2.2.1),
      fun _ => (Tag.factor_eq t (checkTag_sound W lb B t fb.1 fb.2.2.1 hcheck)).symm⟩

theorem Good.transports (G : Good I D p) (ne : ∀ b ∈ p.bans, b ≠ []) : Transports G.model := by
  constructor
  · intro i hi w hw e he ha _
    exact G.word_via_move ne i hi w hw e he ha
  · intro i hi e he ha _
    exact (equalValues _ _ (G.move_facts i hi e he ha).lo).trans (val_prepend _ _)
  · intro i hi e he ha _
    exact (equalValues _ _ (G.move_facts i hi e he ha).hi).trans (val_prepend _ _)
  · intro i hi w hw e he ha _
    exact (G.factor_transport i hi w hw e he ha).1
  · intro i hi w hw e he ha _
    exact (G.factor_transport i hi w hw e he ha).2

#print axioms Good.word_via_move
#print axioms Good.factor_transport
#print axioms Good.transports
end Berstein.SemanticAtlas
