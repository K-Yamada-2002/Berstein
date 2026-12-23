import GapWindows
import GapRecentering

namespace Berstein.GapFinite
open HallRay.ContinuedFraction GapWindows

def alphabet : Word := [⟨1, by decide⟩, ⟨2, by decide⟩, ⟨3, by decide⟩, ⟨4, by decide⟩]

theorem mem_alphabet (d : PartialQuotient) (h : d.val ≤ 4) : d ∈ alphabet := by
  have hp := d.property
  simp only [alphabet, List.mem_cons, List.not_mem_nil, or_false]
  rcases (show d.val = 1 ∨ d.val = 2 ∨ d.val = 3 ∨ d.val = 4 by omega) with
    h | h | h | h
  · exact Or.inl (Subtype.ext h)
  · exact Or.inr (Or.inl (Subtype.ext h))
  · exact Or.inr (Or.inr (Or.inl (Subtype.ext h)))
  · exact Or.inr (Or.inr (Or.inr (Subtype.ext h)))

def extend (ws : List Word) (r : ℕ) : List Word :=
  (ws.flatMap fun w => alphabet.flatMap fun a => alphabet.map fun b => a :: (w ++ [b]))
    |>.filter (fun w => survive w r)

def roots : ℕ → List Word
  | 0 => [[⟨3, by decide⟩], [⟨4, by decide⟩]]
  | r+1 => extend (roots r) (r+1)

def window (A : BiSequence) (r : ℕ) : Word :=
  (List.range (2*r+1)).map fun (j : ℕ) => A (-(r : ℤ) + (j : ℤ))

theorem window_matches (A : BiSequence) (r : ℕ) :
    Matches A (-(r : ℤ)) (window A r) := by
  intro i hi
  simp [window]

theorem window_succ (A : BiSequence) (r : ℕ) : window A (r+1) =
    A (-(r : ℤ)-1) :: (window A r ++ [A ((r : ℤ)+1)]) := by
  apply List.ext_getElem (by simp [window]; omega)
  intro i h1 h2
  cases i with
  | zero => simp [window]; congr 1; omega
  | succ i =>
    simp only [window, List.getElem_map, List.getElem_range, List.getElem_cons_succ]
    by_cases h : i < 2*r+1
    · rw [List.getElem_append_left (by simpa using h)]
      simp only [List.getElem_map, List.getElem_range]
      push_cast
      congr 1
      omega
    · rw [List.getElem_append_right (by simpa using Nat.le_of_not_gt h)]
      simp only [List.length_map, List.length_range]
      have hi : i = 2*r+1 := by simp [window] at h2; omega
      subst i
      simp only [Nat.sub_self, List.getElem_cons_zero]
      push_cast
      congr 1
      omega

theorem window_mem_roots {A : BiSequence} (ha : ∀ n, (A n).val ≤ 4)
    (hc : ∀ n, localValue A n ≤ localValue A 0) (ht : band.mem (localValue A 0))
    (r : ℕ) : window A r ∈ roots r := by
  induction r with
  | zero =>
    have h₁ := localValue_le_digit_add_two A 0
    have h₂ : (4 : ℝ) < localValue A 0 := lt_of_lt_of_le (by norm_num [band]) ht.1
    have h₃ : 3 ≤ (A 0).val := by
      by_contra! h
      have hh : ((A 0).val : ℝ) ≤ 2 := by exact_mod_cast (show (A 0).val ≤ 2 by omega)
      linarith
    simp only [window, roots, show 2*0+1 = 1 by decide, List.range_one, List.map_cons,
      List.map_nil, Nat.cast_zero, neg_zero, zero_add, List.mem_cons, List.not_mem_nil,
      or_false, List.cons.injEq, and_true]
    rcases (show (A 0).val = 3 ∨ (A 0).val = 4 by have := ha 0; omega) with h|h
    · exact Or.inl (Subtype.ext h)
    · exact Or.inr (Subtype.ext h)
  | succ r ih =>
    have he : -((r+1 : ℕ) : ℤ) + ((r+1 : ℕ) : ℤ) = 0 := by omega
    have pass := survive_sound ha (window_matches A (r+1))
      (i := r+1) (by simp [window]) (by rwa [he]) (by rwa [he])
    change window A (r+1) ∈ extend (roots r) (r+1)
    rw [extend, List.mem_filter]
    refine ⟨?_, pass⟩
    rw [window_succ]
    apply List.mem_flatMap.mpr
    refine ⟨window A r, ih, List.mem_flatMap.mpr ?_⟩
    refine ⟨A (-(r : ℤ)-1), mem_alphabet _ (ha _), List.mem_map.mpr ?_⟩
    exact ⟨A ((r : ℤ)+1), mem_alphabet _ (ha _), rfl⟩

