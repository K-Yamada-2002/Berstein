import Berstein.GraphNumericSound
import Berstein.GraphCertificateFacts

/-! Check a normalized cell with only the linear-size ratio cache. The
quadratic matrix of rational differences is recomputed at the queried
indices. This is useful for R7/W13: the upstream all-pairs allocation
is far larger than the actual sparse row witness. -/
namespace Berstein.SparseGraph
open Berstein.GraphCertificate HallRay.ContinuedFraction

def prepareRatios (s : Side) : Option Side := do
  let mut rs := #[]
  for i in [:s.tails.size] do
    let b ← if i = s.anchor then some (QBounds.point 1)
      else ratioBounds s.shape (s.tails[s.anchor]?.getD default) (s.tails[i]?.getD default)
    rs := rs.push b
  return {s with ratios := rs, deltas := #[]}

def checkRatios (s : Side) : Bool :=
  decide (s.ratios.size = s.tails.size) &&
  (List.range s.tails.size).all (fun i => decide
    ((if i = s.anchor then some (QBounds.point 1)
      else ratioBounds s.shape (s.tails[s.anchor]?.getD default) (s.tails[i]?.getD default)) =
      some (s.ratios[i]?.getD default)))

def difference (s : Side) (i j : Nat) : QBounds :=
  deltaBounds s.parity
    (s.tails[i]?.getD default) (s.tails[j]?.getD default)
    (s.ratios[i]?.getD default) (s.ratios[j]?.getD default) (i == j)

theorem diff_sound (s : Side) (w : Word) (raw : Nat → ℝ)
    (hcheck : checkRatios s = true) (ha : s.anchor < s.tails.size)
    (hshape : s.shape.mem (denominatorRatio w)) (hshape0 : 0 ≤ s.shape.lo)
    (htails : ∀ i < s.tails.size, (s.tails[i]?.getD default).mem (raw i))
    (hnonneg : ∀ i < s.tails.size, 0 ≤ raw i)
    (hparity : (-1 : ℝ)^w.length = if s.parity then -1 else 1) :
    ∀ i < s.tails.size, ∀ j < s.tails.size,
      (difference s i j).mem
        (tailMap w (raw i)/Normalization.scale w (raw s.anchor) -
         tailMap w (raw j)/Normalization.scale w (raw s.anchor)) := by
  have hr : ∀ i < s.tails.size,
      (if i = s.anchor then some (QBounds.point 1)
        else ratioBounds s.shape (s.tails[s.anchor]?.getD default) (s.tails[i]?.getD default)) =
        some (s.ratios[i]?.getD default) := by
    simpa only [checkRatios,Bool.and_eq_true,decide_eq_true_eq,List.all_eq_true,List.mem_range]
      using (show ((List.range s.tails.size).all (fun i => decide
        ((if i = s.anchor then some (QBounds.point 1)
          else ratioBounds s.shape (s.tails[s.anchor]?.getD default) (s.tails[i]?.getD default)) =
          some (s.ratios[i]?.getD default)))) = true from (Bool.and_eq_true_iff.mp hcheck).2)
  have hrat : ∀ i < s.tails.size, (s.ratios[i]?.getD default).mem
      (Normalization.ratio (denominatorRatio w) (raw s.anchor) (raw i)) := by
    intro i hi
    have hri := hr i hi
    by_cases he : i = s.anchor
    · rw [if_pos he] at hri
      rw [← Option.some.inj hri, he,
        Normalization.ratio_self (denominatorRatio_mem_Icc w).1 (hnonneg _ ha)]
      simpa using QBounds.point_sound 1
    · rw [if_neg he] at hri
      exact ratioBounds_sound _ _ _ _ hshape hshape0 (htails _ ha)
        (htails i hi) (hnonneg i hi) hri
  intro i hi j hj
  have heq : tailMap w (raw i)/Normalization.scale w (raw s.anchor) -
      tailMap w (raw j)/Normalization.scale w (raw s.anchor) =
      (tailMap w (raw i)-tailMap w (raw j))/Normalization.scale w (raw s.anchor) := by ring
  rw [heq, Normalization.normalized_difference w (hnonneg _ ha)
    (hnonneg i hi) (hnonneg j hj), hparity]
  by_cases hij : i = j
  · subst j
    simp [difference,deltaBounds,QBounds.point,QBounds.mem]
  · have hdif := Normalization.unsigned_difference_enclosure _ _ _ _
        (htails i hi) (htails j hj) (hrat i hi) (hrat j hj)
    cases hp : s.parity
    · simpa [difference,deltaBounds,hij,hp] using hdif
    · convert QBounds.neg_sound _ _ hdif using 1 <;>
        simp [difference,deltaBounds,hij,hp] <;> ring

def diffEnd (s : Side) (ae : Nat) (ap : ℚ) (be : Nat) (bp : ℚ) : Option QBounds :=
  let a := s.transitions[ae]?.getD default
  let b := s.transitions[be]?.getD default
  differenceFromCoefficients s.tails.size (difference s)
    (endpointCoefficients a.lowerId a.upperId ap b.lowerId b.upperId bp)

theorem diffEnd_sound (s : Side) (z : Nat → ℝ)
    (hd : ∀ i < s.tails.size, ∀ j < s.tails.size, (difference s i j).mem (z i-z j))
    (ae : Nat) (ap : ℚ) (be : Nat) (bp : ℚ) (bounds : QBounds)
    (h : diffEnd s ae ap be bp = some bounds) :
    bounds.mem (sideEndpointValue s z ae ap-sideEndpointValue s z be bp) := by
  have hs := differenceFromCoefficients_sound s.tails.size (difference s) _ z hd bounds h
  have heq : termEval (endpointCoefficients
      (s.transitions[ae]?.getD default).lowerId (s.transitions[ae]?.getD default).upperId ap
      (s.transitions[be]?.getD default).lowerId (s.transitions[be]?.getD default).upperId bp) z =
      sideEndpointValue s z ae ap-sideEndpointValue s z be bp := by
    simp only [termEval,endpointCoefficients,List.map_cons,List.map_nil,List.sum_cons,
      List.sum_nil,Rat.cast_sub,Rat.cast_one,Rat.cast_neg,sideEndpointValue]
    ring
  rw [heq] at hs
  exact hs

def cmp (l r : Side) (ratio : QBounds) (a b : Endpoint) : Bool :=
  match diffEnd l b.left b.proportion a.left a.proportion,
      diffEnd r b.right b.proportion a.right a.proportion with
  | some x, some y => (QBounds.add x (QBounds.mul ratio y)).nonnegativeTest
  | _, _ => false

theorem cmp_sound (l r : Side) (ratio : QBounds) (zl zr : Nat → ℝ) (S : ℝ)
    (hl : ∀ i < l.tails.size, ∀ j < l.tails.size, (difference l i j).mem (zl i-zl j))
    (hr : ∀ i < r.tails.size, ∀ j < r.tails.size, (difference r i j).mem (zr i-zr j))
    (hS : ratio.mem S) (a b : Endpoint) (h : cmp l r ratio a b = true) :
    endpointValue l r zl zr S a ≤ endpointValue l r zl zr S b := by
  cases ha : diffEnd l b.left b.proportion a.left a.proportion <;>
    cases hb : diffEnd r b.right b.proportion a.right a.proportion <;>
      simp [cmp,ha,hb] at h
  have hleft := diffEnd_sound l zl hl _ _ _ _ _ ha
  have hright := diffEnd_sound r zr hr _ _ _ _ _ hb
  have hn := QBounds.nonnegativeTest_sound _ _
    (QBounds.add_sound _ _ _ _ hleft (QBounds.mul_sound _ _ _ _ hS hright)) h
  dsimp [endpointValue]
  linarith

abbrev L (I : Input) (g : Nat) : Side := I.sides[g/I.states]?.getD default
abbrev R (I : Input) (g : Nat) : Side := I.sides[g%I.states]?.getD default
abbrev box (I : Input) (k : Nat) : QBounds :=
  ⟨(I.grid[k]?.getD default).lo,(I.grid[k+1]?.getD default).hi⟩

def cell (I : Input) (alive : ByteArray) (g : Nat) (c : Cell) : Bool :=
  let selected := (List.range I.types).filter (adopted I alive g c.bin)
  decide (c.bin < I.bins ∧ c.paths.map Path.type = selected) &&
    (c.vertices.toList.all (fun v => decide (v.band.lo ≤ v.band.hi) && checkVertex I alive g c.bin v) &&
      c.paths.all (checkPath (cmp (L I g) (R I g) (box I c.bin)) I (knots I) c.vertices))

theorem cell_cover (I : Input) (alive : ByteArray) (g : Nat) (c : Cell)
    (zl zr : Nat → ℝ) (S : ℝ)
    (hl : ∀ i < (L I g).tails.size, ∀ j < (L I g).tails.size, (difference (L I g) i j).mem (zl i-zl j))
    (hr : ∀ i < (R I g).tails.size, ∀ j < (R I g).tails.size, (difference (R I g) i j).mem (zr i-zr j))
    (hS : (box I c.bin).mem S)
    (h : cell I alive g c = true) :
    let ev := endpointValue (L I g) (R I g) zl zr S
    ∀ ty < I.types, adopted I alive g c.bin ty = true →
    ∀ x ∈ Set.Icc (ev (parentEndpoint (I.bands[ty]?.getD default).lo))
        (ev (parentEndpoint (I.bands[ty]?.getD default).hi)),
      ∃ v ∈ c.vertices, v.band.lo ≤ v.band.hi ∧ checkVertex I alive g c.bin v = true ∧
        x ∈ Set.Icc (ev (vertexLower I v)) (ev (vertexUpper I v)) := by
  have hd :
      (c.bin < I.bins ∧ c.paths.map Path.type =
        (List.range I.types).filter (adopted I alive g c.bin)) ∧
      (∀ v ∈ c.vertices.toList, v.band.lo ≤ v.band.hi ∧ checkVertex I alive g c.bin v = true) ∧
      (∀ q ∈ c.paths, checkPath (cmp (L I g) (R I g) (box I c.bin)) I (knots I) c.vertices q = true) := by
    simpa only [cell,Bool.and_eq_true,decide_eq_true_eq,List.all_eq_true] using h
  intro ev ty hty ha x hx
  have ht : ty ∈ c.paths.map Path.type := by
    rw [hd.1.2]
    exact List.mem_filter.mpr ⟨List.mem_range.mpr hty,ha⟩
  obtain ⟨q,hq,htype⟩ := List.mem_map.mp ht
  obtain ⟨i,_,hi,hmem⟩ := checkPath_sound _ I (knots I) c.vertices ev
    (cmp_sound _ _ _ _ _ _ hl hr hS) q (hd.2.2 q hq) x (by simpa [htype] using hx)
  let v := c.vertices[i]?.getD default
  have hv : v ∈ c.vertices := by
    simp only [v,Array.getElem?_eq_getElem hi,Option.getD_some]
    exact Array.getElem_mem hi
  have hrow := hd.2.1 v (by simpa using hv)
  exact ⟨v,hv,hrow.1,hrow.2,hmem⟩

#print axioms diff_sound
#print axioms cmp_sound
#print axioms cell_cover
end Berstein.SparseGraph
