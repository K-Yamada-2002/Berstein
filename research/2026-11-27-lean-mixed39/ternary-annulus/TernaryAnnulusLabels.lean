import TernaryAnnulusContext

namespace Berstein.TernaryAnnulus.Bands
open HallRay.ContinuedFraction Berstein.PeriodicLabels

def lastFour (u : Nat → PartialQuotient) (n : Nat) : List Nat :=
  [(u n).val,(u (n+1)).val,(u (n+2)).val,(u (n+3)).val]

theorem observe_window (q n : Nat) (u : Nat → PartialQuotient) :
    observe q u (n+4) = runContext 0 (lastFour u n) := by
  have eq : observe q u (n+4) = runContext (observe q u n) (lastFour u n) := by
    change push (push (push (push (observe q u n) (u n).val) (u (n+1)).val)
      (u (n+2)).val) (u (n+3)).val = _
    rfl
  rw [eq]
  apply same_context_after_long_suffix
  rfl

def chooseOK (a : Label) (q : Nat) (upper : Bool) (n : Nat) : Bool :=
  decide (digit a n = pick (observe q (digit a) n) (wantLarge upper n))

def cycleEnd (a : Label) : Nat := a.pre.length+4+2*a.per.length

def greedyLabelOK (a : Label) (q : Nat) (upper : Bool) : Bool :=
  decide (0 < a.per.length) && (List.range (cycleEnd a)).all (chooseOK a q upper)

theorem greedyLabel_all {a : Label} {q : Nat} {upper : Bool}
    (ok : greedyLabelOK a q upper = true) (n : Nat) : chooseOK a q upper n = true := by
  obtain ⟨p,hs⟩ := Bool.and_eq_true_iff.mp ok
  have plen : 0 < a.per.length := of_decide_eq_true p
  have F (k : Nat) (hk : k < cycleEnd a) : chooseOK a q upper k = true :=
    List.all_eq_true.mp hs k (List.mem_range.mpr hk)
  by_cases small : n < cycleEnd a
  · exact F n small
  let b := a.pre.length+4
  let P := 2*a.per.length
  have B : b ≤ n := by unfold b; unfold cycleEnd at small; omega
  have D₁ : a.per.length ∣ P := ⟨2,by unfold P; omega⟩
  have D₂ : 2 ∣ P := ⟨a.per.length,rfl⟩
  have PP : 0 < P := by unfold P; omega
  let m := b+(n-b)%P
  have BM : b ≤ m := by unfold m; omega
  have smallm : m < cycleEnd a := by
    have h := Nat.mod_lt (n-b) PP
    change b+(n-b)%P < b+P
    omega
  have d (j : Nat) : digit a (n-4+j) = digit a (m-4+j) := by
    have npre : a.pre.length ≤ n-4+j := by unfold b at B; omega
    have mpre : a.pre.length ≤ m-4+j := by unfold b at BM; omega
    rw [eventualDigit a _ _ P le_rfl npre D₁,eventualDigit a _ _ P le_rfl mpre D₁]
    have nt : n-4+j-a.pre.length = n-b+j := by unfold b; omega
    have mt : m-4+j-a.pre.length = (n-b)%P+j := by unfold m b; omega
    rw [nt,mt,Nat.add_mod (n-b) j,Nat.add_mod ((n-b)%P) j,Nat.mod_mod]
  have hobs : observe q (digit a) n = observe q (digit a) m := by
    conv_lhs => rw [show n=(n-4)+4 by unfold b at B; omega]
    conv_rhs => rw [show m=(m-4)+4 by unfold b at BM; omega]
    rw [observe_window,observe_window]
    simp [lastFour,d,show digit a (n-4) = digit a (m-4) by simpa using d 0]
  have hdig : digit a n = digit a m := by
    simpa [show n-4+4=n by unfold b at B; omega,show m-4+4=m by unfold b at BM; omega] using d 4
  have parity : n%2 = m%2 := by
    have h := Nat.mod_mod_of_dvd (n-b) D₂
    change n%2=(b+(n-b)%P)%2
    rw [Nat.add_mod b ((n-b)%P) 2,h,←Nat.add_mod,show b+(n-b)=n by omega]
  unfold chooseOK
  rw [hobs,hdig]
  have en : wantLarge upper n = wantLarge upper m := by simp [wantLarge,parity]
  rw [en]
  exact F m smallm

theorem greedyLabel_sound {a : Label} {q : Nat} {upper : Bool}
    (ok : greedyLabelOK a q upper = true) : digit a = greedyTail q upper := by
  have same (n : Nat) : observe q (digit a) n = greedyState q upper n := by
    induction n with
    | zero => rfl
    | succ n ih =>
      have m := of_decide_eq_true (greedyLabel_all ok n)
      change digit a n = pick (observe q (digit a) n) (wantLarge upper n) at m
      simp [observe,greedyState,ih,m]
  funext n
  have m := of_decide_eq_true (greedyLabel_all ok n)
  change digit a n = pick (observe q (digit a) n) (wantLarge upper n) at m
  simpa [greedyTail,same n] using m

#print axioms greedyLabel_sound
end Berstein.TernaryAnnulus.Bands
