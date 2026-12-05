import TernaryGraphStep
import SparseGraph

namespace Berstein.TernaryGraphLift
open HallRay.ContinuedFraction Berstein.GraphCertificate
open Berstein.PrefixPath Berstein.GuardCases Berstein.Splice20 Berstein.Pad20
variable {I : Input} {p : Profile} {M : Model I p} {alive : ByteArray}

def sparseGeometry (I : Input) (alive : ByteArray) (g : Nat) (cells : List Cell) : Bool :=
  decide (cells.map Cell.bin = (List.range I.bins).filter
    (fun bin => (List.range I.types).any (adopted I alive g bin))) &&
  cells.all (SparseGraph.cell I alive g)

theorem sparseGeometry_cell (I : Input) (alive : ByteArray) (g : Nat) (cells : List Cell)
    (h : sparseGeometry I alive g cells = true)
    (bin ty : Nat) (hb : bin < I.bins) (ht : ty < I.types)
    (ha : adopted I alive g bin ty = true) :
    ∃ c ∈ cells, c.bin = bin ∧ SparseGraph.cell I alive g c = true := by
  have eq := (of_decide_eq_true (Bool.and_eq_true_iff.mp h).1 :
    cells.map Cell.bin = (List.range I.bins).filter
      (fun k => (List.range I.types).any (adopted I alive g k)))
  have hactive := List.any_eq_true.mpr ⟨ty,List.mem_range.mpr ht,ha⟩
  have hmem : bin ∈ cells.map Cell.bin := eq ▸ List.mem_filter.mpr ⟨List.mem_range.mpr hb,hactive⟩
  obtain ⟨c,hc,e⟩ := List.mem_map.mp hmem
  exact ⟨c,hc,e,List.all_eq_true.mp (Bool.and_eq_true_iff.mp h).2 c hc⟩

theorem sparseDifference (M : Model I p) (i : Nat) (hi : i < I.states) (w : Word) (hw : M.ok i w)
    (hprep : SparseGraph.checkRatios (side I i) = true) :
    ∀ a < (side I i).tails.size, ∀ b < (side I i).tails.size,
      (SparseGraph.difference (side I i) a b).mem (z M i w a-z M i w b) := by
  simpa only [z,scale] using SparseGraph.diff_sound (side I i) w (M.raw i)
    hprep (M.anchorIdx i hi) (M.shape i w hw) (M.shape0 i hi)
    (M.rawMem i hi) (fun j _ => (M.rawUnit i j).1) (M.parity i w hw)

theorem next_of_sparse (tr : Transports M)
    (prep : ∀ i < I.states, SparseGraph.checkRatios (side I i) = true)
    (cells : Nat → List Cell)
    (s : RealRow I M alive)
    (checks : sparseGeometry I alive s.geometry (cells s.geometry) = true) {x : ℝ} (hx : x ∈ s.target) :
    ∃ t : RealRow I M alive,
      Extends s.arms t.arms ∧ totalLength s.arms < totalLength t.arms ∧ x ∈ t.target := by
  obtain ⟨c,_,hc,h⟩ := sparseGeometry_cell I alive s.geometry (cells s.geometry)
    checks s.k s.j s.kbound s.jbound s.adoptedRow
  have hbox := s.ratio_hull
  rw [← hc] at hbox
  have src := s.parent_nval hx
  obtain ⟨v,_,ord,hv,hcover⟩ := SparseGraph.cell_cover I alive s.geometry c
    (z M s.li s.left) (z M s.ri s.right) (scale M s.ri s.right / scale M s.li s.left)
    (by simpa only [SparseGraph.L,s.gleft] using sparseDifference M s.li s.lbound s.left s.lok (prep _ s.lbound))
    (by simpa only [SparseGraph.R,s.gright] using sparseDifference M s.ri s.rbound s.right s.rok (prep _ s.rbound))
    hbox h s.j s.jbound (by simpa only [hc] using s.adoptedRow)
    ((x-3)/scale M s.li s.left)
    (by simpa only [SparseGraph.L,SparseGraph.R,RealRow.nval,s.gleft,s.gright] using src)
  apply next_of_vertex tr s v (by simpa only [hc] using hv) ord
  simpa only [SparseGraph.L,SparseGraph.R,RealRow.nval,s.gleft,s.gright] using hcover

theorem spectra_of_sparse_graph (tr : Transports M)
    (prep : ∀ i < I.states, SparseGraph.checkRatios (side I i) = true)
    (cells : Nat → List Cell)
    (checks : ∀ g < I.states*I.states, sparseGeometry I alive g (cells g) = true)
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
  obtain ⟨d,e,g,h⟩ := next_of_sparse tr prep cells c (checks _ c.gbound) hc
  exact ⟨d,h,e,g⟩

#print axioms next_of_sparse
#print axioms spectra_of_sparse_graph
end Berstein.TernaryGraphLift
