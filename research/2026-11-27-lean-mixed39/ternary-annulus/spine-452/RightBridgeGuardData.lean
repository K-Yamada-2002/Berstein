import RightBridgeGuard
namespace Berstein.RightBridge
open Berstein.RightBridgeGuard
set_option maxHeartbeats 0
set_option maxRecDepth 8000
def case0 : GuardCase := ⟨[1,2,1,3,1,3],[1,3,1,1,1,3,1],["LRL.R..LR.....R.RL..........", "LRL.R..LR.....R.RL..........", "LRL.R..LR.....R.RL..........", "LRL.R..LR.....R.RL..........", "LRL.R..LR.....R.RL..........", "LRL.R..LR.....R.RL..........", "LRL.R..LR.....R.RL..........", "LRL.R..LR.....R.R........", "LRL.R..LR.....R.......", "LR.....", "LRL.R..LR.....R.......", ".", "LRL..R.RL..........", ".", ".", ".", ".", "LRL..R.......", ".", ".", ".", "LRL.......", ".", "LRL..R.RL..........", "LRL.......", "LRL.R..LR.....R.RL..........", "LRL.R..LR.....R.RL..........", "LRL.R..LR.....R.RL..........", "LRL.R..LR.....R.RL..........", "LRL.R..LR.....R.RL..........", "LRL.R..LR.....R.RL..........", "LRL.R..LR.....R.RL.........."]⟩
def far0 : String := "LRL.R..LR.....R.RL.........."
theorem ok0 : guardCaseOK 0 far0 case0 = true := by decide +kernel
def case1 : GuardCase := ⟨[1,3,1,1,1,3,1],[1,2,1,3,1,3],["LRL.R..LR.....R.RL..........", "LRL.R..LR.....R.RL..........", "LRL.R..LR.....R.RL..........", "LRL.R..LR.....R.RL..........", "LRL.R..LR.....R.RL..........", "LRL.R..LR.....R.RL..........", "LRL.R..LR.....R.RL..........", "LRL.R...R.......", "LRL.R..LR.....R.......", ".", "LRL.R...R.......", ".", ".", ".", "LRL.......", ".", ".", ".", ".", "LRL.R..LR..........", ".", "LRL..R.RL..........", "L...", "LRL..R.RL..........", "LRL.R..L...R.RL..........", "LRL.R..LR.....R.RL..........", "LRL.R..LR.....R.RL..........", "LRL.R..LR.....R.RL..........", "LRL.R..LR.....R.RL..........", "LRL.R..LR.....R.RL..........", "LRL.R..LR.....R.RL..........", "LRL.R..LR.....R.RL.........."]⟩
def far1 : String := "LRL.R..LR.....R.RL.........."
theorem ok1 : guardCaseOK 1 far1 case1 = true := by decide +kernel
def caseAt (i : Fin 2) : GuardCase := if i=0 then case0 else case1
def farAt (i : Fin 2) : String := if i=0 then far0 else far1
theorem guard_all (i : Fin 2) : guardCaseOK i (farAt i) (caseAt i) = true := by
  have h : i.val = 0 ∨ i.val = 1 := by omega
  rcases h with h | h
  · rw [show i = 0 from Fin.ext h]; exact ok0
  · rw [show i = 1 from Fin.ext h]; exact ok1
end Berstein.RightBridge
