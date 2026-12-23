import DirectChart
import Berstein.GraphNumericSound
import Berstein.GraphCertificateFacts

/-!
Language-independent variant of the upstream GraphState/GraphSuccessor
bridge. The upstream finite checker, normalized comparisons, and mapped-bin
and merged-band lemmas are used unchanged. The input model is explicit:
theorems in this file do not certify a particular R7/W13 periodic label table.
-/
namespace Berstein.TernaryGraphLift
open HallRay.ContinuedFraction Berstein.GraphCertificate
open Berstein.PrefixPath Berstein.GuardCases

abbrev side (I : Input) (i : Nat) : Side := I.sides[i]?.getD default
abbrev move (I : Input) (i e : Nat) : Transition := (side I i).transitions[e]?.getD default
abbrev grid (I : Input) (k : Nat) : QBounds := I.grid[k]?.getD default
abbrev band (I : Input) (q : Nat) : QBounds := I.bands[q]?.getD default

structure Model (I : Input) (p : Profile) where
  raw : Nat → Nat → ℝ
  ext : Nat → Word
  ok : Nat → Word → Prop
  cuts : Nat → ℝ
  tags : Nat → ℝ
  cutMem : ∀ k ≤ I.bins, (grid I k).mem (cuts k)
  cutUnit : ∀ k ≤ I.bins, cuts k ∈ Set.Icc (1/25 : ℝ) 25
  bandUnit : ∀ j < I.types, 0 ≤ (band I j).lo ∧ (band I j).hi ≤ 1
  wordDigit : ∀ i w, ok i w → ∀ a ∈ w, a.val ≤ 3
  wordLegal : ∀ i w, ok i w → Avoids p (w.map Subtype.val)
  rawMem : ∀ i < I.states, ∀ j < (side I i).tails.size, ((side I i).tails[j]?.getD default).mem (raw i j)
  rawUnit : ∀ i j, raw i j ∈ Set.Icc (0 : ℝ) 1
  shape : ∀ i w, ok i w → (side I i).shape.mem (denominatorRatio w)
  shape0 : ∀ i < I.states, 0 ≤ (side I i).shape.lo
  parity : ∀ i w, ok i w → (-1 : ℝ)^w.length = if (side I i).parity then -1 else 1
  anchorIdx : ∀ i < I.states, (side I i).anchor < (side I i).tails.size
  emptyIdx : ∀ i < I.states, (move I i 0).lowerId = (side I i).anchor
  ordered : ∀ i w, ok i w →
    tailMap w (raw i (move I i 0).lowerId) ≤ tailMap w (raw i (move I i 0).upperId)
  progress : ∀ q < I.pairs.size,
    0 < (ext (I.pairs[q]?.getD default).left).length +
      (ext (I.pairs[q]?.getD default).right).length

variable {I : Input} {p : Profile}

noncomputable def scale (M : Model I p) (i : Nat) (w : Word) : ℝ :=
  Normalization.scale w (M.raw i (side I i).anchor)

theorem scale_pos (M : Model I p) (i : Nat) (w : Word) : 0 < scale M i w :=
  Normalization.scale_pos w (M.rawUnit i _).1

noncomputable def z (M : Model I p) (i : Nat) (w : Word) (j : Nat) : ℝ :=
  tailMap w (M.raw i j) / scale M i w

noncomputable def endAt (M : Model I p) (i : Nat) (w : Word) (θ : ℝ) : ℝ :=
  DirectChart.mix θ (tailMap w (M.raw i (move I i 0).lowerId))
    (tailMap w (M.raw i (move I i 0).upperId))

noncomputable def joinAt (M : Model I p) (l r : Nat) (u v : Word) (θ : ℝ) : ℝ :=
  3 + endAt M l u θ + endAt M r v θ

noncomputable def factor (M : Model I p) (i e : Nat) (w : Word) : ℝ :=
  scale M (move I i e).state.toNat (w ++ M.ext e) / scale M i w

theorem factor_pos (M : Model I p) (i e : Nat) (w : Word) : 0 < factor M i e w :=
  div_pos (scale_pos _ _ _) (scale_pos _ _ _)

