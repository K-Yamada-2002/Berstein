import GapGreedy

namespace Berstein.GapExclusion
open HallRay.ContinuedFraction GapWindows GapOrder GapFinite GapGreedy

structure Entry where
  left : Path
  right : Path
  maximize : Bool

def entry (maxi : Bool) (l lc r rc : String) : Entry :=
  ⟨⟨parse l, parse lc⟩, ⟨parse r, parse rc⟩, maxi⟩

def alphaEntry : Entry := entry true "1212133213121313111" "313121313111" "1312123313121313111" "313121313111"
def betaEntry : Entry := entry false "1212133213134443113" "131213131113" "1312123313123131213" "131113131213"
def entries : List Entry := [alphaEntry,
entry false "1212133213134443111" "131312131311" "1312123313123131213" "131113131213",
entry false "12121332131344431121313121213131211" "131312131311" "1312123313123131213" "131113131213",
betaEntry,
entry false "12121332131344431211" "313121313111" "1312123313123131213" "131113131213",
entry false "12121332131344431221313121213131211" "131312131311" "1312123313123131213" "131113131213",
entry false "121213321313444312313" "121313111313" "1312123313123131213" "131113131213",
entry false "12121332131344431311" "313121313111" "1312123313123131213" "131113131213",
entry false "12121332131344431321313121213131211" "131312131311" "1312123313123131213" "131113131213",
entry false "121213321313444313313" "121313111313" "1312123313123131213" "131113131213",
entry false "121213321313444313444311" "313121313111" "1312123313123131213" "131113131213" ]

def pref (u : ℕ → PartialQuotient) (n : ℕ) : Word := (List.range n).map u
def word (e : Entry) : Word :=
  (pref (stream e.left) 19).reverse ++ parse "3" ++ pref (stream e.right) 19

noncomputable def valueAt (e : Entry) : ℝ := by
  exact 3 + cf (stream e.left) + cf (stream e.right)

noncomputable def alpha := valueAt alphaEntry
noncomputable def beta := valueAt betaEntry

def entryBounds (e : Entry) : QBounds :=
  ((QBounds.point 3).add
    (CFPrefixBounds.enclose (pref (stream e.left) 72) terminal)).add
    (CFPrefixBounds.enclose (pref (stream e.right) 72) terminal)

def pathTest (p : Path) (maximize : Bool) : Bool :=
  decide (0 < p.cycle.length ∧ p.cycle.length % 2 = 0 ∧ 19 ≤ p.stem.length) &&
  (p.stem ++ p.cycle).all (fun a => decide (a.val ≤ 4)) &&
  validates p maximize

theorem entryChecks :
    entries.all (fun e => pathTest e.left e.maximize && pathTest e.right e.maximize) = true := by
  decide +kernel

theorem orientationCheck : symmetricRoots = entries.map word ++ (entries.map word).map List.reverse := by
  decide +kernel

theorem reversalCheck : bans.all (fun w => decide (w.reverse ∈ bans)) = true := by
  decide +kernel

theorem stream_bound {p : Path} {maximize : Bool} (h : pathTest p maximize = true)
    (i : ℕ) : (stream p i).val ≤ 4 := by
  simp only [pathTest, Bool.and_eq_true] at h
  have getBound {w : Word} {j : ℕ} (hh : ∀ a ∈ w, a.val ≤ 4) : (GapGreedy.get w j).val ≤ 4 := by
    by_cases hj : j < w.length
    · simpa [GapGreedy.get, List.getElem?_eq_getElem hj] using hh w[j] (List.getElem_mem hj)
    · simp [GapGreedy.get, List.getElem?_eq_none (Nat.le_of_not_gt hj)]; decide
  unfold stream
  split
  · exact getBound (fun a ha => of_decide_eq_true (List.all_eq_true.mp h.1.2 a (by simp [ha])))
  · exact getBound (fun a ha => of_decide_eq_true (List.all_eq_true.mp h.1.2 a (by simp [ha])))

