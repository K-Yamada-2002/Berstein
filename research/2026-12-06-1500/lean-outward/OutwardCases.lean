import OutwardGuard
namespace Berstein.OutwardGuard
open Berstein.GuardCases
set_option maxRecDepth 6000
set_option maxHeartbeats 0
def profile : Profile := ⟨[1,1,1,3,3], [1,2,1,3,2], [[1,3,1,3],[3,1,3,1],[2,1,3,1,2],[3,1,1,1,3,1,2,1,3],[3,1,2,1,3,1,1,1,3],[1,3,1,2,1,2,1,3,1],[3,1,2,1,2,1,3],[1,3,1,1,1,3,1,2,1,2,1,2,1,3]], 6833557349/1562500000⟩
def tree_plusBulk : String := "LRLR.LRL..R.LRL.R.LRL.R....................RRLR..L.RLR.L.RLR.L..RLR.LLRL.R...R.RL.R..L..RRLRL..R..L................................................."
theorem case_plusBulk : checked profile 20 none tree_plusBulk = true := by decide +kernel
#print axioms case_plusBulk
def tree_minusBulk : String := "LRLR.LRL..R.LRL.R.LRL.R..LRL.RRLR.L...L.LR.L..R..LLRLR..L..R...........................................RRLR..L.RLR.L.RLR.L.........................."
theorem case_minusBulk : checked (reversed profile) 20 none tree_minusBulk = true := by decide +kernel
#print axioms case_minusBulk
def tree_m20 : String := "LRLR.LRL..R.LRL.R.LRL.R..LRL.RRLR.L...L.LR.L..R..LLR.......................................RRLR..L.RLR.L.RLR.L.........................."
theorem case_m20 : checked profile 20 (some (-20)) tree_m20 = true := by decide +kernel
#print axioms case_m20
def tree_m19 : String := "LRLR.LRL..R.LRL.R.LRL.R..LRL.RRLR.L...L.LR.L..R..LLR.......................................RRLR..L.RLR.L.RLR.L.........................."
theorem case_m19 : checked profile 20 (some (-19)) tree_m19 = true := by decide +kernel
#print axioms case_m19
def tree_m18 : String := "LRLR.LRL..R.LRL.R.LRL.R..LRL.RRLR.L...L.LR..................................RRLR..L.RLR.L.RLR.L.........................."
theorem case_m18 : checked profile 20 (some (-18)) tree_m18 = true := by decide +kernel
#print axioms case_m18
def tree_m17 : String := "LRLR.LRL..R.LRL.R.LRL.R..LRL.RRLR..L.LR..................................RRLR..L.RLR.L.RLR.L.........................."
theorem case_m17 : checked profile 20 (some (-17)) tree_m17 = true := by decide +kernel
#print axioms case_m17
def tree_m16 : String := "LRLR.LRL..R.LRL.R.LRL.R..LRL.RR...........................RRLR..L.RLR.L.RLR.L.........................."
theorem case_m16 : checked profile 20 (some (-16)) tree_m16 = true := by decide +kernel
#print axioms case_m16
def tree_m15 : String := "LRLR.LRL..R.LRL.R.LRL.R..LRL.R.........................RRLR..L.RLR.L.RLR.L.........................."
theorem case_m15 : checked profile 20 (some (-15)) tree_m15 = true := by decide +kernel
#print axioms case_m15
def tree_m14 : String := "LRLR.LRL..R.LRL.R.LRL.R..LR......................RRLR..L.RLR.L.RLR.L.........................."
theorem case_m14 : checked profile 20 (some (-14)) tree_m14 = true := by decide +kernel
#print axioms case_m14
def tree_m13 : String := "LRLR.LRL..R.LRL.R.LRL.R..LR......................RRLR..L.RLR.L.RLR........................."
theorem case_m13 : checked profile 20 (some (-13)) tree_m13 = true := by decide +kernel
#print axioms case_m13
def tree_m12 : String := "LRLR.LRL..R.LRL.R.LR.................RRLR..L.RLR.L.R....................."
theorem case_m12 : checked profile 20 (some (-12)) tree_m12 = true := by decide +kernel
#print axioms case_m12
def tree_m11 : String := "LRLR.LRL..R.LRL.R..............RRLR..L.RLR..................."
theorem case_m11 : checked profile 20 (some (-11)) tree_m11 = true := by decide +kernel
#print axioms case_m11
def tree_m10 : String := "LRLR.LRL..R.LR...........RRLR..L.R..............."
theorem case_m10 : checked profile 20 (some (-10)) tree_m10 = true := by decide +kernel
#print axioms case_m10
def tree_m9 : String := "LRLR.LRL..R........RRLR..L.R..............."
theorem case_m9 : checked profile 20 (some (-9)) tree_m9 = true := by decide +kernel
#print axioms case_m9
def tree_m8 : String := "LRLR.LR......RR.........."
theorem case_m8 : checked profile 20 (some (-8)) tree_m8 = true := by decide +kernel
#print axioms case_m8
def tree_m7 : String := "LRLR...R........"
theorem case_m7 : checked profile 20 (some (-7)) tree_m7 = true := by decide +kernel
#print axioms case_m7
def tree_m6 : String := "LR....."
theorem case_m6 : checked profile 20 (some (-6)) tree_m6 = true := by decide +kernel
#print axioms case_m6
def tree_m5 : String := "LR....."
theorem case_m5 : checked profile 20 (some (-5)) tree_m5 = true := by decide +kernel
#print axioms case_m5
def tree_m4 : String := "L..."
theorem case_m4 : checked profile 20 (some (-4)) tree_m4 = true := by decide +kernel
#print axioms case_m4
def tree_m3 : String := "."
theorem case_m3 : checked profile 20 (some (-3)) tree_m3 = true := by decide +kernel
#print axioms case_m3
def tree_m2 : String := "."
theorem case_m2 : checked profile 20 (some (-2)) tree_m2 = true := by decide +kernel
#print axioms case_m2
def tree_m1 : String := "."
theorem case_m1 : checked profile 20 (some (-1)) tree_m1 = true := by decide +kernel
#print axioms case_m1
def tree_p1 : String := "."
theorem case_p1 : checked profile 20 (some (1)) tree_p1 = true := by decide +kernel
#print axioms case_p1
def tree_p2 : String := "."
theorem case_p2 : checked profile 20 (some (2)) tree_p2 = true := by decide +kernel
#print axioms case_p2
def tree_p3 : String := "."
theorem case_p3 : checked profile 20 (some (3)) tree_p3 = true := by decide +kernel
#print axioms case_p3
def tree_p4 : String := "LR....."
theorem case_p4 : checked profile 20 (some (4)) tree_p4 = true := by decide +kernel
#print axioms case_p4
def tree_p5 : String := "."
theorem case_p5 : checked profile 20 (some (5)) tree_p5 = true := by decide +kernel
#print axioms case_p5
def tree_p6 : String := "L..."
theorem case_p6 : checked profile 20 (some (6)) tree_p6 = true := by decide +kernel
#print axioms case_p6
def tree_p7 : String := "LRL.RRL............"
theorem case_p7 : checked profile 20 (some (7)) tree_p7 = true := by decide +kernel
#print axioms case_p7
def tree_p8 : String := "LRLR.L....RRL............"
theorem case_p8 : checked profile 20 (some (8)) tree_p8 = true := by decide +kernel
#print axioms case_p8
def tree_p9 : String := "LRLR.LRL........RRLR..L.RL................."
theorem case_p9 : checked profile 20 (some (9)) tree_p9 = true := by decide +kernel
#print axioms case_p9
def tree_p10 : String := "LRLR.LRL..R.L.........RRLR..L.RL................."
theorem case_p10 : checked profile 20 (some (10)) tree_p10 = true := by decide +kernel
#print axioms case_p10
def tree_p11 : String := "LRLR.LRL..R.LRL.R.L...............RRLR..L.RLR.L.RL......................."
theorem case_p11 : checked profile 20 (some (11)) tree_p11 = true := by decide +kernel
#print axioms case_p11
def tree_p12 : String := "LRLR.LRL..R.LRL.R.L...............RRLR..L.RLR.L.RL......................."
theorem case_p12 : checked profile 20 (some (12)) tree_p12 = true := by decide +kernel
#print axioms case_p12
def tree_p13 : String := "LRLR.LRL..R.LRL.R.LRL.R....................RRLR..L.RLR.L.RLR.L.........................."
theorem case_p13 : checked profile 20 (some (13)) tree_p13 = true := by decide +kernel
#print axioms case_p13
def tree_p14 : String := "LRLR.LRL..R.LRL.R.LRL.R....................RRLR..L.RLR.L.RLR.L..RL............................"
theorem case_p14 : checked profile 20 (some (14)) tree_p14 = true := by decide +kernel
#print axioms case_p14
def tree_p15 : String := "LRLR.LRL..R.LRL.R.LRL.R....................RRLR..L.RLR.L.RLR.L..RLR.L..............................."
theorem case_p15 : checked profile 20 (some (15)) tree_p15 = true := by decide +kernel
#print axioms case_p15
def tree_p16 : String := "LRLR.LRL..R.LRL.R.LRL.R....................RRLR..L.RLR.L.RLR.L..RLR.LL................................."
theorem case_p16 : checked profile 20 (some (16)) tree_p16 = true := by decide +kernel
#print axioms case_p16
def tree_p17 : String := "LRLR.LRL..R.LRL.R.LRL.R....................RRLR..L.RLR.L.RLR.L..RLR.LLRL.R......................................"
theorem case_p17 : checked profile 20 (some (17)) tree_p17 = true := by decide +kernel
#print axioms case_p17
def tree_p18 : String := "LRLR.LRL..R.LRL.R.LRL.R....................RRLR..L.RLR.L.RLR.L..RLR.LLRL.R...R.RL.R..L..RRLRL................................................."
theorem case_p18 : checked profile 20 (some (18)) tree_p18 = true := by decide +kernel
#print axioms case_p18
def tree_p19 : String := "LRLR.LRL..R.LRL.R.LRL.R....................RRLR..L.RLR.L.RLR.L..RLR.LLRL.R...R.RL.R..L........................................."
theorem case_p19 : checked profile 20 (some (19)) tree_p19 = true := by decide +kernel
#print axioms case_p19
def tree_p20 : String := "LRLR.LRL..R.LRL.R.LRL.R....................RRLR..L.RLR.L.RLR.L..RLR.LLRL.R...R.RL.R..L..RRL............................................."
theorem case_p20 : checked profile 20 (some (20)) tree_p20 = true := by decide +kernel
#print axioms case_p20
end Berstein.OutwardGuard
