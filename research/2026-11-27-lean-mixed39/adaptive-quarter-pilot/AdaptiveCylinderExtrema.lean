import AdaptiveExtrema

namespace Berstein.AdaptiveQuarter
open Berstein QBounds HallRay.ContinuedFraction
set_option maxRecDepth 50000
set_option maxHeartbeats 12000000

def otherChild : ℕ → Option PeriodDigits
  | 0 => some ⟨[], [1,3,1,2,1,3,1,1,1,1]⟩
  | 1 => some ⟨[], [3,1,2,1,3,1,1,1,1,1]⟩
  | 5 => some ⟨[], [1,3,1,1,1,1,1,3,1,2]⟩
  | 6 => some ⟨[], [1,2,1,3,1,1,1,1,1,3]⟩
  | 8 => some ⟨[1,3,1,1,1,3,1,2], [2,3,1,3]⟩
  | 9 => some ⟨[], [1,3,2,3]⟩
  | 25 => some ⟨[3,1,1,1,3,1,2], [2,3,1,3]⟩
  | 58 => some ⟨[1,3,1,2], [2,3,1,3]⟩
  | _ => none

/-- A stream's canonical period may start before the finite chart state
    has entered its cycle. Delay the lasso cut without changing the stream. -/
def settle (p : PeriodDigits) : PeriodDigits :=
  ⟨p.pre ++ p.period ++ p.period, p.period⟩

def settledCheck (p : PeriodDigits) (s : ℕ) (lo : Bool) : Bool :=
  sameStreamCheck (settle p) p && loopCheck (settle p) s lo

def settledCheck_sound {p : PeriodDigits} {s : ℕ} {lo : Bool}
    (h : settledCheck p s lo = true) : GreedyPath digitEdge s lo (periodStream p) := by
  obtain ⟨hp,hl⟩ := Bool.and_eq_true_iff.mp h
  have g := loopCheck_sound hl
  rw [sameStreamCheck_sound hp] at g
  exact g

def cylinderCheck (i t : ℕ) : Bool :=
  match moveDigits i, derivMove i, otherChild i,
    tailDigits (sampleMoves i).2, chartLabels[t]? with
  | some w, some m, some q, some b, some lbl =>
    sameStreamCheck (q.prepend w) b && settledCheck m.child t (!lbl.odd) &&
      settledCheck q t lbl.odd &&
      decide ((sampleTails (sampleMoves i).1).hi ≤ (sampleTails (sampleMoves i).2).lo)
  | _, _, _, _, _ => false

def usedPairs : List (ℕ × ℕ) := [(0,0),(1,1),(5,2),(6,14),(8,18),(9,38),(25,23),(58,44)]

theorem usedPairs_ok :
    usedPairs.all (fun (i,t) => cylinderCheck i t) = true := by decide +kernel

theorem samplePairs_ok :
    samples.all (fun p => p.hops.all (fun h =>
      usedPairs.contains (h.lm,h.lg) && usedPairs.contains (h.rm,h.rg))) = true := by decide +kernel

theorem sample_cylinders_checked :
    samples.all (fun p => p.hops.all (fun h =>
      cylinderCheck h.lm h.lg && cylinderCheck h.rm h.rg)) = true := by
  apply List.all_eq_true.mpr
  intro p hp
  apply List.all_eq_true.mpr
  intro h hh
  obtain ⟨hl,hr⟩ := Bool.and_eq_true_iff.mp
    ((List.all_eq_true.mp ((List.all_eq_true.mp samplePairs_ok) p hp)) h hh)
  exact Bool.and_eq_true_iff.mpr
    ⟨(List.all_eq_true.mp usedPairs_ok) _ (by simpa using hl),
      (List.all_eq_true.mp usedPairs_ok) _ (by simpa using hr)⟩

theorem prefixValue_nonnegative {x : ℝ} (hx : 0 ≤ x) (w : List ℕ) :
    0 ≤ prefixValue w x := by
  induction w with
  | nil => exact hx
  | cons d ds ih =>
    rw [prefixValue]
    positivity

theorem prefixValue_between {a b y : ℝ} (ha : 0 ≤ a) (hb : 0 ≤ b)
    (h : y ∈ Set.Icc a b) (w : List ℕ) (hw : ∀ d ∈ w, 0 < d) :
    y ≥ 0 ∧ (prefixValue w y ∈ Set.Icc (prefixValue w a) (prefixValue w b) ∨
      prefixValue w y ∈ Set.Icc (prefixValue w b) (prefixValue w a)) := by
  refine ⟨ha.trans h.1, ?_⟩
  induction w with
  | nil => exact Or.inl h
  | cons d w ih =>
    have hd : (0 : ℝ) < d := by exact_mod_cast hw d (by simp)
    have fa := prefixValue_nonnegative ha w
    have fb := prefixValue_nonnegative hb w
    have fy := prefixValue_nonnegative (ha.trans h.1) w
    simp only [prefixValue]
    rcases ih (fun j hj => hw j (List.mem_cons_of_mem _ hj)) with ih | ih
    · exact Or.inr ⟨one_div_le_one_div_of_le (by positivity) (add_le_add_left ih.2 _),
                     one_div_le_one_div_of_le (by positivity) (add_le_add_left ih.1 _)⟩
    · exact Or.inl ⟨one_div_le_one_div_of_le (by positivity) (add_le_add_left ih.2 _),
                     one_div_le_one_div_of_le (by positivity) (add_le_add_left ih.1 _)⟩

