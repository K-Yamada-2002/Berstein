import Mixed39RawContexts
import Mixed39RawOrder

namespace Berstein.Mixed39.Raw
open HallRay.ContinuedFraction

structure Move where
  a : Label
  b : Label
  word : List Nat
  child : Nat
  odd : Bool

def Move.periodA (m : Move) := (state m.child).leftPeriod
def Move.periodB (m : Move) := (state m.child).rightPeriod

def checkMove (m : Move) : Bool :=
  decide (m.child < 26) &&
  checkTransport m.a.digits m.word m.periodA &&
  checkTransport m.b.digits m.word m.periodB &&
  decide (if m.odd then (code m.b).hi < (code m.a).lo else (code m.a).hi < (code m.b).lo)

def Move.Semantics (m : Move) : Prop :=
    m.child < 26 ∧
    actual m.a = tailMap (asWord m.word) (value 0 (attach [] m.periodA)) ∧
    actual m.b = tailMap (asWord m.word) (value 0 (attach [] m.periodB)) ∧
    (if m.odd then (code m.b).hi < (code m.a).lo else (code m.a).hi < (code m.b).lo)

theorem move_sound (m : Move) (h : checkMove m = true) : m.Semantics := by
  simp only [checkMove, Bool.and_eq_true, decide_eq_true_eq] at h
  exact ⟨h.1.1.1, label_transport _ _ _ h.1.1.2, label_transport _ _ _ h.1.2, h.2⟩

theorem Move.Semantics.physical {m : Move} (h : m.Semantics) (w : Word)
    (hA : (code m.a).mem (actual m.a)) (hB : (code m.b).mem (actual m.b))
    (hp : (-1 : ℝ)^w.length = if m.odd then -1 else 1) :
    tailMap w (actual m.a) = tailMap (w++asWord m.word) (value 0 (attach [] m.periodA)) ∧
    tailMap w (actual m.b) = tailMap (w++asWord m.word) (value 0 (attach [] m.periodB)) ∧
    tailMap w (actual m.a) < tailMap w (actual m.b) := by
  exact ⟨by rw [h.2.1,tailMap_append], by rw [h.2.2.1,tailMap_append],
    physically_ordered w _ hA hB hp h.2.2.2⟩

#print axioms Move.Semantics.physical
end Berstein.Mixed39.Raw