structure Transports (M : Model I p) : Prop where
  extend : ∀ i < I.states, ∀ w, M.ok i w → ∀ e < (side I i).transitions.size,
    0 ≤ (move I i e).state → (move I i e).state.toNat < I.states →
    M.ok (move I i e).state.toNat (w ++ M.ext e)
  lower : ∀ i < I.states, ∀ e < (side I i).transitions.size,
    0 ≤ (move I i e).state → (move I i e).state.toNat < I.states →
    M.raw i (move I i e).lowerId =
      tailMap (M.ext e) (M.raw (move I i e).state.toNat (move I (move I i e).state.toNat 0).lowerId)
  upper : ∀ i < I.states, ∀ e < (side I i).transitions.size,
    0 ≤ (move I i e).state → (move I i e).state.toNat < I.states →
    M.raw i (move I i e).upperId =
      tailMap (M.ext e) (M.raw (move I i e).state.toNat (move I (move I i e).state.toNat 0).upperId)
  box : ∀ i < I.states, ∀ w, M.ok i w → ∀ e < (side I i).transitions.size,
    0 ≤ (move I i e).state → (move I i e).state.toNat < I.states →
    (move I i e).derivative.mem (factor M i e w)
  constant : ∀ i < I.states, ∀ w, M.ok i w → ∀ e < (side I i).transitions.size,
    0 ≤ (move I i e).state → (move I i e).state.toNat < I.states → (move I i e).constant ≠ 0 →
    factor M i e w = M.tags (move I i e).constant

theorem delta_sound (M : Model I p) (i : Nat) (hi : i < I.states) (w : Word) (hw : M.ok i w)
    (hprep : checkPrepared (side I i) = true) :
    ∀ a < (side I i).tails.size, ∀ b < (side I i).tails.size,
      ((side I i).delta a b).mem (z M i w a-z M i w b) := by
  simpa only [z,scale] using checkPrepared_actual_differences
    (side I i) w (M.raw i) hprep (M.anchorIdx i hi)
    (M.shape i w hw) (M.shape0 i hi) (M.rawMem i hi)
    (fun j _ => (M.rawUnit i j).1) (M.parity i w hw)

theorem end_zero (M : Model I p) (i : Nat) (w : Word) (θ : ℚ) :
    sideEndpointValue (side I i) (z M i w) 0 θ = endAt M i w θ / scale M i w := by
  unfold sideEndpointValue z endAt DirectChart.mix
  ring

theorem end_step (M : Model I p) (tr : Transports M) (i e : Nat) (w : Word)
    (hi : i < I.states) (he : e < (side I i).transitions.size)
    (hact : 0 ≤ (move I i e).state) (hchild : (move I i e).state.toNat < I.states) (θ : ℚ) :
    sideEndpointValue (side I i) (z M i w) e θ =
      endAt M (move I i e).state.toNat (w ++ M.ext e) θ / scale M i w := by
  unfold sideEndpointValue z endAt DirectChart.mix
  dsimp only
  rw [tr.lower i hi e he hact hchild,tr.upper i hi e he hact hchild,
    ← tailMap_append, ← tailMap_append]
  ring

structure RealRow (I : Input) {p : Profile} (M : Model I p) (alive : ByteArray) where
  li : Nat
  ri : Nat
  left : Word
  right : Word
  lbound : li < I.states
  rbound : ri < I.states
  lok : M.ok li left
  rok : M.ok ri right
  k : Nat
  j : Nat
  kbound : k < I.bins
  jbound : j < I.types
  adoptedRow : adopted I alive (li*I.states+ri) k j = true
  ratio : scale M ri right / scale M li left ∈ Set.Icc (M.cuts k) (M.cuts (k+1))

namespace RealRow
variable {M : Model I p} {alive : ByteArray}
abbrev geometry (s : RealRow I M alive) : Nat := s.li*I.states+s.ri
def arms (s : RealRow I M alive) : Arms := ⟨s.left,s.right⟩
noncomputable def target (s : RealRow I M alive) : Set ℝ :=
  Set.Icc (joinAt M s.li s.ri s.left s.right (band I s.j).lo)
    (joinAt M s.li s.ri s.left s.right (band I s.j).hi)

theorem gleft (s : RealRow I M alive) : s.geometry / I.states = s.li := by
  change (s.li*I.states+s.ri) / I.states = s.li
  rw [Nat.mul_comm s.li I.states, Nat.mul_add_div (by have := s.lbound; omega), Nat.div_eq_of_lt s.rbound, Nat.add_zero]
theorem gright (s : RealRow I M alive) : s.geometry % I.states = s.ri := by
  simp [Nat.add_mod, Nat.mod_eq_of_lt s.rbound]
theorem gbound (s : RealRow I M alive) : s.geometry < I.states*I.states := by
  change s.li*I.states+s.ri < I.states*I.states
  calc
    _ < s.li*I.states+I.states := Nat.add_lt_add_left s.rbound _
    _ = (s.li+1)*I.states := by ring
    _ ≤ I.states*I.states := Nat.mul_le_mul_right _ (Nat.succ_le_of_lt s.lbound)