theorem path_sound {p : Path} {maximize : Bool} (h : pathTest p maximize = true)
    {u : ℕ → PartialQuotient} (hu : Avoids u) (hp : ∀ j < 19, u j = stream p j)
    (hd : ∀ j, (u j).val ≤ 4) :
    if maximize then cf u ≤ cf (stream p) else cf (stream p) ≤ cf u := by
  have hc := stream_bound h
  simp only [pathTest, Bool.and_eq_true, decide_eq_true_eq] at h
  exact certifies p maximize h.1.1.1 h.1.1.2.1 h.1.1.2.2 h.2 hu hp hd hc

noncomputable section

theorem entryBounds_sound {e : Entry} (hl : pathTest e.left e.maximize = true)
    (hr : pathTest e.right e.maximize = true) : (entryBounds e).mem (valueAt e) := by
  have hL := CFPrefixBounds.value_sound (stream e.left) 72 terminal (by norm_num [terminal])
    (terminal_sound _ (fun j => stream_bound hl (72+j)))
  have hR := CFPrefixBounds.value_sound (stream e.right) 72 terminal (by norm_num [terminal])
    (terminal_sound _ (fun j => stream_bound hr (72+j)))
  unfold entryBounds valueAt cf
  exact QBounds.add_sound _ _ _ _ (QBounds.add_sound _ _ _ _ (QBounds.point_sound 3) hL) hR

theorem checks_of_mem {e : Entry} (h : e ∈ entries) :
    pathTest e.left e.maximize = true ∧ pathTest e.right e.maximize = true :=
  Bool.and_eq_true_iff.mp (List.all_eq_true.mp entryChecks e h)

theorem beta_in_entries : betaEntry ∈ entries := by
  exact List.mem_cons_of_mem _ (List.mem_cons_of_mem _ (List.mem_cons_of_mem _ List.mem_cons_self))

theorem alpha_in_entries : alphaEntry ∈ entries := List.mem_cons_self

-- Classify the maxima and minima using exact rational outward-rounded intervals.
-- For entries equal in their stem/cycle descriptions to beta, no numeric comparison is needed.
def samePath (p q : Path) : Bool := decide (p.stem = q.stem ∧ p.cycle = q.cycle)
def sameArms (e f : Entry) : Bool := samePath e.left f.left && samePath e.right f.right

theorem sameArms_value {e f : Entry} (h : sameArms e f = true) : valueAt e = valueAt f := by
  simp only [sameArms, samePath, Bool.and_eq_true, decide_eq_true_eq] at h
  obtain ⟨⟨hl,hlc⟩,⟨hr,hrc⟩⟩ := h
  have extPath (p q : Path) (hs : p.stem = q.stem) (hc : p.cycle = q.cycle) : p = q := by
    cases p
    cases q
    cases hs
    cases hc
    rfl
  have hl' := extPath e.left f.left hl hlc
  have hr' := extPath e.right f.right hr hrc
  simp [valueAt, hl', hr']

theorem classify_check :
    entries.all (fun e => if e.maximize then sameArms e alphaEntry
      else sameArms e betaEntry || decide ((entryBounds betaEntry).hi < (entryBounds e).lo)) = true := by
  decide +kernel

theorem classify {e : Entry} (h : e ∈ entries) :
    if e.maximize then valueAt e = alpha else beta ≤ valueAt e := by
  have he := List.all_eq_true.mp classify_check e h
  cases hh : e.maximize
  · simp only [hh, Bool.false_eq_true, ↓reduceIte, Bool.or_eq_true] at he
    rcases he with he | he
    · exact le_of_eq (sameArms_value he).symm
    · have hB := entryBounds_sound (checks_of_mem beta_in_entries).1 (checks_of_mem beta_in_entries).2
      have hE := entryBounds_sound (checks_of_mem h).1 (checks_of_mem h).2
      have hlt : ((entryBounds betaEntry).hi : ℝ) < (entryBounds e).lo := by
        exact_mod_cast of_decide_eq_true he
      exact hB.2.trans (hlt.le.trans hE.1)
  · exact sameArms_value (by simpa only [hh, ↓reduceIte] using he)

end
end Berstein.GapExclusion
