import HazelPairChunkChain19
import HazelBankJoint19

/-! A constructive safety invariant for the *selected* ranked policy.
The local scheduler carries the entire selected bank job, not only one
flag. All finite future prefixes obey every outstanding duty (and every
landing duty). This is a finite induction, not a compactness or
infinite-tail avoidance assumption. Geometry/selection supplies the
local-step premises separately. -/
namespace Berstein.HazelScheduledDuties19
open Berstein.AdaptiveHazelTraceCheck Berstein.AdaptiveHazelPacket
open Berstein.HazelBranch19 Berstein.HazelDuties35 Berstein.HazelProtectOne19
open Berstein.HazelProtectRecursive19 Berstein.HazelPairChunkChain19
open Berstein.HazelLandingSafety19
set_option maxRecDepth 50000
set_option maxHeartbeats 8000000

structure ScheduledPath (flags : Flags) where
  row : Nat → RowData
  rank : Nat → Nat
  duty : Nat → List Duty
  move : Nat → TraceDonor
  bin : Nat → Int
  atom : Nat → Nat
  validLeft : ∀ n, (row n).i<42
  validRight : ∀ n, (row n).j<42
  positive : ∀ n, 0<rank n
  leftLegal : ∀ n, legal (row n).i (move n).left (move n).i=true
  rightLegal : ∀ n, legal (row n).j (move n).right (move n).j=true
  childLeft : ∀ n, (row (n+1)).i=(if bin n<0 then (move n).i else (move n).j)
  childRight : ∀ n, (row (n+1)).j=(if bin n<0 then (move n).j else (move n).i)
  follows : ∀ n, follow (row n) (move n)<rank n
  descends : ∀ n, 0<cost (row n) (move n) → rank (n+1)≤rank n-cost (row n) (move n)
  dutyNonempty : ∀ n p, p∈duty n → p.word≠[]
  carries : ∀ n, ∃ next,
    advanceSafe (move n) (bin n) (prune (row n) (rank n) (duty n))=some next ∧
    ∀ p∈next, p∈duty (n+1)
  landings : ∀ n p, p∈landingDuties flags (row n) (move n) (bin n) (atom (n+1)) →
    p∈duty (n+1)

def finiteTail {flags : Flags} (P : ScheduledPath flags) (n : Nat) : Nat → Bool → List Nat
  | 0 => fun _ => []
  | m+1 => beforeTail (movePair (P.move n) (P.bin n)) (finiteTail P (n+1) m)

theorem finite_chain {flags : Flags} (P : ScheduledPath flags) (n m : Nat) :
    PairChunkChain (P.row n) (P.rank n) (finiteTail P n m) := by
  induction m generalizing n with
  | zero =>
    exact .stop (P.validLeft n) (P.validRight n) (P.positive n)
  | succ m ih =>
    exact .next (P.validLeft n) (P.validRight n) (P.positive n)
      (P.leftLegal n) (P.rightLegal n) (P.childLeft n) (P.childRight n)
      (P.follows n) (P.descends n) (ih (n+1))

theorem legal_child_tail {flags : Flags} (P : ScheduledPath flags) (n m : Nat) :
    ∀ side, ∃ j, walk (dest (P.move n) side)
      (finiteTail P (n+1) m (newSide side (movePair (P.move n) (P.bin n)).swap))=some j := by
  intro side
  have H := pair_chain_arm (finite_chain P (n+1) m)
  cases side
  · by_cases hk : P.bin n<0
    · have h := (H false).hasWalk
      simpa [dest,source,movePair,newSide,P.childLeft n,hk,show ¬0≤P.bin n by omega] using h
    · have h := (H true).hasWalk
      simpa [dest,source,movePair,newSide,P.childRight n,hk,show 0≤P.bin n by omega] using h
  · by_cases hk : P.bin n<0
    · have h := (H true).hasWalk
      simpa [dest,source,movePair,newSide,P.childRight n,hk,show ¬0≤P.bin n by omega] using h
    · have h := (H false).hasWalk
      simpa [dest,source,movePair,newSide,P.childLeft n,hk,show 0≤P.bin n by omega] using h

theorem finite_duties_safe {flags : Flags} (P : ScheduledPath flags) (n m : Nat) :
    Avoids (finiteTail P n m) (P.duty n) := by
  induction m generalizing n with
  | zero =>
    intro p hp hprefix
    have he : p.word=[] := by simpa [finiteTail] using hprefix
    exact P.dutyNonempty n p hp he
  | succ m ih =>
    obtain ⟨next,ha,hsub⟩ := P.carries n
    have hnext : Avoids (finiteTail P (n+1) m) next :=
      fun p hp => ih (n+1) p (hsub p hp)
    apply pair_chain_prune_sound (finite_chain P n (m+1))
    exact advanceSafe_sound ha (finiteTail P (n+1) m) (legal_child_tail P n m) hnext

theorem finite_landing_safe {flags : Flags} (P : ScheduledPath flags) (n m : Nat) :
    Avoids (finiteTail P (n+1) m)
      (landingDuties flags (P.row n) (P.move n) (P.bin n) (P.atom (n+1))) :=
  fun p hp => finite_duties_safe P (n+1) m p (P.landings n p hp)

#print axioms finite_chain
#print axioms legal_child_tail
#print axioms finite_duties_safe
#print axioms finite_landing_safe
end Berstein.HazelScheduledDuties19
