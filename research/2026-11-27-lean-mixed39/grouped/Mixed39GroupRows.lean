import Mixed39GroupCore

namespace Berstein.Mixed39.Grouped
open Berstein.GraphCertificate

structure MaskRow where
  geometry : Nat
  bin : Nat
  mask : UInt32
  deriving Inhabited, DecidableEq

def maskAt (rows : List MaskRow) (geometry bin type : Nat) : Bool :=
  match rows.find? (fun r => r.geometry == geometry && r.bin == bin) with
  | none => false
  | some r => typeSelected r.mask type

def checkMaskRow (input : Input) (alive : ByteArray) (r : MaskRow) : Bool :=
  (List.range input.types).all fun t => (typeSelected r.mask t) == adopted input alive r.geometry r.bin t

theorem find_mask_address (rows : List MaskRow) (g b : Nat) (r : MaskRow)
    (h : rows.find? (fun r => r.geometry == g && r.bin == b) = some r) :
    r ∈ rows ∧ r.geometry = g ∧ r.bin = b := by
  have hP := List.find?_some h
  exact ⟨List.mem_of_find?_eq_some h, by simpa only [Bool.and_eq_true, beq_iff_eq] using hP⟩

theorem checkMaskRows_child (input : Input) (alive : ByteArray) (rows : List MaskRow)
    (h : rows.all (checkMaskRow input alive) = true) :
    ∀ g b t, t < input.types → maskAt rows g b t = true → adopted input alive g b t = true := by
  intro g b t ht hm
  unfold maskAt at hm
  cases hr : rows.find? (fun r => r.geometry == g && r.bin == b) with
  | some r =>
    have ⟨hmem,hg,hb⟩ := find_mask_address rows g b r hr
    have hh := List.all_eq_true.mp h r hmem
    have he := List.all_eq_true.mp hh t (List.mem_range.mpr ht)
    simp only [hr] at hm
    simpa [hg,hb,hm] using he.symm
  | none => simp [hr] at hm

theorem checkMaskRows_parent (input : Input) (alive : ByteArray) (rows : List MaskRow)
    (h : rows.all (checkMaskRow input alive) = true) (g b : Nat)
    (hex : ∃ r, rows.find? (fun r => r.geometry == g && r.bin == b) = some r) :
    ∀ t < input.types, maskAt rows g b t = adopted input alive g b t := by
  intro t ht
  obtain ⟨r,hr⟩ := hex
  have ⟨hmem,hg,hb⟩ := find_mask_address rows g b r hr
  have hh := List.all_eq_true.mp h r hmem
  have he := List.all_eq_true.mp hh t (List.mem_range.mpr ht)
  exact by simpa [maskAt,hr,hg,hb] using he

/-- Abstract only bitmap lookup: specializing it restores stock checkVertex definitionally. -/
def vertexAgainstWith (input : Input) (mergeCheck : Vertex → Bool) (bit : Nat → Nat → Nat → Bool)
    (geometry bin : Nat) (v : Vertex) : Bool := Id.run do
  if !(v.pair < input.pairs.size && v.first ≤ v.last && v.last < input.bins) then return false
  let pair := input.pairs[v.pair]?.getD default
  let leftSide := input.sides[geometry/input.states]?.getD default
  let rightSide := input.sides[geometry%input.states]?.getD default
  if !(pair.left < leftSide.transitions.size && pair.right < rightSide.transitions.size) then return false
  let left := leftSide.transitions[pair.left]?.getD default
  let right := rightSide.transitions[pair.right]?.getD default
  if !(0 ≤ left.state && left.state < input.states && 0 ≤ right.state && right.state < input.states) then return false
  if pair.spine && !(left.spine && right.spine) then return false
  if !(mappedBinsCheck input bin left right v && mergeCheck v) then return false
  let childGeometry := left.state.toNat*input.states+right.state.toNat
  return (List.range input.types).all fun type ↦
    !typeSelected v.typeMask type ||
      (List.range (v.last-v.first+1)).all fun d ↦ bit childGeometry (v.first+d) type

def vertexAgainst (input : Input) (bit : Nat → Nat → Nat → Bool) :=
  vertexAgainstWith input (checkMergedBand input) bit

theorem vertexAgainst_certifiedBand (input : Input) (bit : Nat → Nat → Nat → Bool)
    (g b : Nat) (v : Vertex) (hm : checkMergedBand input v = true) :
    vertexAgainst input bit g b v = vertexAgainstWith input (fun _ => true) bit g b v := by
  simp only [vertexAgainst, vertexAgainstWith, hm]

