import OutwardSharpTree

namespace Berstein.OutwardGuard
open HallRay.ContinuedFraction Berstein.GuardTree Berstein.GuardCases
open Berstein.PeriodicLabels
set_option maxRecDepth 9000
set_option maxHeartbeats 0

def favored (n d other : ℕ) : Bool :=
  if n % 2 = 0 then decide (d < other) else decide (other < d)

def trialWindow (a : Label) (n d : ℕ) : List Nat :=
  (List.range 13).map (fun i => (digit a (n-13+i)).val) ++ [d]

def checkGreedyAt (p : Profile) (a : Label) (n : ℕ) : Bool :=
  [1,2,3].all fun d =>
    !favored n d (digit a n).val || p.bans.any (fun b => b.isSuffixOf (trialWindow a n d))

def cutoff (a : Label) : ℕ := max 18 (a.pre.length+13)
def doubled (a : Label) : ℕ := 2*a.per.length

def greedyReceipt (p : Profile) (a : Label) : Bool :=
  (List.range (cutoff a + doubled a)).all fun n =>
    decide (n < 18) || checkGreedyAt p a n

theorem replay_greedy (p : Profile) (a : Label) (hlen : 0 < a.per.length)
    (h : greedyReceipt p a = true) :
    ∀ n ≥ 18, checkGreedyAt p a n = true := by
  have R (n : ℕ) (hn : 18 ≤ n) (hp : n < cutoff a + doubled a) :
      checkGreedyAt p a n = true := by
    have h' := List.all_eq_true.mp h n (List.mem_range.mpr hp)
    simpa [not_lt.mpr hn] using h'
  intro n hn
  by_cases hb : n < cutoff a + doubled a
  · exact R n hn hb
  have hbase : a.pre.length+13 ≤ cutoff a := le_max_right _ _
  have hcut : cutoff a ≤ n := by omega
  have hd : 0 < doubled a := by unfold doubled; omega
  have hdiv : a.per.length ∣ doubled a := ⟨2,by unfold doubled; omega⟩
  have htwo : 2 ∣ doubled a := ⟨a.per.length,rfl⟩
  let m := cutoff a + (n-cutoff a) % doubled a
  have hm₀ : cutoff a ≤ m := by dsimp [m]; omega
  have hm₁ : m < cutoff a + doubled a := by
    dsimp [m]
    exact Nat.add_lt_add_left (Nat.mod_lt _ hd) _
  have char (i : ℕ) :
      digit a (n-13+i) = digit a (m-13+i) := by
    have he := eventualDigit a (n-13+i) (cutoff a-13+i) (doubled a)
      (by omega) (by omega) hdiv
    rw [show n-13+i-(cutoff a-13+i) = n-cutoff a by omega] at he
    have eq : cutoff a-13+i + (n-cutoff a) % doubled a = m-13+i := by
      dsimp [m]
      omega
    exact he.trans (congrArg (digit a) eq)
  have head : digit a n = digit a m :=
    eventualDigit a n (cutoff a) (doubled a) (by omega) hcut hdiv
  have parity : n%2 = m%2 := by
    let b := cutoff a
    let z := n-cutoff a
    let w := z % doubled a
    have e : n = b+z := by dsimp [b,z]; omega
    have k : w%2 = z%2 := Nat.mod_mod_of_dvd _ htwo
    change n%2 = (b+w)%2
    calc
      n%2 = (b+z)%2 := congrArg (·%2) e
      _ = (b%2+z%2)%2 := Nat.add_mod b z 2
      _ = (b%2+w%2)%2 := by rw [k]
      _ = (b+w)%2 := (Nat.add_mod b w 2).symm
  have win (d : ℕ) : trialWindow a n d = trialWindow a m d := by
    unfold trialWindow
    congr 1
    apply List.map_congr_left
    intro i _
    rw [char i]
  have em : checkGreedyAt p a n = checkGreedyAt p a m := by
    unfold checkGreedyAt
    congr 1
    funext d
    rw [head,win]
    simp only [favored,parity]
  rw [em]
  exact R m ((le_max_left _ _).trans hm₀) hm₁

theorem favored_would_violate (p : Profile) (a : Label) (hlen : 0 < a.per.length)
    (h : greedyReceipt p a = true) (n d : ℕ) (hn : 18 ≤ n)
    (hd : d ∈ [1,2,3]) (hf : favored n d (digit a n).val = true) :
    ∃ b ∈ p.bans, b <:+ trialWindow a n d := by
  have H := List.all_eq_true.mp (replay_greedy p a hlen h n hn) d hd
  simp only [hf,Bool.not_true,Bool.false_or] at H
  obtain ⟨b,hb,hs⟩ := List.any_eq_true.mp H
  exact ⟨b,hb,List.isSuffixOf_iff_suffix.mp hs⟩

theorem smaller_left_greedy : greedyReceipt (reversed profile) smallerLabel = true := by decide +kernel
theorem larger_left_greedy : greedyReceipt (reversed profile) largerLabel = true := by decide +kernel
theorem common_right_greedy : greedyReceipt profile commonLabel = true := by decide +kernel

#print axioms favored_would_violate
#print axioms smaller_left_greedy
#print axioms larger_left_greedy
#print axioms common_right_greedy
end Berstein.OutwardGuard