def parse (s : String) : Word :=
  s.toList.filterMap fun c =>
    let n := c.toNat - '0'.toNat
    if h : 0 < n then some ⟨n,h⟩ else none

def bans : List Word := [
  "14","24","41","42","343","23443","23444","31313","33443","33444",
  "34432","34433","34434","43443","43444","44432","44433","44434",
  "213131213","312131312","31212131312121","12121313121213",
  "21213131212131","13121213131212"].map parse

theorem bans_checked : bans.all rejects = true := by decide +kernel

theorem ban_absent {A : BiSequence} (ha : ∀ j, (A j).val ≤ 4)
    (hu : ∀ j, localValue A j ≤ (band.hi : ℝ)) {w : Word} (hw : w ∈ bans)
    (start : ℤ) : ¬ Matches A start w := by
  intro hm
  obtain ⟨i, hi⟩ := rejects_sound ha hm ((List.all_eq_true.mp bans_checked) _ hw)
  exact (not_lt_of_ge (hu i)) hi

#print axioms bans_checked
#print axioms ban_absent
#print axioms window_mem_roots

def oriented : List Word := [
  ("1212133213121313111", "1312123313121313111"),
  ("1212133213134443111", "1312123313123131213"),
  ("1212133213134443112", "1312123313123131213"),
  ("1212133213134443113", "1312123313123131213"),
  ("1212133213134443121", "1312123313123131213"),
  ("1212133213134443122", "1312123313123131213"),
  ("1212133213134443123", "1312123313123131213"),
  ("1212133213134443131", "1312123313123131213"),
  ("1212133213134443132", "1312123313123131213"),
  ("1212133213134443133", "1312123313123131213"),
  ("1212133213134443134", "1312123313123131213")
].map (fun (l,r) => (parse l).reverse ++ parse "3" ++ parse r)

def symmetricRoots : List Word := oriented ++ oriented.map List.reverse

set_option maxRecDepth 50000 in
set_option maxHeartbeats 8000000 in
theorem roots_checked :
    (roots 19).length = 22 ∧
    (roots 19).all (fun w => decide (w ∈ symmetricRoots)) = true ∧
    symmetricRoots.all (fun w => decide (w ∈ roots 19)) = true := by
  decide +kernel

/-- The exact finite screen applies to the actual spectrum, not only to
sequences already supplied with an attained maximum. -/
theorem spectral_windows {t : ℝ} (ht : t ∈ markovSpectrum) (hb : band.mem t) :
    ∃ A : BiSequence, (∀ j, (A j).val ≤ 4) ∧
      (∀ j, localValue A j ≤ t) ∧ localValue A 0 = t ∧
      window A 19 ∈ symmetricRoots ∧
      ∀ w ∈ bans, ∀ s, ¬ Matches A s w := by
  have ht5 : t < (4 : ℝ) + 1 :=
    lt_of_le_of_lt hb.2 (by norm_num [band])
  obtain ⟨A, hA, hc, h0⟩ := GapRecentering.centered_of_mem ht ht5
  have hr := window_mem_roots hA (fun j => by rw [h0]; exact hc j)
    (by rwa [h0]) 19
  refine ⟨A,hA,hc,h0,?_,?_⟩
  · exact of_decide_eq_true (List.all_eq_true.mp roots_checked.2.1 _ hr)
  · intro w hw start
    exact ban_absent hA (fun j => (hc j).trans hb.2) hw start

#print axioms roots_checked
#print axioms spectral_windows
end Berstein.GapFinite