theorem vertexAgainst_stock (input : Input) (alive : ByteArray) (g b : Nat) (v : Vertex) :
    vertexAgainst input (adopted input alive) g b v = checkVertex input alive g b v := rfl

theorem vertexAgainst_mono (input : Input) (f h : Nat → Nat → Nat → Bool)
    (g b : Nat) (v : Vertex)
    (mono : ∀ a k t, t < input.types → f a k t = true → h a k t = true)
    (accept : vertexAgainst input f g b v = true) :
    vertexAgainst input h g b v = true := by
  unfold vertexAgainst vertexAgainstWith at *
  dsimp only [Id.run, Pure.pure, Id.instMonad] at *
  repeat' (split at accept <;> first | contradiction | simp_all only)
  apply List.all_eq_true.mpr
  intro t ht
  have ha := List.all_eq_true.mp accept t ht
  simp only [Bool.or_eq_true] at ha ⊢
  rcases ha with ha | ha
  · exact Or.inl ha
  · exact Or.inr (List.all_eq_true.mpr fun d hd =>
      mono _ _ _ (List.mem_range.mp ht) (List.all_eq_true.mp ha d hd))

/-- The supplied knots are witnesses; stock path soundness works for any
knots as long as the corresponding endpoint comparisons pass. -/
def checkWindow (leq : Endpoint → Endpoint → Bool) (input : Input)
    (rows : List MaskRow) (g b : Nat) (ks : Array ℚ) (vs : Array Vertex)
    (groups : List Group) : Bool :=
  decide (b < input.bins) &&
    assignment ((List.range input.types).filter (maskAt rows g b)) groups &&
    vs.toList.all (vertexAgainst input (maskAt rows) g b) &&
    groups.all (checkGroup leq input ks vs)

theorem checkWindow_coverage (leq : Endpoint → Endpoint → Bool) (input : Input)
    (alive : ByteArray) (rows : List MaskRow) (g b : Nat) (ks : Array ℚ) (vs : Array Vertex)
    (groups : List Group) (ev : Endpoint → ℝ)
    (hcmp : ∀ a b, leq a b = true → ev a ≤ ev b)
    (hmono : Monotone (fun q : ℚ => ev (parentEndpoint q)))
    (hrows : rows.all (checkMaskRow input alive) = true)
    (hparent : ∃ r, rows.find? (fun r => r.geometry == g && r.bin == b) = some r)
    (h : checkWindow leq input rows g b ks vs groups = true) :
    ∀ t < input.types, adopted input alive g b t = true →
    ∀ x ∈ Set.Icc (ev (parentEndpoint (input.bands[t]?.getD default).lo))
      (ev (parentEndpoint (input.bands[t]?.getD default).hi)),
    ∃ i, i < vs.size ∧ checkVertex input alive g b (vs[i]?.getD default) = true ∧
      x ∈ Set.Icc (ev (vertexLower input (vs[i]?.getD default)))
        (ev (vertexUpper input (vs[i]?.getD default))) := by
  intro t ht ha x hx
  simp only [checkWindow, Bool.and_eq_true, decide_eq_true_eq] at h
  have heq := checkMaskRows_parent input alive rows hrows g b hparent t ht
  obtain ⟨a,hag,hat⟩ := group_for_type _ _ h.1.1.2
    (List.mem_filter.mpr ⟨List.mem_range.mpr ht, heq.trans ha⟩)
  obtain ⟨i,_,hi,hm⟩ := checked_group_covers leq input ks vs a ev hcmp hmono
    (List.all_eq_true.mp h.2 a hag) hat x hx
  let v := vs[i]?.getD default
  have hv : v ∈ vs.toList := by
    simp only [v, Array.getElem?_eq_getElem hi, Option.getD_some]
    exact Array.getElem_mem_toList hi
  have hc := vertexAgainst_mono input (maskAt rows) (adopted input alive) g b v
    (checkMaskRows_child input alive rows hrows) (List.all_eq_true.mp h.1.2 v hv)
  exact ⟨i,hi,(vertexAgainst_stock input alive g b v).symm ▸ hc,hm⟩

#print axioms checkMaskRows_child
#print axioms vertexAgainst_stock
#print axioms checkWindow_coverage
end Berstein.Mixed39.Grouped
