import AdaptiveConcreteRow

namespace Berstein.AdaptiveQuarter
open HallRay.ContinuedFraction
set_option maxRecDepth 50000
set_option maxHeartbeats 12000000

def PeriodDigits.prepend (w : List ℕ) (p : PeriodDigits) : PeriodDigits :=
  ⟨w ++ p.pre, p.period⟩

theorem periodicNat_prepend_lt {w : List ℕ} {p : PeriodDigits} {i : ℕ} (hi : i < w.length) :
    periodicNat (p.prepend w) i = w[i] := by
  simp [periodicNat, PeriodDigits.prepend, List.getElem?_append_left hi,
    List.getElem?_eq_getElem hi]

theorem periodicNat_prepend_shift (w : List ℕ) (p : PeriodDigits) (j : ℕ) :
    periodicNat (p.prepend w) (w.length+j) = periodicNat p j := by
  unfold periodicNat PeriodDigits.prepend
  rw [List.getElem?_append_right (by omega)]
  simp [List.length_append, Nat.add_sub_add_left]

theorem ternaryDigit_val_of {d : ℕ} (h : 1 ≤ d ∧ d ≤ 3) : (ternaryDigit d).val = d := by
  simp [ternaryDigit, h]

theorem periodValue_prepend {w : List ℕ} (hw : ∀ d ∈ w, 1 ≤ d ∧ d ≤ 3) (p : PeriodDigits) :
    periodValue (p.prepend w) = prefixValue w (periodValue p) := by
  unfold periodValue
  rw [value_nat_prefix (periodStream (p.prepend w)) w.length]
  have hh : (List.range w.length).map (fun i => (periodStream (p.prepend w) i).val) = w := by
    apply List.ext_getElem
    · simp
    · intro i _ hi
      rw [List.getElem_map, List.getElem_range]
      unfold periodStream
      rw [periodicNat_prepend_lt hi]
      exact ternaryDigit_val_of (hw _ (List.getElem_mem hi))
  rw [hh]
  apply congrArg (fun u => prefixValue w (value 0 u))
  funext i
  unfold periodStream
  rw [periodicNat_prepend_shift]

theorem periodStream_repeat (p : PeriodDigits) {n : ℕ} (hn : p.pre.length ≤ n) (k : ℕ) :
    periodStream p (n + p.period.length * k) = periodStream p n := by
  unfold periodStream periodicNat
  rw [List.getElem?_eq_none hn, List.getElem?_eq_none (by omega)]
  rw [show n + p.period.length * k - p.pre.length =
      (n - p.pre.length) + p.period.length * k by omega, Nat.add_mul_mod_self_left]

def commonStart (p q : PeriodDigits) := max p.pre.length q.pre.length
def commonLen (p q : PeriodDigits) := p.period.length * q.period.length

def sameStreamCheck (p q : PeriodDigits) : Bool :=
  decide (0 < commonLen p q) &&
    (List.range (commonStart p q + commonLen p q)).all
      (fun i => decide ((periodStream p i).val = (periodStream q i).val))

theorem sameStreamCheck_sound {p q : PeriodDigits} (hc : sameStreamCheck p q = true) :
    periodStream p = periodStream q := by
  obtain ⟨hm, hz⟩ := Bool.and_eq_true_iff.mp hc
  have hm : 0 < commonLen p q := of_decide_eq_true hm
  have hz (i : ℕ) (hi : i < commonStart p q + commonLen p q) :
      periodStream p i = periodStream q i :=
    Subtype.ext (of_decide_eq_true ((List.all_eq_true.mp hz) i (List.mem_range.mpr hi)))
  funext i
  by_cases hi : i < commonStart p q + commonLen p q
  · exact hz i hi
  let b := commonStart p q
  let m := commonLen p q
  let j := b + (i-b) % m
  let k := (i-b) / m
  have hj : j < b + m := Nat.add_lt_add_left (Nat.mod_lt _ hm) _
  have e : i = j+m*k := by
    dsimp [j,k]
    rw [Nat.add_assoc, Nat.mod_add_div]
    omega
  rw [e]
  change periodStream p (j + (p.period.length*q.period.length)*k) =
    periodStream q (j + (p.period.length*q.period.length)*k)
  have hP : p.pre.length ≤ j := by dsimp [j,b,commonStart]; omega
  have hQ : q.pre.length ≤ j := by dsimp [j,b,commonStart]; omega
  have ep : periodStream p (j + (p.period.length*q.period.length)*k) = periodStream p j := by
    rw [mul_assoc, periodStream_repeat p hP]
  have eq : periodStream q (j + (p.period.length*q.period.length)*k) = periodStream q j := by
    rw [mul_comm p.period.length q.period.length, mul_assoc, periodStream_repeat q hQ]
  rw [ep, eq]
  exact hz j hj

def anchorCheck (i : ℕ) : Bool :=
  match moveDigits i, derivMove i, tailDigits (sampleMoves i).1 with
  | some w, some m, some p =>
    w.all (fun d => decide (1 ≤ d ∧ d ≤ 3)) &&
      sameStreamCheck (m.child.prepend w) p
  | _, _, _ => false

theorem usedAnchors_checked :
    samples.all (fun p => p.hops.all (fun h => anchorCheck h.lm && anchorCheck h.rm)) = true := by
  decide +kernel

theorem anchorCheck_sound {i : ℕ} (h : anchorCheck i = true) :
    ∃ w m, moveDigits i = some w ∧ derivMove i = some m ∧
      physicalTail (sampleMoves i).1 = prefixValue w (physicalChild i) := by
  cases hw : moveDigits i with
  | none => simp [anchorCheck, hw] at h
  | some w =>
    cases hm : derivMove i with
    | none => simp [anchorCheck, hw, hm] at h
    | some m =>
      cases hp : tailDigits (sampleMoves i).1 with
      | none => simp [anchorCheck, hw, hm, hp] at h
      | some p =>
        simp only [anchorCheck, hw, hm, hp] at h
        obtain ⟨hword, he⟩ := Bool.and_eq_true_iff.mp h
        refine ⟨w,m,rfl,rfl,?_⟩
        have eq := sameStreamCheck_sound he
        have hd := periodValue_prepend (w := w)
          (fun d hd => of_decide_eq_true ((List.all_eq_true.mp hword) d hd)) m.child
        simpa only [physicalTail, physicalChild, hp, hm, periodValue, eq] using hd

theorem wrong_anchor_phase_reject :
    sameStreamCheck ⟨[1], [1,3,1,2,1,3,1,1,1,1]⟩
      ⟨[], [1,3,1,2,1,3,1,1,1,1]⟩ = false := by decide +kernel

#print axioms sameStreamCheck_sound
#print axioms usedAnchors_checked
#print axioms anchorCheck_sound
#print axioms wrong_anchor_phase_reject
end Berstein.AdaptiveQuarter
