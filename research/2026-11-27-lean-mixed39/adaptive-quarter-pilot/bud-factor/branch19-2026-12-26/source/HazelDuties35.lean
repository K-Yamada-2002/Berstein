import HazelBranchProgress19
import HazelLongDonor

/-! Simultaneous residual word obligations. A move that completes any
word is rejected. A mismatch discharges it; a proper matching prefix
carries its suffix, with physical arm orientation updated upon swapping.
Nonempty carry cannot be justified by a circular certificate: the rank
strictly decreases. The separate numerical certificate must justify
which obligations are initially triggered and any rank/edge discharge. -/
namespace Berstein.HazelDuties35
open Berstein.AdaptiveHazelTraceCheck Berstein.AdaptiveHazelPacket
set_option maxRecDepth 50000
set_option maxHeartbeats 8000000

structure Duty where
  side : Bool
  word : List Nat
  deriving DecidableEq, Repr

structure AppendPair where
  left : List Nat
  right : List Nat
  swap : Bool

def AppendPair.added (m : AppendPair) (side : Bool) : List Nat :=
  if side then m.right else m.left

def newSide (side sw : Bool) : Bool := xor side sw

def advanceOne (m : AppendPair) (d : Duty) : Option (List Duty) :=
  let w := m.added d.side
  if d.word.isPrefixOf w then none
  else if w.isPrefixOf d.word then some [⟨newSide d.side m.swap,d.word.drop w.length⟩]
  else some []

def advanceAll (m : AppendPair) : List Duty → Option (List Duty)
  | [] => some []
  | d::ds => do
    let a ← advanceOne m d
    let b ← advanceAll m ds
    pure (a++b)

def Avoids (tail : Bool → List Nat) (ds : List Duty) : Prop :=
  ∀ d ∈ ds, ¬ d.word <+: tail d.side

def beforeTail (m : AppendPair) (tail : Bool → List Nat) (side : Bool) :=
  m.added side ++ tail (newSide side m.swap)

theorem advanceOne_sound {m : AppendPair} {d : Duty} {out : List Duty}
    (h : advanceOne m d = some out) (tail : Bool → List Nat)
    (ht : Avoids tail out) :
    ¬ d.word <+: beforeTail m tail d.side := by
  intro hf
  let w := m.added d.side
  unfold advanceOne at h
  dsimp only at h
  split at h <;> rename_i h₁
  · contradiction
  · have hn : ¬ d.word <+: w := fun H => h₁ (List.isPrefixOf_iff_prefix.mpr H)
    split at h <;> rename_i h₂
    · have hp : w <+: d.word := List.isPrefixOf_iff_prefix.mp h₂
      have H := List.prefix_iff_eq_append.mp hp
      have H' : w ++ d.word.drop w.length <+: w ++ tail (newSide d.side m.swap) := by
        rw [H]
        exact hf
      have hf' := (List.prefix_append_right_inj w).mp H'
      have he : out = [⟨newSide d.side m.swap,d.word.drop w.length⟩] := by simpa using h.symm
      exact ht ⟨newSide d.side m.swap,d.word.drop w.length⟩ (by simp [he]) hf'
    · have hp : ¬ w <+: d.word := fun H => h₂ (List.isPrefixOf_iff_prefix.mpr H)
      have hw : w <+: beforeTail m tail d.side := List.prefix_append _ _
      by_cases he : d.word.length≤w.length
      · exact hn (List.prefix_of_prefix_length_le hf hw he)
      · exact hp (List.prefix_of_prefix_length_le hw hf (by omega))

theorem advanceAll_sound {m : AppendPair} {ds out : List Duty}
    (h : advanceAll m ds=some out) (tail : Bool → List Nat)
    (ht : Avoids tail out) : Avoids (beforeTail m tail) ds := by
  induction ds generalizing out with
  | nil => simp [Avoids]
  | cons d ds ih =>
    cases ha : advanceOne m d with
    | none => simp [advanceAll,ha] at h
    | some a =>
      cases hb : advanceAll m ds with
      | none => simp [advanceAll,ha,hb] at h
      | some b =>
        have he : a++b=out := by simpa [advanceAll,ha,hb] using h
        subst out
        have hta : Avoids tail a := fun z hz => ht z (List.mem_append_left _ hz)
        have htb : Avoids tail b := fun z hz => ht z (List.mem_append_right _ hz)
        intro z hz
        rcases List.mem_cons.mp hz with rfl|hz
        · exact advanceOne_sound ha tail hta
        · exact ih hb htb z hz

theorem complete_rejected {m : AppendPair} {d : Duty}
    (h : d.word <+: m.added d.side) :
    advanceOne m d=none := by
  simp [advanceOne,List.isPrefixOf_iff_prefix.mpr h]

theorem carry_nonempty {m : AppendPair} {d e : Duty}
    (h : advanceOne m d = some [e]) : e.word≠[] := by
  unfold advanceOne at h
  dsimp only at h
  split at h <;> rename_i ha
  · contradiction
  · split at h <;> rename_i hb
    · have he : e = ⟨newSide d.side m.swap,d.word.drop (m.added d.side).length⟩ := by simpa using h.symm
      rw [he]
      simp only
      intro hz
      have H := List.prefix_iff_eq_append.mp (List.isPrefixOf_iff_prefix.mp hb)
      rw [hz,List.append_nil] at H
      exact ha (List.isPrefixOf_iff_prefix.mpr (H ▸ List.prefix_refl d.word))
    · simp at h

/-- Conditional discharge: a rank bound alone may be used only when the
forbidden remainder really is an active prefix, not any arbitrary word. -/
theorem discharge_by_rank {d : Duty} {tail : Bool → List Nat} {rank : Nat}
    (hbound : d.word <+: tail d.side → d.word.length < rank)
    (hsize : rank≤d.word.length) : ¬ d.word <+: tail d.side :=
  fun h => (Nat.not_lt_of_ge hsize) (hbound h)

/-- When a carried word's next digit is absent from the destination
language, the word is impossible. The future must be known legal. -/
theorem discharge_by_edge {d : Duty} {tail : Bool → List Nat} {i j a : Nat} {w : List Nat}
    (hd : d.word=a::w) (he : edge i a=none) (ht : walk i (tail d.side)=some j) :
    ¬ d.word <+: tail d.side := by
  intro h
  obtain ⟨rest,hr⟩ := h
  rw [← hr,hd] at ht
  change (edge i a).bind (fun k => walk k (w++rest))=some j at ht
  simp [he] at ht

/-- Soundness of a finite checked recursion, in which the inductive
constructors explicitly track the future through each move. A derived
local theorem uses only finite plans; termination follows from rank. -/
inductive Plan : Nat → (Bool → List Nat) → List Duty → Prop
  | finish {r tail} : Plan r tail []
  | terminal {r tail ds} : Avoids tail ds → Plan r tail ds
  | extend {r q tail ds next} (m : AppendPair) :
      q<r → advanceAll m ds=some next → Plan q tail next →
      Plan r (beforeTail m tail) ds

theorem plan_sound {r tail ds} (h : Plan r tail ds) : Avoids tail ds := by
  induction h with
  | finish => simp [Avoids]
  | terminal h => exact h
  | extend m hr ha h ih => exact advanceAll_sound ha _ ih

#print axioms advanceOne_sound
#print axioms advanceAll_sound
#print axioms carry_nonempty
#print axioms discharge_by_edge
#print axioms plan_sound
end Berstein.HazelDuties35
