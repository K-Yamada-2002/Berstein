import SparseGraphLift
import Mixed39GroupCore

/-! Use the existing #40 grouped path checker with the sparse comparator.
Grouping is untrusted: every adopted type must be assigned, and each group
witness is checked against the full group's hull and the immutable bitmap. -/
namespace Berstein.SparseGrouped
open Berstein.GraphCertificate Berstein.SparseGraph Berstein.Mixed39.Grouped
open HallRay.ContinuedFraction Berstein.TernaryGraphLift
open Berstein.PrefixPath Berstein.GuardCases Berstein.Splice20 Berstein.Pad20

def knotSpan (ks : Array ℚ) (vs : Array Vertex) (p : Path) : Option QBounds := do
  let first ← p.vertices.head?
  let last ← p.vertices.getLast?
  let a ← vs[first]?
  let b ← vs[last]?
  if b.rightKnotEncoded = 0 then none else
    let lo ← ks[a.leftKnot]?
    let hi ← ks[b.rightKnotEncoded-1]?
    pure ⟨lo,hi⟩

-- The same untrusted heuristic as grouped/GroupReplay.lean.
def packPaths (input : Input) (ks : Array ℚ) (c : Cell) : List Group := Id.run do
  let mut left := c.paths.map Path.type
  let spans := c.paths.filterMap fun p => (knotSpan ks c.vertices p).map (fun span => (p,span))
  let mut out : Array Group := #[]
  for _ in [:c.paths.length] do
    if left.isEmpty then break
    let mut bestN := 0
    let mut best : Option Group := none
    for (p,s) in spans do
      let types := left.takeWhile fun t =>
        let b := input.bands[t]?.getD default
        s.lo ≤ b.lo && b.hi ≤ s.hi
      let n := types.length
      if n > bestN || (n > 0 && n == bestN &&
        p.vertices.length < (best.map fun a => a.vertices.length).getD 0) then
        bestN := n
        let lo := input.bands[types.head?.getD 0]?.getD default
        let hi := input.bands[types.getLast?.getD 0]?.getD default
        best := some ⟨⟨lo.lo,hi.hi⟩,types,p.vertices,p.links⟩
    let some group := best | return []
    out := out.push group
    left := left.drop bestN
  if !left.isEmpty then return [] else return out.toList

def checkCell (I : Input) (alive : ByteArray) (g : Nat) (c : Cell) : Bool :=
  c.vertices.toList.all (fun v => decide (v.band.lo ≤ v.band.hi)) &&
  checkGroups (cmp (L I g) (R I g) (box I c.bin)) I alive g c.bin c.vertices (packPaths I (knots I) c)

def checkGeometry (I : Input) (alive : ByteArray) (g : Nat) (cells : List Cell) : Bool :=
  decide (cells.map Cell.bin = (List.range I.bins).filter
    (fun bin => (List.range I.types).any (adopted I alive g bin))) &&
  cells.all (checkCell I alive g)

theorem checkGeometry_cell (I : Input) (alive : ByteArray) (g : Nat) (cells : List Cell)
    (h : checkGeometry I alive g cells = true)
    (bin ty : Nat) (hb : bin < I.bins) (ht : ty < I.types)
    (ha : adopted I alive g bin ty = true) :
    ∃ c ∈ cells, c.bin = bin ∧ checkCell I alive g c = true := by
  have eq := (of_decide_eq_true (Bool.and_eq_true_iff.mp h).1 :
    cells.map Cell.bin = (List.range I.bins).filter
      (fun k => (List.range I.types).any (adopted I alive g k)))
  have hactive := List.any_eq_true.mpr ⟨ty,List.mem_range.mpr ht,ha⟩
  have hmem : bin ∈ cells.map Cell.bin := eq ▸ List.mem_filter.mpr ⟨List.mem_range.mpr hb,hactive⟩
  obtain ⟨c,hc,e⟩ := List.mem_map.mp hmem
  exact ⟨c,hc,e,List.all_eq_true.mp (Bool.and_eq_true_iff.mp h).2 c hc⟩

variable {I : Input} {p : Profile} {M : Model I p} {alive : ByteArray}

theorem RealRow.parent_monotone (s : RealRow I M alive) :
    Monotone (fun q : ℚ => s.nval (parentEndpoint q)) := by
  intro a b h
  simp only [TernaryGraphLift.RealRow.nval_zero]
  have mono := joinAt_mono M s.li s.ri s.left s.right s.lok s.rok
  exact (div_le_div_iff_of_pos_right (scale_pos M s.li s.left)).mpr
    (sub_le_sub_right (mono (Rat.cast_le.mpr h)) _)

