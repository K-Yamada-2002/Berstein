import TernaryAnnulusSeeds

namespace Berstein.TernaryAnnulus.Bands
open HallRay.ContinuedFraction Berstein.GuardTree

def runContext (q : Nat) (w : List Nat) : Nat := w.foldl push q

theorem observe_succ (q n : Nat) (u : Nat → PartialQuotient) :
    observe q u (n+1) = observe (push q (u 0).val) (fun i => u (i+1)) n := by
  induction n with
  | zero => rfl
  | succ n ih =>
    change push (observe q u (n+1)) (u (n+1)).val =
      push (observe (push q (u 0).val) (fun i => u (i+1)) n) (u (n+1)).val
    rw [ih]

theorem push_congr64 {q r : Nat} (eq : q%64=r%64) (d : Nat) : push q d = push r d := by
  unfold push
  omega

theorem push_three_mod64 (q r a b c : Nat) :
    push (push (push q a) b) c %64 = push (push (push r a) b) c %64 := by
  unfold push
  omega

theorem safe_after_33x (q d : Nat) (hq : 61 ≤ q%64) (hd : 1 ≤ d ∧ d ≤ 3) :
    safe q d = true := by
  unfold safe
  simp only [Bool.or_eq_false_iff,Bool.not_eq_true',beq_eq_false_iff_ne]
  omega

theorem legal_of_equiv_first {q r : Nat} (hp : q%64 = r%64)
    (hs : ∀ d, 1 ≤ d → d ≤ 3 → safe q d = safe r d)
    (u : Nat → PartialQuotient) : legalFrom q u ↔ legalFrom r u := by
  have hobs : ∀ n, observe q u (n+1) = observe r u (n+1) := by
    intro n
    simp only [observe_succ,push_congr64 hp]
  constructor <;> rintro ⟨tern,s⟩ <;> refine ⟨tern,?_⟩
  · intro n
    cases n with
    | zero => simpa [observe, ← hs _ (u 0).property (tern 0)] using s 0
    | succ n => simpa [← hobs n] using s (n+1)
  · intro n
    cases n with
    | zero => simpa [observe, hs _ (u 0).property (tern 0)] using s 0
    | succ n => simpa [hobs n] using s (n+1)

/-- Any common suffix of length at least four gives exactly the same
state, regardless of the digits inserted before it. -/
theorem same_context_after_long_suffix (q r : Nat) (w : List Nat)
    (hlen : 4 ≤ w.length) : runContext q w = runContext r w := by
  rcases w with _ | ⟨a,w⟩ <;> try simp at hlen
  rcases w with _ | ⟨b,w⟩ <;> try simp at hlen
  rcases w with _ | ⟨c,w⟩ <;> try simp at hlen
  rcases w with _ | ⟨d,w⟩ <;> try simp at hlen
  simp only [runContext,List.foldl_cons]
  rw [push_congr64 (push_three_mod64 q r a b c)]

/-- A three-digit suffix beginning with 33 need not give the same
four-digit state, but it gives the same set of legal continuations. -/
theorem same_language_after_33x (q r x : Nat) (hx : 1 ≤ x ∧ x ≤ 3)
    (u : Nat → PartialQuotient) :
    legalFrom (runContext q [3,3,x]) u ↔
    legalFrom (runContext r [3,3,x]) u := by
  simp only [runContext,List.foldl_cons,List.foldl_nil]
  apply legal_of_equiv_first (push_three_mod64 q r 3 3 x)
  intro d h1 h3
  have h (s : Nat) : 61 ≤ push (push (push s 3) 3) x %64 := by
    unfold push
    omega
  rw [safe_after_33x _ _ (h q) ⟨h1,h3⟩,safe_after_33x _ _ (h r) ⟨h1,h3⟩]

theorem insertion_language (q r : Nat) (w : List Nat)
    (hw : 4 ≤ w.length ∨ ∃ x : Nat, (1 ≤ x ∧ x ≤ 3) ∧ w = [3,3,x])
    (u : Nat → PartialQuotient) :
    legalFrom (runContext q w) u ↔ legalFrom (runContext r w) u := by
  rcases hw with h | ⟨x,h,rfl⟩
  · rw [same_context_after_long_suffix q r w h]
  · exact same_language_after_33x q r x h u

#print axioms insertion_language
end Berstein.TernaryAnnulus.Bands
