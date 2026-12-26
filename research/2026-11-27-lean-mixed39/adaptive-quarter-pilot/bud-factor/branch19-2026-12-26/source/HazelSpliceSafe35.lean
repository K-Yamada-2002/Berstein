import HazelSpliceGeometry35
import HazelMarkov35

/-! A 71-letter noncentral window cannot see both copied arms across
the 72-digit separator. It or its reversal is a subword of a safe
outward padded arm. This is why the directional period ban need not
be incorrectly imposed in both orientations. -/
namespace Berstein.RankSplice35
open HallRay.ContinuedFraction Berstein.GuardCases Berstein.GuardTree
open Berstein.Splice20 Berstein.Pad20
open Berstein.HazelGuard35

theorem short_seam {x y w : List Nat}
    (h : w <:+: x++Berstein.HazelPad35.sep3++y.reverse)
    (hlen : w.length≤71) :
    w <:+: x++Berstein.HazelPad35.sep3 ∨
      w.reverse <:+: y++Berstein.HazelPad35.sep3 := by
  obtain ⟨pre,suf,he⟩ := h
  have H : ((x++Berstein.HazelPad35.sep3++y.reverse).drop pre.length).take w.length = w := by
    rw [← he,List.append_assoc,List.drop_left,List.take_append_length]
  by_cases hleft : pre.length+w.length≤(x++Berstein.HazelPad35.sep3).length
  · left
    have hpre : pre.length≤(x++Berstein.HazelPad35.sep3).length := by omega
    have htake : w.length≤((x++Berstein.HazelPad35.sep3).drop pre.length).length := by
      rw [List.length_drop]
      omega
    rw [List.drop_append_of_le_length hpre,List.take_append_of_le_length htake] at H
    rw [← H]
    exact (List.take_prefix _ _).isInfix.trans (List.drop_suffix _ _).isInfix
  · right
    have hsep : Berstein.HazelPad35.sep3.length=72 := by simp [Berstein.HazelPad35.sep3]
    have Hlen : (x++Berstein.HazelPad35.sep3).length=x.length+72 := by simp [hsep]
    have hx : x.length≤pre.length := by omega
    rw [List.append_assoc,List.drop_append,List.drop_eq_nil_of_le hx,List.nil_append] at H
    have hw : w <:+: Berstein.HazelPad35.sep3++y.reverse := by
      rw [← H]
      exact (List.take_prefix _ _).isInfix.trans (List.drop_suffix _ _).isInfix
    simpa [List.reverse_append,Berstein.HazelPad35.sep3] using hw.reverse

theorem extended_avoids_infix {w v : List Nat}
    (hw : Avoids Berstein.HazelPad35.profile w) (hv : v <:+: w) :
    Avoids Berstein.HazelPad35.profile v := by
  apply (avoids_iff_infix _ _ Berstein.HazelPad35.ne).2
  intro b hb H
  exact (avoids_iff_infix _ _ Berstein.HazelPad35.ne).1 hw b hb (H.trans hv)

theorem legal_away_oriented (u v : Nat → PartialQuotient) (n : Nat)
    (hn : 71 ≤ n) (hm : ¬ ∃ k, n ≤ mark k + 35 ∧ mark k ≤ n+35)
    (hu : ∀ k, Avoids Berstein.HazelPad35.profile (natPrefix u k))
    (hv : ∀ k, Avoids Berstein.HazelPad35.profile (natPrefix v k)) :
    let w := (natPrefix (backward (spliceDigits (scheme:=padding) u v) n) 35).reverse ++
      (spliceDigits (scheme:=padding) u v n).val :: natPrefix (forward (spliceDigits (scheme:=padding) u v) n) 35
    Avoids Berstein.HazelPad35.profile w ∨ Avoids Berstein.HazelPad35.profile w.reverse := by
  dsimp only
  rw [chronological_window _ _ (by omega)]
  obtain ⟨k,hl,hr⟩ := find_between n hn hm
  have H := chronological_infix (scheme:=padding) u v n k hl hr
  rw [between_map] at H
  let A := natPrefix v (radius k)
  let B := natPrefix u (radius (k+1))
  let X := A++[Berstein.HazelPad35.pad A]
  let Y := B++[Berstein.HazelPad35.pad B]
  have H' : chronological (spliceDigits (scheme:=padding) u v) (n-35) 71 <:+:
      X++Berstein.HazelPad35.sep3++Y.reverse := by
    simpa [A,B,X,Y,seam,padding,Berstein.HazelPad35.sep3,List.reverse_append,List.append_assoc] using H
  have hwlen : (chronological (spliceDigits (scheme:=padding) u v) (n-35) 71).length≤71 := by simp [chronological]
  rcases short_seam H' hwlen with hw|hw
  · exact Or.inl (extended_avoids_infix (Berstein.HazelPad35.one_side A (hv _)) (by simpa [X,List.append_assoc] using hw))
  · exact Or.inr (extended_avoids_infix (Berstein.HazelPad35.one_side B (hu _)) (by simpa [Y,List.append_assoc] using hw))

theorem extended_impossible_bulk_false (l r : Word)
    (h : Avoids Berstein.HazelPad35.profile (wordOf l r)) :
    impossible35 rightProfile none l r = false := by
  exact (noBan_iff _ _).2 h

theorem wordOf_reverse (l r : Word) : (wordOf l r).reverse = wordOf r l := by
  simp [wordOf,List.reverse_append,List.map_reverse,List.append_assoc]

/-- Bulk replay for either orientation of the actual observed window.
The totalized backward stream is used only in its finite prefix. -/
theorem bulk_height_oriented {m : Manifest} (hguard : allGuards m = true)
    (s : Nat → PartialQuotient) (n : Nat) (hs : ∀ i, (s i).val≤3)
    (_h3 : (s n).val=3)
    (h : let w := wordOf (pref (backward s n) 35) (pref (forward s n) 35)
      Avoids Berstein.HazelPad35.profile w ∨ Avoids Berstein.HazelPad35.profile w.reverse) :
    (3:ℝ)+value 0 (backward s n)+value 0 (forward s n) ≤ (cap:ℝ) := by
  have hrec : replay35 rightProfile none m.bulk = true := by
    simp only [allGuards,Bool.and_eq_true] at hguard
    exact hguard.1.1.2
  rcases h with h|h
  · apply replay35_sound rightProfile none m.bulk hrec _ _ (fun _ => hs _) (fun _ => hs _)
    intro i hi j hj
    exact extended_impossible_bulk_false _ _
      (extended_avoids_infix h (wordOf_prefix_infix (backward s n) (forward s n) i j 35 hi hj))
  · have H : (3:ℝ)+value 0 (forward s n)+value 0 (backward s n) ≤ (cap:ℝ) := by
      apply replay35_sound rightProfile none m.bulk hrec _ _ (fun _ => hs _) (fun _ => hs _)
      intro i hi j hj
      apply extended_impossible_bulk_false
      have H := (wordOf_prefix_infix (backward s n) (forward s n) j i 35 hj hi).reverse
      rw [wordOf_reverse] at H
      exact extended_avoids_infix h H
    linarith

#print axioms short_seam
#print axioms legal_away_oriented
#print axioms bulk_height_oriented
end Berstein.RankSplice35