theorem next_of_grouped (tr : Transports M)
    (prep : ∀ i < I.states, SparseGraph.checkRatios (side I i) = true)
    (cells : Nat → List Cell)
    (s : RealRow I M alive)
    (checks : checkGeometry I alive s.geometry (cells s.geometry) = true) {x : ℝ} (hx : x ∈ s.target) :
    ∃ t : RealRow I M alive,
      Extends s.arms t.arms ∧ totalLength s.arms < totalLength t.arms ∧ x ∈ t.target := by
  obtain ⟨c,_,hc,h⟩ := checkGeometry_cell I alive s.geometry (cells s.geometry)
    checks s.k s.j s.kbound s.jbound s.adoptedRow
  have hbox := s.ratio_hull
  rw [← hc] at hbox
  obtain ⟨ord,hg⟩ := Bool.and_eq_true_iff.mp h
  have H : ∀ a b, cmp (L I s.geometry) (R I s.geometry) (box I c.bin) a b = true →
      s.nval a ≤ s.nval b := by
    intro a b hcmp
    simpa only [SparseGraph.L,SparseGraph.R,RealRow.nval,s.gleft,s.gright]
      using cmp_sound _ _ _ (z M s.li s.left) (z M s.ri s.right)
        (scale M s.ri s.right / scale M s.li s.left)
        (by simpa only [SparseGraph.L,s.gleft] using sparseDifference M s.li s.lbound s.left s.lok (prep _ s.lbound))
        (by simpa only [SparseGraph.R,s.gright] using sparseDifference M s.ri s.rbound s.right s.rok (prep _ s.rbound))
        hbox a b hcmp
  obtain ⟨i,hi,hv,hcover⟩ := checkGroups_coverage
    (cmp (L I s.geometry) (R I s.geometry) (box I c.bin)) I alive s.geometry c.bin c.vertices
    (packPaths I (knots I) c) s.nval H (RealRow.parent_monotone s) hg
    s.j s.jbound (by simpa only [hc] using s.adoptedRow)
    ((x-3)/scale M s.li s.left) (s.parent_nval hx)
  let v := c.vertices[i]?.getD default
  have vm : v ∈ c.vertices.toList := by
    simp only [v,Array.getElem?_eq_getElem hi,Option.getD_some]
    exact Array.getElem_mem_toList hi
  have vord : v.band.lo ≤ v.band.hi := of_decide_eq_true (List.all_eq_true.mp ord v vm)
  exact next_of_vertex tr s v (by simpa only [v,hc] using hv) vord hcover

theorem spectra_of_grouped_graph (tr : Transports M)
    (prep : ∀ i < I.states, SparseGraph.checkRatios (side I i) = true)
    (cells : Nat → List Cell)
    (checks : ∀ g < I.states*I.states, checkGeometry I alive g (cells g) = true)
    (order : ∀ j < I.types, (band I j).lo ≤ (band I j).hi)
    (s : RealRow I M alive) {x : ℝ} (hx : x ∈ s.target)
    (hl : s.left.map Subtype.val = p.leftRoot) (hr : s.right.map Subtype.val = p.rightRoot)
    (long : Bool) (ne : ∀ b ∈ p.bans, b ≠ []) (rev : ∀ b ∈ p.bans, b.reverse ∈ p.bans)
    (seamLaw : ∀ u v, Avoids p u → Avoids p v → Avoids p (seam long u v))
    (small : (18/5 : ℚ) ≤ p.cap)
    (receipt : ∀ k : Int, k ≠ 0 → ∃ enc, replay p (regionalCase k) enc = true)
    (ht : (p.cap : ℝ) ≤ x) :
    x ∈ Berstein.markovSpectrum ∩ ternaryPerronSpectrum := by
  refine spectra_of_rooted_path p x s.arms (fun v : RealRow I M alive => x ∈ v.target)
    RealRow.arms ⟨s,hx,rfl⟩ (fun c hc => c.physical hc order) ?_ hl hr long ne rev seamLaw small receipt ht
  intro c hc
  obtain ⟨d,e,g,h⟩ := next_of_grouped tr prep cells c (checks _ c.gbound) hc
  exact ⟨d,h,e,g⟩

#print axioms next_of_grouped
#print axioms spectra_of_grouped_graph
end Berstein.SparseGrouped
