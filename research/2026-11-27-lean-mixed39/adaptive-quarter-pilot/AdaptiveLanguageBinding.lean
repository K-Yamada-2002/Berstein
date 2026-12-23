import AdaptiveLanguage
import AdaptiveVerifiedRow

namespace Berstein.AdaptiveQuarter
open List HallRay.ContinuedFraction
set_option maxRecDepth 50000
set_option maxHeartbeats 14000000

def followLanguage (s : Nat) : List Nat → Option Nat
  | [] => some s
  | d::ds => languageEdge s d >>= fun t => followLanguage t ds

theorem follow_eq_chartFollow (s : Nat) (ds : List Nat) :
    followLanguage s ds = chartFollow s ds := by
  induction ds generalizing s with
  | nil => rfl
  | cons d ds ih =>
    simp only [followLanguage, languageEdge, chartFollow]
    cases h : shapeEdges.find? (fun e => e.src == s && e.digit == d) <;> simp [ih]

theorem follow_append (s : Nat) (a b : List Nat) :
    followLanguage s (a++b) = (followLanguage s a >>= fun t => followLanguage t b) := by
  induction a generalizing s with
  | nil => rfl
  | cons d ds ih =>
    simp only [List.cons_append, followLanguage]
    cases h : languageEdge s d <;> simp [ih]

theorem avoids_prefix {a b : List Nat} (ha : a <+: b) (hb : Avoids b) : Avoids a :=
  fun d hd h => hb d hd (h.trans ha.isInfix)

theorem follow_sound {ds w : List Nat} {i j : Nat} {s : ShapeLabel}
    (hi : chartLabels[i]? = some s) (hc : hasContext w s.context) (hw : Avoids w)
    (hd : ∀ d ∈ ds, d ∈ [1,2,3]) (h : followLanguage i ds = some j) :
    Avoids (w++ds) ∧ ∃ t, chartLabels[j]? = some t ∧ hasContext (w++ds) t.context := by
  induction ds generalizing i w s with
  | nil =>
    have h' : i = j := Option.some.inj h
    subst j
    simpa using ⟨hw,s,hi,hc⟩
  | cons d ds ih =>
    have hm := hd d (by simp)
    cases he : languageEdge i d with
    | none => simp [followLanguage,he] at h
    | some k =>
      have haw := (chart_step_history hi hm hc hw).mp (by simp [he])
      obtain ⟨t,ht,htc⟩ := chart_step_context hi hm hc he
      have hf : followLanguage k ds = some j := by simpa [followLanguage,he] using h
      have out := ih ht htc haw (fun d h => hd d (List.mem_cons_of_mem _ h)) hf
      simpa only [List.append_assoc,List.singleton_append] using out

theorem follow_complete {ds w : List Nat} {i : Nat} {s : ShapeLabel}
    (hi : chartLabels[i]? = some s) (hc : hasContext w s.context) (hw : Avoids w)
    (hd : ∀ d ∈ ds, d ∈ [1,2,3]) (h : Avoids (w++ds)) :
    ∃ j, followLanguage i ds = some j := by
  induction ds generalizing i w s with
  | nil => exact ⟨i,rfl⟩
  | cons d ds ih =>
    have hm := hd d (by simp)
    have ha : Avoids ((w++[d])++ds) := by simpa only [List.append_assoc,List.singleton_append] using h
    have hav := avoids_prefix (show w++[d] <+: (w++[d])++ds from ⟨ds,rfl⟩) ha
    have hs := (chart_step_history hi hm hc hw).mpr hav
    cases he : languageEdge i d with
    | none => simp [he] at hs
    | some k =>
      obtain ⟨t,ht,htc⟩ := chart_step_context hi hm hc he
      obtain ⟨j,hj⟩ := ih ht htc hav (fun d h => hd d (List.mem_cons_of_mem _ h)) ha
      exact ⟨j,by simp [followLanguage,he,hj]⟩

def wordAt (u : Nat → PartialQuotient) : Nat → List Nat
  | 0 => []
  | n+1 => wordAt u n ++ [(u n).val]

theorem wordAt_ternary {u : Nat → PartialQuotient} (hu : ∀ i, (u i).val ≤ 3) (n : Nat) :
    ∀ d ∈ wordAt u n, d ∈ [1,2,3] := by
  induction n with
  | zero => simp [wordAt]
  | succ n ih =>
    intro d h
    simp only [wordAt,List.mem_append,List.mem_singleton] at h
    rcases h with h | rfl
    · exact ih _ h
    · have a := (u n).property
      have b := hu n
      simp
      omega

theorem languageEdge_eq_digitEdge (s d : Nat) : languageEdge s d = digitEdge s d :=
  by
    have h := follow_eq_chartFollow s [d]
    rw [show followLanguage s [d] = languageEdge s d by
      simp [followLanguage]] at h
    exact h

/-- The real 56-state chart recognizes precisely the forbidden-word
    continuations of any history already bound to a vertex. -/