theorem ratio_hull (s : RealRow I M alive) :
    (QBounds.mk (grid I s.k).lo (grid I (s.k+1)).hi).mem
      (scale M s.ri s.right / scale M s.li s.left) :=
  ⟨(M.cutMem s.k (by have := s.kbound; omega)).1.trans s.ratio.1,
    s.ratio.2.trans (M.cutMem (s.k+1) (by have := s.kbound; omega)).2⟩

noncomputable def nval (s : RealRow I M alive) (a : Endpoint) :=
  endpointValue (side I s.li) (side I s.ri) (z M s.li s.left) (z M s.ri s.right)
    (scale M s.ri s.right / scale M s.li s.left) a

theorem nval_zero (s : RealRow I M alive) (θ : ℚ) :
    s.nval (parentEndpoint θ) = (joinAt M s.li s.ri s.left s.right θ-3)/scale M s.li s.left := by
  unfold nval endpointValue parentEndpoint
  dsimp only
  rw [end_zero,end_zero]
  unfold joinAt
  field_simp [ne_of_gt (scale_pos M s.li s.left), ne_of_gt (scale_pos M s.ri s.right)]
  <;> ring

theorem nval_step (s : RealRow I M alive) (tr : Transports M) (e f : ℕ) (θ : ℚ)
    (he : e < (side I s.li).transitions.size) (hf : f < (side I s.ri).transitions.size)
    (eh : 0 ≤ (move I s.li e).state) (fh : 0 ≤ (move I s.ri f).state)
    (eN : (move I s.li e).state.toNat < I.states) (fN : (move I s.ri f).state.toNat < I.states) :
    s.nval ⟨e,f,θ⟩ = (joinAt M (move I s.li e).state.toNat (move I s.ri f).state.toNat
      (s.left ++ M.ext e) (s.right ++ M.ext f) θ-3)/scale M s.li s.left := by
  unfold nval endpointValue
  dsimp only
  rw [end_step M tr s.li e s.left s.lbound he eh eN,
    end_step M tr s.ri f s.right s.rbound hf fh fN]
  unfold joinAt
  field_simp [ne_of_gt (scale_pos M s.li s.left), ne_of_gt (scale_pos M s.ri s.right)]
  <;> ring

theorem parent_nval (s : RealRow I M alive) {x : ℝ} (hx : x ∈ s.target) :
    (x-3)/scale M s.li s.left ∈ Set.Icc
      (s.nval (parentEndpoint (band I s.j).lo)) (s.nval (parentEndpoint (band I s.j).hi)) := by
  rw [nval_zero,nval_zero]
  have hs := scale_pos M s.li s.left
  exact ⟨(div_le_div_iff_of_pos_right hs).mpr (sub_le_sub_right hx.1 _),
    (div_le_div_iff_of_pos_right hs).mpr (sub_le_sub_right hx.2 _)⟩

end RealRow

theorem joinAt_slope (M : Model I p) (l r : ℕ) (u v : Word) (θ : ℝ) :
    joinAt M l r u v θ =
      joinAt M l r u v 0 + θ*(joinAt M l r u v 1 - joinAt M l r u v 0) := by
  unfold joinAt endAt DirectChart.mix
  ring

theorem joinAt_mono (M : Model I p) (l r : ℕ) (u v : Word) (hu : M.ok l u) (hv : M.ok r v) :
    Monotone (joinAt M l r u v) := by
  intro a b h
  have hl := M.ordered l u hu
  have hr := M.ordered r v hv
  rw [joinAt_slope _ _ _ _ _ a,joinAt_slope _ _ _ _ _ b]
  apply add_le_add_right
  apply mul_le_mul_of_nonneg_right h
  unfold joinAt endAt DirectChart.mix
  linarith

theorem joinAt_param (M : Model I p) (l r : ℕ) (u v : Word) {x lo hi : ℝ}
    (hh : lo ≤ hi) (hx : x ∈ Set.Icc (joinAt M l r u v lo) (joinAt M l r u v hi)) :
    ∃ θ ∈ Set.Icc lo hi, joinAt M l r u v θ = x := by
  have H : Continuous (joinAt M l r u v) := by unfold joinAt endAt DirectChart.mix; fun_prop
  exact intermediate_value_Icc hh H.continuousOn hx

end Berstein.TernaryGraphLift
