import AdaptiveDerivative

namespace Berstein.AdaptiveQuarter
open Berstein QBounds

set_option maxRecDepth 50000
set_option maxHeartbeats 8000000

def moveDigits : Nat → Option (List Nat)
  | 0 => some []
  | 1 => some [1]
  | 5 => some [1, 2]
  | 6 => some [1, 3]
  | 8 => some [2, 2]
  | 9 => some [2, 3]
  | 25 => some [2, 2, 1]
  | 58 => some [1, 3, 1, 1]
  | _ => none

def wordMatrix (w : List Nat) : Nat × Nat × Nat × Nat :=
  w.foldl (fun (a,b,c,d) j => (b,a+j*b,d,c+j*d)) (1,0,0,1)

def labelPath (p : ShapeLabel) (w : List Nat) : Option ShapeLabel :=
  w.foldlM symbolicStep p

def moveBinding (i target : Nat) : Bool :=
  match moveDigits i, derivMove i, chartLabels[0]?, chartLabels[target]? with
  | some w, some m, some s, some t =>
    decide (wordMatrix w = (m.a,m.b,m.c,m.d) ∧ labelPath s w = some t)
  | _, _, _, _ => false

theorem witness_edges_match_chart :
    samples.all (fun p => p.hops.all
      (fun h => moveBinding h.lm h.lg && moveBinding h.rm h.rg)) = true := by
  decide +kernel

theorem wrong_child_reject : moveBinding 8 19 = false := by decide +kernel

theorem physical_sample_row {ratio z leftShape rightShape : ℝ}
    (hr : ratio ∈ Set.Icc (rho ^ (-408 : ℤ)) (rho ^ (-404 : ℤ)))
    {ls rs : Nat} {lx rx : ℝ}
    (hl0 : (exactShapes ls).mem lx) (hr0 : (exactShapes rs).mem rx)
    (hl : ChartPath shapeEdges ls lx 0 leftShape)
    (hh : ChartPath shapeEdges rs rx 0 rightShape)
    {X Y L R : Nat → ℝ}
    (hX : ∀ i, tailConforms i (X i))
    (hY : ∀ i, tailConforms i (Y i))
    (hL : ∀ p ∈ samples, ∀ h ∈ p.hops, childConforms h.lm (L h.lm))
    (hR : ∀ p ∈ samples, ∀ h ∈ p.hops, childConforms h.rm (R h.rm))
    (hz : z ∈ Set.Icc
      (evalState0 ratio (modelCoords leftShape X) (modelCoords rightShape Y) 0 0 28)
      (evalState0 ratio (modelCoords leftShape X) (modelCoords rightShape Y) 0 0 29)) :
    let eval := evalState0 ratio (modelCoords leftShape X) (modelCoords rightShape Y)
    ∃ p ∈ samples, ∃ h ∈ p.hops,
      z ∈ Set.Icc (eval h.lm h.rm h.first) (eval h.lm h.rm h.stop) ∧
      ∃ i : ℕ, ∃ hi : i < h.masks.length,
        ratio * (movedDerivative h.rm rightShape (Y 0) R /
                 movedDerivative h.lm leftShape (X 0) L) ∈
          Set.Icc (rho ^ (4*(h.a+i))) (rho ^ (4*(h.a+i+1))) ∧
        ∀ j : ℕ, h.first ≤ j → j < h.stop →
          (h.masks.get ⟨i, hi⟩).testBit j = true := by
  refine sample_state0_with_chart_tails hr hl0 hr0 hl hh hX hY
    (fun h => movedDerivative h.lm leftShape (X 0) L)
    (fun h => movedDerivative h.rm rightShape (Y 0) R) ?_ hz
  intro p hp h hm
  have chk := (List.all_eq_true.mp ((List.all_eq_true.mp sample_derivs_checked) p hp)) h hm
  obtain ⟨ckl, ckr⟩ := Bool.and_eq_true_iff.mp chk
  exact ⟨chartDerivative_sound ckl (exact_chart_invariant hl0 hl)
      (sample_tail_of_prefix (hX 0)) (hL p hp h hm),
    chartDerivative_sound ckr (exact_chart_invariant hr0 hh)
      (sample_tail_of_prefix (hY 0)) (hR p hp h hm)⟩

