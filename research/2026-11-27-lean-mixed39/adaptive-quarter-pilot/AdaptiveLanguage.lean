import AdaptiveChartLabels

namespace Berstein.AdaptiveQuarter
open List
set_option maxRecDepth 50000
set_option maxHeartbeats 14000000

def prefixes : List (List Nat) :=
  chartBans.flatMap (fun b => (List.range b.length).map (fun i => b.take i))

theorem mem_prefixes {p : List Nat} :
    p ∈ prefixes ↔ ∃ b ∈ chartBans, p <+: b ∧ p.length < b.length := by
  simp only [prefixes, List.mem_flatMap, List.mem_map, List.mem_range]
  constructor
  · rintro ⟨b,hb,i,hi,rfl⟩
    exact ⟨b,hb,List.take_prefix i b,by simp [List.length_take]; omega⟩
  · rintro ⟨b,hb,hs,hl⟩
    obtain ⟨s,rfl⟩ := hs
    exact ⟨p++s,hb,p.length,hl,by simp⟩

theorem wordSuffix_iff {p w : List Nat} : wordSuffix p w = true ↔ p <:+ w := by
  simp only [wordSuffix, decide_eq_true_eq]
  constructor
  · intro h
    rw [← h]
    exact List.drop_suffix _ _
  · rintro ⟨t,rfl⟩
    simp

def hasContext (w c : List Nat) : Prop :=
  c <:+ w ∧ ∀ p ∈ prefixes, p <:+ w → p <:+ c

private theorem fold_longest (xs : List (List Nat)) (w a : List Nat)
    (ha : a <:+ w) (hs : ∀ p ∈ xs, p <:+ w) :
    let c := xs.foldl (fun best p => if best.length < p.length then p else best) a
    c <:+ w ∧ a.length ≤ c.length ∧ ∀ p ∈ xs, p.length ≤ c.length := by
  induction xs generalizing a with
  | nil => simp [ha]
  | cons p xs ih =>
    simp only [List.foldl_cons]
    split
    · rename_i h
      have k := ih p (hs p (by simp)) (fun x hx => hs x (by simp [hx]))
      refine ⟨k.1, (Nat.le_of_lt h).trans k.2.1, ?_⟩
      intro x hx
      rcases List.mem_cons.mp hx with rfl | hx
      · exact k.2.1
      · exact k.2.2 x hx
    · rename_i h
      have k := ih a ha (fun x hx => hs x (by simp [hx]))
      refine ⟨k.1,k.2.1,?_⟩
      intro x hx
      rcases List.mem_cons.mp hx with rfl | hx
      · exact (Nat.le_of_not_gt h).trans k.2.1
      · exact k.2.2 x hx

theorem nextContext_ok (w : List Nat) : hasContext w (nextContext w) := by
  have hh := fold_longest (prefixes.filter (fun p => wordSuffix p w)) w []
    (by simp) (fun p h => wordSuffix_iff.mp (List.mem_filter.mp h).2)
  change (nextContext w) <:+ w ∧ _
  refine ⟨hh.1,?_⟩
  intro p hp hsw
  apply List.suffix_of_suffix_length_le hsw hh.1
  exact hh.2.2 p (List.mem_filter.mpr ⟨hp,wordSuffix_iff.mpr hsw⟩)

theorem prefixes_prev {p : List Nat} {d : Nat}
    (h : p ++ [d] ∈ prefixes) : p ∈ prefixes := by
  obtain ⟨b,hb,hp,hl⟩ := mem_prefixes.mp h
  apply mem_prefixes.mpr
  exact ⟨b,hb,(show p <+: p ++ [d] from ⟨[d],rfl⟩).trans hp,by simp at hl; omega⟩

theorem ban_prev {p : List Nat} {d : Nat} (h : p ++ [d] ∈ chartBans) : p ∈ prefixes := by
  apply mem_prefixes.mpr
  exact ⟨p++[d],h,⟨[d],rfl⟩,by simp⟩

theorem suffix_snoc_move {w c p : List Nat} {d : Nat} (h : hasContext w c)
    (hp : p ∈ prefixes ∨ p ∈ chartBans) :
    p <:+ w ++ [d] ↔ p <:+ c ++ [d] := by
  constructor
  · intro he
    induction p using List.reverseRecOn with
    | nil => simp
    | append_singleton q e _ =>
      obtain ⟨hs,heq⟩ := (List.suffix_append_inj_of_length_eq (by simp)).mp he
      have ed : e = d := by simpa using heq
      subst e
      exact List.suffix_append_self_iff.mpr (h.2 _ (hp.elim prefixes_prev ban_prev) hs)
  · intro he
    exact he.trans (List.suffix_append_self_iff.mpr h.1)