theorem infinite_language {i : Nat} {s : ShapeLabel} {w : List Nat}
    (hi : chartLabels[i]? = some s) (hc : hasContext w s.context) (hw : Avoids w)
    (u : Nat → PartialQuotient) (hu : ∀ n, (u n).val ≤ 3) :
    (∃ st : Nat → Nat, st 0 = i ∧ ∀ n, digitEdge (st n) (u n).val = some (st (n+1))) ↔
      ∀ n, Avoids (w ++ wordAt u n) := by
  constructor
  · rintro ⟨st,h0,hs⟩ n
    have hrun (k : Nat) : followLanguage i (wordAt u k) = some (st k) := by
      induction k with
      | zero => simp [wordAt,followLanguage,h0]
      | succ k ih =>
        rw [wordAt,follow_append,ih]
        simpa [followLanguage,languageEdge_eq_digitEdge] using hs k
    exact (follow_sound hi hc hw (wordAt_ternary hu n) (hrun n)).1
  · intro h
    let st := fun k => (followLanguage i (wordAt u k)).getD i
    have hs (k : Nat) : followLanguage i (wordAt u k) = some (st k) := by
      obtain ⟨j,hj⟩ := follow_complete hi hc hw (wordAt_ternary hu k) (h k)
      simp [st,hj]
    refine ⟨st,rfl,fun n => ?_⟩
    have hh := hs (n+1)
    rw [wordAt,follow_append,hs n] at hh
    simpa [followLanguage,languageEdge_eq_digitEdge] using hh

def avoidsCheck (w : List Nat) : Bool :=
  (List.range (w.length+1)).all fun n => !lastBan (w.take n)

theorem avoidsCheck_sound {w : List Nat} (h : avoidsCheck w = true) : Avoids w := by
  intro b hb hi
  obtain ⟨p,q,hq⟩ := hi
  have hn : (p++b).length < w.length+1 := by
    rw [← hq]; simp
  have h' := List.all_eq_true.mp h (p++b).length (List.mem_range.mpr hn)
  have ht : w.take (p++b).length = p++b := by
    rw [← hq]
    exact List.take_left
  have hh : lastBan (p++b) = true := lastBan_iff.mpr ⟨b,hb,List.suffix_append _ _⟩
  change (!lastBan (w.take (p++b).length)) = true at h'
  rw [ht, hh] at h'
  cases h'

theorem context_checked {w c : List Nat} (h : nextContext w = c) : hasContext w c :=
  h ▸ nextContext_ok w

theorem leftWord_avoids : Avoids leftWord := avoidsCheck_sound (by decide +kernel)
theorem rightWord_avoids : Avoids rightWord := avoidsCheck_sound (by decide +kernel)
theorem leftWord_context : hasContext leftWord [1] := context_checked (by decide +kernel)
theorem rightWord_context : hasContext rightWord [1] := context_checked (by decide +kernel)

theorem left_word_language (u : Nat → PartialQuotient) (hu : ∀ n, (u n).val ≤ 3) :
    (∃ st : Nat → Nat, st 0 = 0 ∧ ∀ n, digitEdge (st n) (u n).val = some (st (n+1))) ↔
      ∀ n, Avoids (leftWord ++ wordAt u n) :=
  infinite_language genuine_root leftWord_context leftWord_avoids u hu

theorem right_word_language (u : Nat → PartialQuotient) (hu : ∀ n, (u n).val ≤ 3) :
    (∃ st : Nat → Nat, st 0 = 0 ∧ ∀ n, digitEdge (st n) (u n).val = some (st (n+1))) ↔
      ∀ n, Avoids (rightWord ++ wordAt u n) :=
  infinite_language genuine_root rightWord_context rightWord_avoids u hu

theorem ban_violation_reject : avoidsCheck (leftWord ++ [3,1,3]) = false := by decide +kernel
theorem ban_transition_reject : followLanguage 0 [3,1,3] = none := by decide +kernel

#print axioms infinite_language
#print axioms left_word_language
#print axioms right_word_language
#print axioms ban_violation_reject
theorem left_word_extremal (u : Nat → PartialQuotient) (hu : ∀ n, (u n).val ≤ 3)
    (h : ∀ n, Avoids (leftWord ++ wordAt u n)) :
    physicalTail 0 ≤ value 0 u ∧ value 0 u ≤ physicalTail 1 := by
  obtain ⟨st,h0,hs⟩ := (left_word_language u hu).mpr h
  exact sample_extremal_tails u st h0 hs hu

theorem right_word_extremal (u : Nat → PartialQuotient) (hu : ∀ n, (u n).val ≤ 3)
    (h : ∀ n, Avoids (rightWord ++ wordAt u n)) :
    physicalTail 0 ≤ value 0 u ∧ value 0 u ≤ physicalTail 1 := by
  obtain ⟨st,h0,hs⟩ := (right_word_language u hu).mpr h
  exact sample_extremal_tails u st h0 hs hu

theorem realized_move_avoids {w : List Nat} {i j : Nat}
    (m : RealizedMove w i j)
    (hh : hasContext w [1]) (ha : Avoids w)
    (he : ∀ d ∈ m.extension, d ∈ [1,2,3]) :
    Avoids (w ++ m.extension) := by
  have h := follow_sound genuine_root hh ha he (by
    rw [follow_eq_chartFollow]
    exact m.follow)
  exact h.1

#print axioms left_word_extremal
#print axioms right_word_extremal
#print axioms realized_move_avoids
end Berstein.AdaptiveQuarter