#print axioms witness_edges_match_chart
#print axioms physical_sample_row
#print axioms wrong_child_reject


def matrixShapeQ (w : List Nat) : ℚ :=
  let (_,_,c,d) := wordMatrix w
  (c : ℚ)/d

def seedEntries : List (Nat × List Nat) :=
  [(24, [1, 2, 1, 2, 3, 1, 2, 1, 2, 3, 1, 2, 1, 1]), (27, [2, 1, 2, 3, 3, 1, 3, 3, 1, 2, 1, 1, 1]), (20, [1, 2, 1, 2, 3, 1, 2, 1, 2, 3, 1, 2, 2]), (5, [2, 1, 2, 3, 3, 1, 3, 3, 1, 2, 1, 2, 1]), (22, [1, 2, 2, 1]), (1, [1, 1, 1, 1, 1]), (2, [1, 2, 1, 2])]

def seedWordLegal (w : List Nat) : Bool :=
  w.all (fun d => decide (1 ≤ d ∧ d ≤ 3)) &&
  !(chartBans.any fun b =>
    (List.range (w.length+1)).any fun i => decide ((w.drop i).take b.length = b))

def readLabel (w : List Nat) : ShapeLabel :=
  ⟨nextContext w, (w.length % 2 == 1), w.drop (w.length - 2)⟩

def seedCheck (e : Nat × List Nat) : Bool :=
  let q := matrixShapeQ e.2
  seedWordLegal e.2 &&
    decide (chartLabels[e.1]? = some (readLabel e.2) ∧
      (exactShapes e.1).lo ≤ q ∧ q ≤ (exactShapes e.1).hi)

theorem seedEntries_ok : seedEntries.all seedCheck = true := by decide +kernel

theorem seedShape_mem {i : Nat} {w : List Nat} (h : (i,w) ∈ seedEntries) :
    (exactShapes i).mem (matrixShapeQ w : ℝ) := by
  have k := (List.all_eq_true.mp seedEntries_ok) (i,w) h
  have hp := of_decide_eq_true ((Bool.and_eq_true_iff.mp k).2)
  constructor
  · exact_mod_cast hp.2.1
  · exact_mod_cast hp.2.2

theorem seed_binding {i : Nat} {w : List Nat} (h : (i,w) ∈ seedEntries) :
    chartLabels[i]? = some (readLabel w) := by
  have k := (List.all_eq_true.mp seedEntries_ok) (i,w) h
  exact (of_decide_eq_true ((Bool.and_eq_true_iff.mp k).2)).1

/-- Digit-by-digit continuant update, verified independently of the table. -/
theorem wordMatrix_snoc (w : List Nat) (n : Nat) :
    wordMatrix (w ++ [n]) =
      (let (a,b,c,d) := wordMatrix w; (b,a+n*b,d,c+n*d)) := by
  simp [wordMatrix, List.foldl_append]

theorem chart_has_literal_state0 :
    ChartPath shapeEdges 1 (matrixShapeQ [1,1,1,1,1] : ℝ) 0 (8/13 : ℝ) := by
  have he : (⟨1,1,0⟩ : ShapeEdge) ∈ shapeEdges := by decide +kernel
  have hs : ChartPath shapeEdges 1 (matrixShapeQ [1,1,1,1,1] : ℝ)
      1 (matrixShapeQ [1,1,1,1,1] : ℝ) := ChartPath.refl _ _
  have h := ChartPath.step ⟨1,1,0⟩ he rfl hs
  have hv : (matrixShapeQ [1,1,1,1,1] : ℝ) = 5/8 := by
    have hv' : matrixShapeQ [1,1,1,1,1] = 5/8 := by decide +kernel
    rw [hv']; norm_num
  norm_num [hv] at h
  rw [hv]
  exact h

#print axioms seedShape_mem
#print axioms chart_has_literal_state0

end Berstein.AdaptiveQuarter
