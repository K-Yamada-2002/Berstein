import GapTheorem

namespace Berstein.GapExclusion
open HallRay.ContinuedFraction GapWindows GapOrder GapFinite GapGreedy GapRecentering

def centerWord (e : Entry) : BiSequence
  | .ofNat 0 => ⟨3, by decide⟩
  | .ofNat (n+1) => stream e.right n
  | .negSucc n => stream e.left n

theorem centerWord_bound {e : Entry} (he : e ∈ entries) (j : ℤ) : (centerWord e j).val ≤ 4 := by
  have h := checks_of_mem he
  cases j with
  | ofNat n =>
    cases n with
    | zero => exact (by decide : (3 : ℕ) ≤ 4)
    | succ n => exact stream_bound h.2 n
  | negSucc n => exact stream_bound h.1 n

theorem centerWord_value (e : Entry) : localValue (centerWord e) 0 = valueAt e := by
  have hl : leftDigits (centerWord e) 0 = stream e.left := by
    funext n
    unfold leftDigits
    rw [show (0 : ℤ)-(n:ℤ)-1 = Int.negSucc n by omega]
    rfl
  have hr : rightDigits (centerWord e) 0 = stream e.right := by
    funext n
    unfold rightDigits
    rw [show (0 : ℤ)+(n:ℤ)+1 = Int.ofNat (n+1) by change (0:ℤ)+(n:ℤ)+1 = ((n+1:ℕ):ℤ); omega]
    rfl
  unfold localValue valueAt cf
  rw [hl,hr]
  rfl

def near (e : Entry) (i : ℤ) : Word := window (shift (centerWord e) i) 16

theorem near_sound {e : Entry} (he : e ∈ entries) (i : ℤ) :
    (bounds (near e i) 16).mem (localValue (centerWord e) i) := by
  have h := bounds_sound (fun j => centerWord_bound he (j+i))
    (window_matches (shift (centerWord e) i) 16) (i := 16) (by simp [window])
  change (bounds (near e i) 16).mem (localValue (shift (centerWord e) i) (-16+16)) at h
  rw [show (-16+16 : ℤ) = 0 by norm_num, local_shift, zero_add] at h
  exact h

theorem near_left_period (e : Entry) (n : ℕ) (hn : e.left.stem.length + 16 ≤ n) :
    near e (Int.negSucc (n + e.left.cycle.length)) = near e (Int.negSucc n) := by
  unfold near window
  apply List.map_congr_left
  intro j hj
  have hj' := List.mem_range.mp hj
  unfold shift
  rw [show (-((16 : ℕ) : ℤ) + (j : ℤ) + Int.negSucc (n+e.left.cycle.length))
      = Int.negSucc ((n+16-j)+e.left.cycle.length) by omega,
    show (-((16 : ℕ) : ℤ) + (j : ℤ) + Int.negSucc n) =
      Int.negSucc (n+16-j) by omega]
  exact stream_period e.left _ (by omega)

theorem near_right_period (e : Entry) (n : ℕ) (hn : e.right.stem.length + 16 ≤ n) :
    near e (Int.ofNat (n + e.right.cycle.length + 1)) = near e (Int.ofNat (n+1)) := by
  unfold near window
  apply List.map_congr_left
  intro j hj
  unfold shift
  rw [show (-((16 : ℕ) : ℤ) + (j : ℤ) + Int.ofNat (n+e.right.cycle.length+1))
      = Int.ofNat ((n+j-16)+e.right.cycle.length+1) by
        change (-16:ℤ) + (j:ℤ) + ((n+e.right.cycle.length+1:ℕ):ℤ) =
          ((n+j-16+e.right.cycle.length+1:ℕ):ℤ)
        omega,
    show (-((16 : ℕ) : ℤ) + (j : ℤ) + Int.ofNat (n+1)) =
      Int.ofNat (n+j-16+1) by
        change (-16:ℤ) + (j:ℤ) + ((n+1:ℕ):ℤ) = ((n+j-16+1:ℕ):ℤ)
        omega]
  exact stream_period e.right _ (by omega)

