import GuardSpliceRealization20
import AdaptiveBudRoot

namespace Berstein.BudGuard
open Berstein.GuardCases Berstein.Splice20 Berstein.Pad20

def profile : Profile := ⟨AdaptiveBudPacket.leftRoot, AdaptiveBudPacket.rightRoot,
  AdaptiveBudPacket.bans, 4377195833024 / 10^12⟩

def cases : List (Option Int × String) := [
  (none, "LRLR.LRL..R..LRL.RLRL..R..LRLR.LRL..R..LRL.RLRL..R..LRLR...............................................RLRL..R..LRLR.LRL..R..LRLR...RLRL..R..LRLR.LRL..R..LRLR...R...................................................."),
  (some (-20), "LRLR.LRL..R..LRL.RLRL..R..LRLR.LRL..R..LRL.R...................................RLRL..R..LRLR.LRL..R..LRLR...RLRL..R..LRLR.LR............................................."),
  (some (-19), "LRLR.LRL..R..LRL.RLRL..R..LRLR.LRL..R..LR................................RLRL..R..LRLR.LRL..R..LRLR...RLRL..R..LR......................................"),
  (some (-18), "LRLR.LRL..R..LRL.RLRL..R..LRLR.LRL..R..............................RLRL..R..LRLR.LRL..R..LRLR...RLRL..R...................................."),
  (some (-17), "LRLR.LRL..R..LRL.RLRL..R..LRLR.LR............................RLRL..R..LRLR.LRL..R..LRLR...RLR.................................."),
  (some (-16), "LRLR.LRL..R..LRL.RLRL..R..LRLR.LR............................RLRL..R..LRLR.LRL..R..LRLR...R.............................."),
  (some (-15), "LRLR.LRL..R..LRL.RLRL..R..LR.....................RLRL..R..LRLR.LRL..R..LR..........................."),
  (some (-14), "LRLR.LRL..R..LRL.RLRL..R...................RLRL..R..LRLR.LRL..R........................."),
  (some (-13), "LRLR.LRL..R..LRL.RLR.................RLRL..R..LRLR.LR......................."),
  (some (-12), "LRLR.LRL..R..LRL.R.............RLRL..R..LRLR.LR......................."),
  (some (-11), "LRLR.LRL..R..LR..........RLRL..R..LR................"),
  (some (-10), "LRLR.LRL..R........RLRL..R.............."),
  (some (-9), "LRLR.LR......RLR............"),
  (some (-8), "LRLR.LR......R........"),
  (some (-7), "LR....."),
  (some (-6), "."),
  (some (-5), "L..."),
  (some (-4), "."),
  (some (-3), "."),
  (some (-2), "."),
  (some (-1), "."),
  (some (1), "."),
  (some (2), "LR....."),
  (some (3), "L..."),
  (some (4), "."),
  (some (5), "."),
  (some (6), "LRL.RL.........."),
  (some (7), "LRLR.L.........."),
  (some (8), "LRLR.LRL........RLRL.............."),
  (some (9), "LRLR.LRL........RLRL.............."),
  (some (10), "LRLR.LRL..R..LRL.RL...............RLRL..R..LRL.................."),
  (some (11), "LRLR.LRL..R..LRL............RLRL..R..LRLR.L....................."),
  (some (12), "LRLR.LRL..R..LRL.RLRL...................RLRL..R..LRLR.LRL........................."),
  (some (13), "LRLR.LRL..R..LRL.RLRL...................RLRL..R..LRLR.LRL........................."),
  (some (14), "LRLR.LRL..R..LRL.RLRL..R..LRL.......................RLRL..R..LRLR.LRL..R..LRL.RL................................"),
  (some (15), "LRLR.LRL..R..LRL.RLRL..R..LRLR.L..........................RLRL..R..LRLR.LRL..R..LRLR..............................."),
  (some (16), "LRLR.LRL..R..LRL.RLRL..R..LRLR.LRL..............................RLRL..R..LRLR.LRL..R..LRLR...RLRL...................................."),
  (some (17), "LRLR.LRL..R..LRL.RLRL..R..LRLR.LRL..............................RLRL..R..LRLR.LRL..R..LRLR...RLRL...................................."),
  (some (18), "LRLR.LRL..R..LRL.RLRL..R..LRLR.LRL..R..LRL.RL.....................................RLRL..R..LRLR.LRL..R..LRLR...RLRL..R..LRL........................................"),
  (some (19), "LRLR.LRL..R..LRL.RLRL..R..LRLR.LRL..R..LRL..................................RLRL..R..LRLR.LRL..R..LRLR...RLRL..R..LRLR.L..........................................."),
  (some (20), "LRLR.LRL..R..LRL.RLRL..R..LRLR.LRL..R..LRL.RLRL.........................................RLRL..R..LRLR.LRL..R..LRLR...RLRL..R..LRLR.LRL...............................................")
]

set_option maxRecDepth 4000 in
set_option maxHeartbeats 0 in
theorem guard_accept : totalReplay profile (fixtureLookup cases) = true := by decide +kernel

theorem ne : ∀ b ∈ profile.bans, b ≠ [] := by simp [profile, AdaptiveBudPacket.bans]

theorem rev : ∀ b ∈ profile.bans, b.reverse ∈ profile.bans := by
  intro b hb
  simp [profile, AdaptiveBudPacket.bans] at hb
  rcases hb with rfl | rfl | rfl <;> decide +kernel

theorem pad_accept : checkPad profile false = true := by decide +kernel

theorem oneSide (w : List Nat) (hw : Avoids profile w) :
    Avoids profile (w ++ (pad false w :: sep)) := by
  apply one_side profile false w pad_accept hw (by decide +kernel) (by decide +kernel)
  · simp
  · exact ne

theorem seamLaw (u v : List Nat) (hu : Avoids profile u) (hv : Avoids profile v) :
    Avoids profile (seam false u v) := by
  apply seam_of_one_side profile false u v ne
  · simp [profile, AdaptiveBudPacket.bans, sep]
  · exact rev
  · exact oneSide u hu
  · exact oneSide v hv

#print axioms guard_accept
#print axioms seamLaw
end Berstein.BudGuard