theorem nextContext_snoc {w c : List Nat} {d : Nat} (h : hasContext w c) :
    hasContext (w ++ [d]) (nextContext (c ++ [d])) := by
  have g := nextContext_ok (c ++ [d])
  exact ⟨g.1.trans (List.suffix_append_self_iff.mpr h.1),
    fun p hp hs => g.2 p hp ((suffix_snoc_move h (Or.inl hp)).mp hs)⟩

def Avoids (w : List Nat) : Prop := ∀ b ∈ chartBans, ¬ b <:+: w

def lastBan (w : List Nat) : Bool := chartBans.any (fun b => wordSuffix b w)

theorem lastBan_iff {w : List Nat} : lastBan w = true ↔ ∃ b ∈ chartBans, b <:+ w := by
  simp [lastBan, List.any_eq_true, wordSuffix_iff]

theorem lastBan_snoc {w c : List Nat} {d : Nat} (h : hasContext w c) :
    lastBan (c++[d]) = lastBan (w++[d]) := by
  apply Bool.eq_iff_iff.mpr
  simp only [lastBan_iff]
  exact ⟨fun ⟨b,hb,bh⟩ => ⟨b,hb,(suffix_snoc_move h (Or.inr hb)).mpr bh⟩,
    fun ⟨b,hb,bh⟩ => ⟨b,hb,(suffix_snoc_move h (Or.inr hb)).mp bh⟩⟩

theorem avoids_snoc {w c : List Nat} {d : Nat} (h : hasContext w c) (hw : Avoids w) :
    Avoids (w++[d]) ↔ lastBan (c++[d]) = false := by
  rw [lastBan_snoc h, ← Bool.not_eq_true]
  rw [lastBan_iff]
  exact ⟨fun h ⟨b,hb,hs⟩ => h b hb hs.isInfix,
    fun h b hb hs => (List.infix_concat_iff.mp hs).elim (fun hb' => h ⟨b,hb,hb'⟩) (hw b hb)⟩

def languageEdge (s d : Nat) : Option Nat :=
  (shapeEdges.find? (fun e => e.src == s && e.digit == d)).map ShapeEdge.dst

def chartStepCheck (i d : Nat) : Bool :=
  match chartLabels[i]? with
  | none => false
  | some s => decide ((languageEdge i d >>= fun j => chartLabels[j]?) = symbolicStep s d) &&
      decide ((languageEdge i d).isSome = (symbolicStep s d).isSome)

theorem chart_step_exact :
    (List.range chartLabels.length).all (fun i => [1,2,3].all (chartStepCheck i)) = true := by
  decide +kernel

theorem chart_step_sound {i d : Nat} {s : ShapeLabel} (hs : chartLabels[i]? = some s)
    (hd : d ∈ [1,2,3]) :
    (languageEdge i d >>= fun j => chartLabels[j]?) = symbolicStep s d ∧
      (languageEdge i d).isSome = (symbolicStep s d).isSome := by
  have hi : i < chartLabels.length := by
    by_contra! hn
    simp [List.getElem?_eq_none hn] at hs
  have ck := List.all_eq_true.mp (List.all_eq_true.mp chart_step_exact i (List.mem_range.mpr hi)) d hd
  simp only [chartStepCheck,hs,Bool.and_eq_true,decide_eq_true_eq] at ck
  exact ck

theorem chart_step_history {i d : Nat} {s : ShapeLabel} {w : List Nat}
    (hi : chartLabels[i]? = some s) (hd : d ∈ [1,2,3])
    (hc : hasContext w s.context) (ha : Avoids w) :
    (languageEdge i d).isSome = true ↔ Avoids (w++[d]) := by
  rw [(chart_step_sound hi hd).2, avoids_snoc hc ha]
  cases he : lastBan (s.context ++ [d]) <;>
    simp_all [symbolicStep, lastBan]

theorem chart_step_context {i d j : Nat} {s : ShapeLabel} {w : List Nat}
    (hi : chartLabels[i]? = some s) (hd : d ∈ [1,2,3])
    (hc : hasContext w s.context) (hj : languageEdge i d = some j) :
    ∃ t, chartLabels[j]? = some t ∧ hasContext (w++[d]) t.context := by
  have h := chart_step_sound hi hd
  cases he : lastBan (s.context ++ [d])
  · have h' := h.1
    simp [hj, symbolicStep, show chartBans.any (fun b => wordSuffix b (s.context++[d])) = false from he] at h'
    exact ⟨_,h',nextContext_snoc hc⟩
  · have h' := h.2
    simp [hj, symbolicStep, show chartBans.any (fun b => wordSuffix b (s.context++[d])) = true from he] at h'

#print axioms chart_step_exact
#print axioms chart_step_history
#print axioms chart_step_context
end Berstein.AdaptiveQuarter
