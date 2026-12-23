import SecondLex

namespace Berstein.SecondGuard
open HallRay.ContinuedFraction Berstein.GuardTree Berstein.GuardCases Berstein.OutwardGuard
open Berstein.PeriodicLabels Berstein.Pad20
set_option maxRecDepth 9000

theorem inward_no_33 : neverMotif inwardLabel [3,3] = true := by decide +kernel
theorem inward_no_23121 : neverMotif inwardLabel [2,3,1,2,1] = true := by decide +kernel

theorem sharp_from_first_disagreement (p : Profile) (a : Label) (s : ℕ → PartialQuotient)
    (ne : ∀ w ∈ p.bans, w ≠ [])
    (hp : 0 < a.per.length)
    (valid : greedyReceipt p a = true)
    (D : ∀ n, (s n).val ≤ 3)
    (init : pref s 24 = pref (digit a) 24)
    (N : ℕ)
    (mismatch : ∃ i < N, s i ≠ digit a i)
    (legal : ∀ i < N, 24 ≤ i → (∀ j < i, s j = digit a j) →
      Avoids p (trialWindow a i (s i).val)) :
    value 0 s ≤ val a := by
  have ex : ∃ i, s i ≠ digit a i := by obtain ⟨j,_,hj⟩ := mismatch; exact ⟨j,hj⟩
  let n := Nat.find ex
  have hn : s n ≠ digit a n := Nat.find_spec ex
  have hn18 : 24 ≤ n := le_of_not_gt (fun hd => hn (pre_agrees s (digit a) init n hd))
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
    (init : pref s 24 = pref (digit a) 24)
    (legal : ∀ i ≥ 24, (∀ j < i, s j = digit a j) →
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

theorem trial_eq_motif (a : Label) (s : ℕ → PartialQuotient) (n : ℕ) (hn : 21 ≤ n)
    (h : ∀ i < n, s i = digit a i) :
    trialWindow a n (s n).val = motif s (n-21) 22 := by
  unfold trialWindow motif
  have rr : List.range 22 = List.range 21 ++ [21] := List.range_succ
  rw [rr, List.map_append, List.map_singleton, show n-21+21 = n by omega]
  congr 1
  apply List.map_congr_left
  intro i hi
  have hil := List.mem_range.mp hi
  rw [h _ (by omega)]

theorem trial_forward (s : Int → PartialQuotient) (k : Int) (n : ℕ) (hn : 21 ≤ n) :
    motif (outwardRight s k) (n-21) 22 = window (fun z => (s z).val) (k+(n : Int)-20) 22 := by
  apply List.ext_getElem (by simp [motif])
  intro i hi hj
  simp only [motif,List.getElem_map,List.getElem_range,window,List.getElem_ofFn,outwardRight]
  congr 2
  omega

theorem trial_backward (s : Int → PartialQuotient) (k : Int) (n : ℕ) (hn : 21 ≤ n) :
    (motif (outwardLeft s k) (n-21) 22).reverse = window (fun z => (s z).val)
      (k-(n : Int)-1) 22 := by
  have len : (motif (outwardLeft s k) (n-21) 22).length = 22 := by simp [motif]
  apply List.ext_getElem (by simp [len])
  intro i hi hj
  have hi' : i < 22 := by simpa [len] using hi
  simp only [List.getElem_reverse,motif,List.getElem_map,List.getElem_range,window,
    List.getElem_ofFn,outwardLeft,List.length_map,List.length_range]
  congr 2
  omega

theorem double_reverse : reversed (reversed profile) = profile := rfl

#print axioms neverMotif_sound
#print axioms sharp_from_first_disagreement
#print axioms trial_forward
#print axioms trial_backward
end Berstein.SecondGuard
