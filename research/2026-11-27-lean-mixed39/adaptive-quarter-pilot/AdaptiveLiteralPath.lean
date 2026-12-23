import AdaptivePhysicalSample

namespace Berstein.AdaptiveQuarter
open Berstein QBounds
set_option maxRecDepth 50000
set_option maxHeartbeats 12000000

/-- Read a digit from the actual chart; the proof below uses membership of
    the chosen edge, not an independently supplied real-valued orbit. -/
def chartFollow (s : ℕ) : List ℕ → Option ℕ
  | [] => some s
  | d::ds => do
    let e ← shapeEdges.find? (fun e => e.src == s && e.digit == d)
    chartFollow e.dst ds

theorem chartFollow_cons_sound {s t d : ℕ} {ds : List ℕ}
    (h : chartFollow s (d::ds) = some t) :
    ∃ e ∈ shapeEdges, e.src = s ∧ e.digit = d ∧ chartFollow e.dst ds = some t := by
  cases he : shapeEdges.find? (fun e => e.src == s && e.digit == d) with
  | none => simp [chartFollow, he] at h
  | some e =>
    have hm := List.mem_of_find?_eq_some he
    have hp := List.find?_some he
    obtain ⟨hs, hd⟩ := Bool.and_eq_true_iff.mp hp
    exact ⟨e, hm, eq_of_beq hs, eq_of_beq hd, by simpa [chartFollow, he] using h⟩

theorem wordMatrix_den_pos (w : List ℕ) (hw : ∀ d ∈ w, 0 < d) :
    0 < (wordMatrix w).2.2.2 := by
  induction w using List.reverseRecOn with
  | nil => decide
  | append_singleton w j ih =>
    have hd := ih (fun d hd => hw d (List.mem_append_left _ hd))
    have hj := hw j (by simp)
    rw [wordMatrix_snoc]
    rcases hm : wordMatrix w with ⟨a,b,c,d⟩
    simp only [hm] at hd ⊢
    exact Nat.add_pos_right _ (Nat.mul_pos hj hd)

theorem matrixShape_snoc {w : List ℕ} {j : ℕ}
    (hw : ∀ d ∈ w, 0 < d) (hj : 0 < j) :
    (matrixShapeQ (w ++ [j]) : ℝ) = 1 / ((matrixShapeQ w : ℝ) + j) := by
  have hden := wordMatrix_den_pos w hw
  unfold matrixShapeQ
  rw [wordMatrix_snoc]
  rcases hm : wordMatrix w with ⟨a,b,c,d⟩
  simp only [hm] at hden
  push_cast
  have hd : (0 : ℝ) < d := by exact_mod_cast hden
  have hn : (0 : ℝ) < j := by exact_mod_cast hj
  have hc : (0 : ℝ) ≤ c := Nat.cast_nonneg _
  have hg : 0 < (c : ℝ) + (j : ℝ) * d := by positivity
  have hh : 0 < (c : ℝ) / d + j := by positivity
  field_simp [ne_of_gt hd, ne_of_gt hg, ne_of_gt hh]

theorem chartFollow_matrix {s t : ℕ} {w ds : List ℕ}
    (hw : ∀ d ∈ w, 0 < d) (hds : ∀ d ∈ ds, 0 < d)
    (h : chartFollow s ds = some t) :
    ChartPath shapeEdges s (matrixShapeQ w : ℝ) t (matrixShapeQ (w ++ ds) : ℝ) := by
  have go (ds : List ℕ) (i : ℕ) (v : List ℕ)
      (hv : ∀ d ∈ v, 0 < d) (hds : ∀ d ∈ ds, 0 < d)
      (hp : ChartPath shapeEdges s (matrixShapeQ w : ℝ) i (matrixShapeQ v : ℝ))
      (he : chartFollow i ds = some t) :
      ChartPath shapeEdges s (matrixShapeQ w : ℝ) t (matrixShapeQ (v ++ ds) : ℝ) := by
    induction ds generalizing i v with
    | nil =>
      have eq : i = t := Option.some.inj he
      subst t
      simpa using hp
    | cons d ds ih =>
      obtain ⟨e, hm, hs, hd, hf⟩ := chartFollow_cons_sound he
      have hpd : 0 < d := hds d (by simp)
      have ht : ChartPath shapeEdges s (matrixShapeQ w : ℝ) e.dst
          (matrixShapeQ (v ++ [d]) : ℝ) := by
        rw [matrixShape_snoc hv hpd]
        simpa only [hd] using ChartPath.step e hm hs hp
      simpa only [List.append_assoc, List.singleton_append] using
        ih e.dst (v ++ [d]) (fun j hj => by
          simp only [List.mem_append, List.mem_singleton] at hj
          rcases hj with hj | rfl
          · exact hv j hj
          · exact hpd)
          (fun j hj => hds j (List.mem_cons_of_mem _ hj)) ht hf
  exact go ds s w hw hds (ChartPath.refl _ _) h

def literalState0Seed : List ℕ := [1,1,1,1,1]

theorem literalState0Seed_mem : (1, literalState0Seed) ∈ seedEntries := by
  decide +kernel

theorem actual_state0_path {ds : List ℕ} (hd : ∀ d ∈ ds, 0 < d)
    (hp : chartFollow 1 ds = some 0) :
    ChartPath shapeEdges 1 (matrixShapeQ literalState0Seed : ℝ) 0
      (matrixShapeQ (literalState0Seed ++ ds) : ℝ) :=
  chartFollow_matrix (by simp [literalState0Seed]) hd hp

def moveFollows (h : Hop) : Bool :=
  match moveDigits h.lm, moveDigits h.rm with
  | some l, some r => decide (chartFollow 0 l = some h.lg ∧ chartFollow 0 r = some h.rg)
  | _, _ => false

theorem actual_moves_follow :
    samples.all (fun p => p.hops.all moveFollows) = true := by decide +kernel

theorem wrong_literal_reject : chartFollow 0 [4] = none := by decide +kernel

#print axioms chartFollow_matrix
#print axioms actual_moves_follow
#print axioms actual_state0_path
#print axioms wrong_literal_reject
end Berstein.AdaptiveQuarter