theorem cylinderCheck_sound {i t : ℕ} (hc : cylinderCheck i t = true)
    (ha : anchorCheck i = true) {w : List ℕ} (hw : moveDigits i = some w)
    (u : ℕ → PartialQuotient) (s : ℕ → ℕ)
    (h0 : s 0 = t) (hs : ∀ j, digitEdge (s j) (u j).val = some (s (j+1)))
    (hu : ∀ j, (u j).val ≤ 3) :
    prefixValue w (value 0 u) ∈
      Set.Icc (physicalTail (sampleMoves i).1) (physicalTail (sampleMoves i).2) := by
  obtain ⟨v,m,hv,hm,hA⟩ := anchorCheck_sound ha
  have eq : v = w := Option.some.inj (hv.symm.trans hw)
  subst v
  have hword : ∀ d ∈ w, 1 ≤ d ∧ d ≤ 3 := by
    cases hp : tailDigits (sampleMoves i).1 with
    | none => simp [anchorCheck, hw, hm, hp] at ha
    | some p =>
      simp only [anchorCheck, hw, hm, hp] at ha
      exact fun d hd => of_decide_eq_true
        ((List.all_eq_true.mp (Bool.and_eq_true_iff.mp ha).1) d hd)
  cases hq : otherChild i with
  | none => simp [cylinderCheck, hw, hm, hq] at hc
  | some q =>
    cases hb : tailDigits (sampleMoves i).2 with
    | none => simp [cylinderCheck, hw, hm, hq, hb] at hc
    | some b =>
      cases ht : chartLabels[t]? with
      | none => simp [cylinderCheck, hw, hm, hq, hb, ht] at hc
      | some lbl =>
        simp only [cylinderCheck, hw, hm, hq, hb, ht, Bool.and_eq_true] at hc
        obtain ⟨⟨⟨hB,hM⟩, hQ⟩, hord⟩ := hc
        have hmin := greedy_is_extreme (settledCheck_sound hM) u s h0 hs hu
        have hmax := greedy_is_extreme (settledCheck_sound hQ) u s h0 hs hu
        have ha0 := (value_zero_mem_Icc (periodStream m.child)).1
        have hb0 := (value_zero_mem_Icc (periodStream q)).1
        have parentLow : physicalTail (sampleMoves i).1 = prefixValue w (periodValue m.child) := by
          simpa only [physicalChild, hm] using hA
        have parentHigh : physicalTail (sampleMoves i).2 = prefixValue w (periodValue q) := by
          have he := sameStreamCheck_sound hB
          have f := periodValue_prepend hword q
          simpa only [physicalTail, hb, periodValue, he] using f
        have hL := sample_tail_of_prefix (physicalTail_conforms (sampleMoves i).1)
        have hH := sample_tail_of_prefix (physicalTail_conforms (sampleMoves i).2)
        have hle : physicalTail (sampleMoves i).1 ≤ physicalTail (sampleMoves i).2 :=
          hL.2.trans (le_trans (by exact_mod_cast (of_decide_eq_true hord)) hH.1)
        rw [parentLow, parentHigh] at hle ⊢
        have H : prefixValue w (value 0 u) ∈ Set.Icc (prefixValue w (periodValue m.child))
            (prefixValue w (periodValue q)) ∨
          prefixValue w (value 0 u) ∈ Set.Icc (prefixValue w (periodValue q))
            (prefixValue w (periodValue m.child)) := by
          cases he : lbl.odd
          · simp only [he, Bool.not_false, if_true, Bool.false_eq_true, if_false] at hmin hmax
            exact (prefixValue_between ha0 hb0 ⟨hmin,hmax⟩ w (fun d hd => (hword d hd).1)).2
          · simp only [he, Bool.not_true, Bool.false_eq_true, if_false, if_true] at hmin hmax
            exact ((prefixValue_between hb0 ha0 ⟨hmax,hmin⟩ w (fun d hd => (hword d hd).1)).2).symm
        rcases H with H | H
        · exact H
        · exact ⟨hle.trans H.1, H.2.trans hle⟩

def MoveBounds (i t : ℕ) : Prop :=
  ∀ w, moveDigits i = some w → ∀ (u : ℕ → PartialQuotient) (states : ℕ → ℕ),
    states 0 = t → (∀ j, digitEdge (states j) (u j).val = some (states (j+1))) →
    (∀ j, (u j).val ≤ 3) → prefixValue w (value 0 u) ∈
      Set.Icc (physicalTail (sampleMoves i).1) (physicalTail (sampleMoves i).2)

theorem actual_hop_endpoints {p : Piece} (hp : p ∈ samples) {h : Hop} (hh : h ∈ p.hops) :
    MoveBounds h.lm h.lg ∧ MoveBounds h.rm h.rg := by
  have get (f : Hop → Bool) (a : samples.all (fun p => p.hops.all f) = true) : f h = true :=
    (List.all_eq_true.mp ((List.all_eq_true.mp a) p hp)) h hh
  obtain ⟨hl,hr⟩ := Bool.and_eq_true_iff.mp (get _ sample_cylinders_checked)
  obtain ⟨al,ar⟩ := Bool.and_eq_true_iff.mp (get _ usedAnchors_checked)
  exact ⟨fun _ hw => cylinderCheck_sound hl al hw, fun _ hw => cylinderCheck_sound hr ar hw⟩

#print axioms actual_hop_endpoints
#print axioms sample_cylinders_checked
#print axioms cylinderCheck_sound
end Berstein.AdaptiveQuarter
