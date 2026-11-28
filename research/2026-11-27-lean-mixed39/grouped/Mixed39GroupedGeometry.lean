import Mixed39GroupRows

namespace Berstein.Mixed39.Grouped
open Berstein.GraphCertificate

structure GroupedCell where
  bin : Nat
  vertices : Array Vertex
  groups : List Group

def activeBins (input : Input) (alive : ByteArray) (geometry : Nat) : List Nat :=
  (List.range input.bins).filter
    (fun b => (List.range input.types).any (adopted input alive geometry b))

def compareCell (input : Input) (g b : Nat) : Endpoint → Endpoint → Bool :=
  let left := input.sides[g/input.states]?.getD default
  let right := input.sides[g%input.states]?.getD default
  let ratio := QBounds.mk (input.grid[b]?.getD default).lo (input.grid[b+1]?.getD default).hi
  endpointLeq left right ratio

def checkGroupedCell (input : Input) (alive : ByteArray) (g : Nat) (c : GroupedCell) : Bool :=
  checkGroups (compareCell input g c.bin) input alive g c.bin c.vertices c.groups

def checkGroupedGeometry (input : Input) (alive : ByteArray) (g : Nat)
    (cells : List GroupedCell) : Bool :=
  decide (cells.map GroupedCell.bin = activeBins input alive g) &&
    cells.all (checkGroupedCell input alive g)

/-- The grouped format cannot omit an active bin simply by omitting its record. -/
theorem checkGroupedGeometry_cell (input : Input) (alive : ByteArray) (g : Nat)
    (cells : List GroupedCell) (h : checkGroupedGeometry input alive g cells = true)
    (b t : Nat) (hb : b < input.bins) (ht : t < input.types)
    (ha : adopted input alive g b t = true) :
    ∃ c ∈ cells, c.bin = b ∧ checkGroupedCell input alive g c = true := by
  have hs := Bool.and_eq_true_iff.mp h
  have heq : cells.map GroupedCell.bin = activeBins input alive g :=
    of_decide_eq_true hs.1
  have hmem : b ∈ cells.map GroupedCell.bin := by
    rw [heq]
    exact List.mem_filter.mpr ⟨List.mem_range.mpr hb,
      List.any_eq_true.mpr ⟨t,List.mem_range.mpr ht,ha⟩⟩
  obtain ⟨c,hc,hb⟩ := List.mem_map.mp hmem
  exact ⟨c,hc,hb,List.all_eq_true.mp hs.2 _ hc⟩

/-- An accepted geometry covers any adopted parent atom with a stock vertex
on the actual bitmap, using the endpoint and transport interpretation supplied
for the particular adopted cell. -/
theorem checkGroupedGeometry_coverage (input : Input) (alive : ByteArray) (g : Nat)
    (cells : List GroupedCell) (h : checkGroupedGeometry input alive g cells = true)
    (b t : Nat) (hb : b < input.bins) (ht : t < input.types)
    (ha : adopted input alive g b t = true) (ev : Endpoint → ℝ)
    (hcmp : ∀ a z, compareCell input g b a z = true → ev a ≤ ev z)
    (hmono : Monotone (fun q : ℚ => ev (parentEndpoint q)))
    (x : ℝ) (hx : x ∈ Set.Icc (ev (parentEndpoint (input.bands[t]?.getD default).lo))
      (ev (parentEndpoint (input.bands[t]?.getD default).hi))) :
    ∃ c ∈ cells, c.bin = b ∧ ∃ i, i < c.vertices.size ∧
      checkVertex input alive g b (c.vertices[i]?.getD default) = true ∧
      x ∈ Set.Icc (ev (vertexLower input (c.vertices[i]?.getD default)))
        (ev (vertexUpper input (c.vertices[i]?.getD default))) := by
  obtain ⟨c,hc,hcb,haccept⟩ := checkGroupedGeometry_cell input alive g cells h b t hb ht ha
  unfold checkGroupedCell at haccept
  rw [hcb] at haccept
  exact ⟨c,hc,hcb,checkGroups_coverage (compareCell input g b) input alive g b c.vertices
    c.groups ev hcmp hmono haccept t ht ha x hx⟩

/-- A selected stock vertex gives an actual adopted destination once the
child proportion and ratio have been transported by the analytical model.
No new bin-interval or band-union semantics are required. -/
theorem choose_adopted_child (input : Input) (alive : ByteArray) (g b : Nat)
    (v : Vertex) (h : checkVertex input alive g b v = true) (hb : b < input.bins)
    (cut : Nat → ℝ) (hcuts : ∀ k ≤ input.bins, (input.grid[k]?.getD default).mem (cut k))
    (p S dl dr : ℝ) (hp : p ∈ Set.Icc (v.band.lo : ℝ) (v.band.hi : ℝ))
    (hS : cut b ≤ S ∧ S ≤ cut (b+1)) (hpos : 0 < dl) :
    let pair := input.pairs[v.pair]?.getD default
    let l := (input.sides[g/input.states]?.getD default).transitions[pair.left]?.getD default
    let r := (input.sides[g%input.states]?.getD default).transitions[pair.right]?.getD default
    l.derivative.mem dl → r.derivative.mem dr →
    (l.constant ≠ 0 → l.constant = r.constant → dr = dl) →
    ∃ k t, k < input.bins ∧ t < input.types ∧
      adopted input alive (l.state.toNat*input.states+r.state.toNat) k t = true ∧
      p ∈ Set.Icc ((input.bands[t]?.getD default).lo : ℝ) ((input.bands[t]?.getD default).hi : ℝ) ∧
      cut k ≤ S*dr/dl ∧ S*dr/dl ≤ cut (k+1) := by
  dsimp only
  intro hdl hdr hconstant
  obtain ⟨_,hfirst,hlast,_,_,_,_,_,_,_,hmapped,hmerged⟩ :=
    checkVertex_structure input alive g b v h
  obtain ⟨k,hk0,hk1,hklo,hkhi⟩ :=
    mappedBinsCheck_cover input b _ _ v hmapped hfirst hlast cut hcuts S dl dr hS hb
      hdl hdr hpos hconstant
  obtain ⟨t,ht,hs,hpmem⟩ := checkMergedBand_sound input v hmerged p hp
  exact ⟨k,t,hk1.trans_lt hlast,ht,
    checkVertex_destinations input alive g b v h t ht hs k hk0 hk1,hpmem,hklo,hkhi⟩

#print axioms checkGroupedGeometry_coverage
#print axioms choose_adopted_child
end Berstein.Mixed39.Grouped