def dominatesCheck (e : Entry) : Bool :=
  (List.range (e.left.stem.length+16+e.left.cycle.length)).all (fun n =>
    decide ((bounds (near e (Int.negSucc n)) 16).hi < (entryBounds e).lo)) &&
  (List.range (e.right.stem.length+16+e.right.cycle.length)).all (fun n =>
    decide ((bounds (near e (Int.ofNat (n+1))) 16).hi < (entryBounds e).lo))

theorem dominatesCheck_endpoints : dominatesCheck alphaEntry = true ∧ dominatesCheck betaEntry = true := by
  decide +kernel

theorem near_left_lt {e : Entry} (hc : dominatesCheck e = true)
    (hp : 0 < e.left.cycle.length) (n : ℕ) :
    (bounds (near e (Int.negSucc n)) 16).hi < (entryBounds e).lo := by
  induction n using Nat.strong_induction_on with
  | h n ih =>
    by_cases hn : n < e.left.stem.length+16+e.left.cycle.length
    · exact of_decide_eq_true (List.all_eq_true.mp (Bool.and_eq_true_iff.mp hc).1
        n (List.mem_range.mpr hn))
    · let k := n-e.left.cycle.length
      have hk : k+e.left.cycle.length = n := by dsimp [k]; omega
      rw [← hk, near_left_period e k (by dsimp [k]; omega)]
      exact ih k (by dsimp [k]; omega)

theorem near_right_lt {e : Entry} (hc : dominatesCheck e = true)
    (hp : 0 < e.right.cycle.length) (n : ℕ) :
    (bounds (near e (Int.ofNat (n+1))) 16).hi < (entryBounds e).lo := by
  induction n using Nat.strong_induction_on with
  | h n ih =>
    by_cases hn : n < e.right.stem.length+16+e.right.cycle.length
    · exact of_decide_eq_true (List.all_eq_true.mp (Bool.and_eq_true_iff.mp hc).2
        n (List.mem_range.mpr hn))
    · let k := n-e.right.cycle.length
      have hk : k+e.right.cycle.length = n := by dsimp [k]; omega
      rw [← hk, near_right_period e k (by dsimp [k]; omega)]
      exact ih k (by dsimp [k]; omega)

theorem member_of_check {e : Entry} (he : e ∈ entries) (hc : dominatesCheck e = true) :
    valueAt e ∈ markovSpectrum := by
  have h := checks_of_mem he
  have ho := h
  simp only [pathTest, Bool.and_eq_true, decide_eq_true_eq] at h
  have hbound := entryBounds_sound ho.1 ho.2
  rw [← centerWord_value]
  apply mem_markovSpectrum_of_dominant
  intro i
  rw [centerWord_value]
  cases i with
  | negSucc n =>
    have hh : ((bounds (near e (Int.negSucc n)) 16).hi : ℝ) <
        (entryBounds e).lo := by exact_mod_cast near_left_lt hc h.1.1.1.1 n
    exact (near_sound he _).2.trans (hh.le.trans hbound.1)
  | ofNat n =>
    cases n with
    | zero => exact (centerWord_value e).le
    | succ n =>
      have hh : ((bounds (near e (Int.ofNat (n+1))) 16).hi : ℝ) <
          (entryBounds e).lo := by exact_mod_cast near_right_lt hc h.2.1.1.1 n
      exact (near_sound he _).2.trans (hh.le.trans hbound.1)

theorem alpha_member_markov : alpha ∈ markovSpectrum :=
  member_of_check alpha_in_entries dominatesCheck_endpoints.1

theorem beta_member_markov : beta ∈ markovSpectrum :=
  member_of_check beta_in_entries dominatesCheck_endpoints.2

/-- The canonical Perron Markov spectrum has an exact nonempty open gap with
both endpoint words attained; hence no strictly larger open interval is disjoint. -/
theorem maximal_markov_gap :
    alpha < beta ∧ alpha ∈ markovSpectrum ∧ beta ∈ markovSpectrum ∧
      Disjoint (Set.Ioo alpha beta) markovSpectrum :=
  ⟨gapOrder.2.1, alpha_member_markov, beta_member_markov, open_gap_markov⟩

#print axioms dominatesCheck_endpoints
#print axioms maximal_markov_gap
end Berstein.GapExclusion
