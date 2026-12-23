import OutwardSharpLex

namespace Berstein.OutwardGuard
open HallRay.ContinuedFraction Berstein.GuardTree Berstein.GuardCases
open Berstein.PeriodicLabels Berstein.Pad20
set_option maxRecDepth 9000

def motif (u : ℕ → PartialQuotient) (n k : ℕ) : List Nat :=
  (List.range k).map (fun i => (u (n+i)).val)

def neverMotif (a : Label) (w : List Nat) : Bool :=
  (List.range (a.pre.length+a.per.length)).all fun n =>
    motif (digit a) n w.length != w

theorem neverMotif_sound (a : Label) (w : List Nat) (hp : 0 < a.per.length)
    (h : neverMotif a w = true) (n : ℕ) :
    motif (digit a) n w.length ≠ w := by
  have R (m : ℕ) (hm : m < a.pre.length+a.per.length) :
      motif (digit a) m w.length ≠ w := by
    exact bne_iff_ne.mp (List.all_eq_true.mp h m (List.mem_range.mpr hm))
  by_cases hn : n < a.pre.length+a.per.length
  · exact R n hn
  have hbase : a.pre.length ≤ n := by omega
  let m := a.pre.length + (n-a.pre.length)%a.per.length
  have hm : m < a.pre.length+a.per.length := Nat.add_lt_add_left (Nat.mod_lt _ hp) _
  have eq : motif (digit a) n w.length = motif (digit a) m w.length := by
    apply List.map_congr_left
    intro i _
    have e := eventualDigit a (n+i) (a.pre.length+i) a.per.length (by omega) (by omega)
      (Nat.dvd_refl _)
    rw [show n+i-(a.pre.length+i) = n-a.pre.length by omega] at e
    rw [show a.pre.length+i+(n-a.pre.length)%a.per.length = m+i by dsimp [m]; omega] at e
    rw [e]
  rw [eq]
  exact R m hm

theorem smaller_no_33 : neverMotif smallerLabel [3,3] = true := by decide +kernel
theorem larger_no_33 : neverMotif largerLabel [3,3] = true := by decide +kernel
theorem common_no_33 : neverMotif commonLabel [3,3] = true := by decide +kernel
theorem smaller_no_23121 : neverMotif smallerLabel [2,3,1,2,1] = true := by decide +kernel
theorem larger_no_23121 : neverMotif largerLabel [2,3,1,2,1] = true := by decide +kernel
theorem common_no_23121 : neverMotif commonLabel [2,3,1,2,1] = true := by decide +kernel

theorem pre_agrees (s u : ℕ → PartialQuotient) {N : ℕ}
    (h : pref s N = pref u N) :
    ∀ i < N, s i = u i := by
  intro i hi
  have e := congrArg (fun w : Word => w[i]?) h
  simpa [pref, List.getElem?_range hi] using e

theorem sharp_from_first_disagreement (p : Profile) (a : Label) (s : ℕ → PartialQuotient)
    (ne : ∀ w ∈ p.bans, w ≠ [])
    (hp : 0 < a.per.length)
    (valid : greedyReceipt p a = true)
    (D : ∀ n, (s n).val ≤ 3)
    (init : pref s 18 = pref (digit a) 18)
    (N : ℕ)
    (mismatch : ∃ i < N, s i ≠ digit a i)
    (legal : ∀ i < N, 18 ≤ i → (∀ j < i, s j = digit a j) →
      Avoids p (trialWindow a i (s i).val)) :
    value 0 s ≤ val a := by
  have ex : ∃ i, s i ≠ digit a i := by obtain ⟨j,_,hj⟩ := mismatch; exact ⟨j,hj⟩
  let n := Nat.find ex
  have hn : s n ≠ digit a n := Nat.find_spec ex
  have hn18 : 18 ≤ n := le_of_not_gt (fun hd => hn (pre_agrees s (digit a) init n hd))
  have hnN : n < N := by
    obtain ⟨j,hj,hej⟩ := mismatch
    exact (Nat.find_min' ex hej).trans_lt hj
  have h : ∀ i < n, s i = digit a i := fun i hi => not_not.mp (Nat.find_min ex hi)
  exact greedy_bound_of_legal_difference _ a s ne hp valid n hn18 (D n) h hn (legal n hnN hn18 h)

theorem sharp_from_always (p : Profile) (a : Label) (s : ℕ → PartialQuotient)
    (ne : ∀ w ∈ p.bans, w ≠ [])
    (hp : 0 < a.per.length)
    (valid : greedyReceipt p a = true)
    (D : ∀ n, (s n).val ≤ 3)
    (init : pref s 18 = pref (digit a) 18)
    (legal : ∀ i ≥ 18, (∀ j < i, s j = digit a j) →
      Avoids p (trialWindow a i (s i).val)) :
    value 0 s ≤ val a := by
  by_cases H : s = digit a
  · rw [H]
    exact le_rfl
  · have e : ∃ n, s n ≠ digit a n := by
      by_contra! e
      exact H (funext e)
    obtain ⟨n,h⟩ := e
    exact sharp_from_first_disagreement p a s ne hp valid D init (n+1)
      ⟨n,by omega,h⟩ (fun i _ hi => legal i hi)

theorem trial_eq_motif (a : Label) (s : ℕ → PartialQuotient) (n : ℕ) (hn : 13 ≤ n)
    (h : ∀ i < n, s i = digit a i) :
    trialWindow a n (s n).val = motif s (n-13) 14 := by
  unfold trialWindow motif
  have rr : List.range 14 = List.range 13 ++ [13] := List.range_succ
  rw [rr, List.map_append, List.map_singleton, show n-13+13 = n by omega]
  congr 1
  apply List.map_congr_left
  intro i hi
  have hil := List.mem_range.mp hi
  rw [h _ (by omega)]

theorem trial_forward (s : Int → PartialQuotient) (k : Int) (n : ℕ) (hn : 13 ≤ n) :
    motif (outwardRight s k) (n-13) 14 = window (fun z => (s z).val) (k+(n : Int)-12) 14 := by
  apply List.ext_getElem (by simp [motif])
  intro i hi hj
  simp only [motif,List.getElem_map,List.getElem_range,window,List.getElem_ofFn,outwardRight]
  congr 2
  omega

theorem trial_backward (s : Int → PartialQuotient) (k : Int) (n : ℕ) (hn : 13 ≤ n) :
    (motif (outwardLeft s k) (n-13) 14).reverse = window (fun z => (s z).val)
      (k-(n : Int)-1) 14 := by
  have len : (motif (outwardLeft s k) (n-13) 14).length = 14 := by simp [motif]
  apply List.ext_getElem (by simp [len])
  intro i hi hj
  have hi' : i < 14 := by simpa [len] using hi
  simp only [List.getElem_reverse,motif,List.getElem_map,List.getElem_range,window,
    List.getElem_ofFn,outwardLeft,List.length_map,List.length_range]
  congr 2
  omega

theorem double_reverse : reversed (reversed profile) = profile := rfl

#print axioms neverMotif_sound
#print axioms sharp_from_first_disagreement
#print axioms trial_forward
#print axioms trial_backward
end Berstein.OutwardGuard
