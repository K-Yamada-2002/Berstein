import OutwardSharpTree
namespace Berstein.OutwardGuard
set_option maxRecDepth 8000
set_option maxHeartbeats 0
def sharpTree_plusBulk : String := "LRLR.LRL..R.LRL.R.LRL.R....................RRLR..L.RLR.L.RLR.L..RLR.LLRL.R...R.RL.R..L..RRLRL..R..L.L.................................................."
theorem sharpCase_plusBulk : validate (bulkBad false) sharpTree_plusBulk = true := by decide +kernel
def sharpTree_minusBulk : String := "LRLR.LRL..R.LRL.R.LRL.R..LRL.RRLR.L...L.LR.L..R..LLRLR..L..R.R............................................RRLR..L.RLR.L.RLR.L.........................."
theorem sharpCase_minusBulk : validate (bulkBad true) sharpTree_minusBulk = true := by decide +kernel
def sharpTree_m18 : String := "LRLR.LRL..R.LRL.R.LRL.R..LRL.RRLR.L...L.LR..................................RRLR..L.RLR.L.RLR.L.........................."
theorem sharpCase_m18 : validate (reject profile (some (-18))) sharpTree_m18 = true := by decide +kernel
def sharpTree_m17 : String := "LRLR.LRL..R.LRL.R.LRL.R..LRL.RRLR..L.LR..................................RRLR..L.RLR.L.RLR.L.........................."
theorem sharpCase_m17 : validate (reject profile (some (-17))) sharpTree_m17 = true := by decide +kernel
def sharpTree_m16 : String := "LRLR.LRL..R.LRL.R.LRL.R..LRL.RR...........................RRLR..L.RLR.L.RLR.L.........................."
theorem sharpCase_m16 : validate (reject profile (some (-16))) sharpTree_m16 = true := by decide +kernel
def sharpTree_m15 : String := "LRLR.LRL..R.LRL.R.LRL.R..LRL.R.........................RRLR..L.RLR.L.RLR.L.........................."
theorem sharpCase_m15 : validate (reject profile (some (-15))) sharpTree_m15 = true := by decide +kernel
def sharpTree_m14 : String := "LRLR.LRL..R.LRL.R.LRL.R..LR......................RRLR..L.RLR.L.RLR.L.........................."
theorem sharpCase_m14 : validate (reject profile (some (-14))) sharpTree_m14 = true := by decide +kernel
def sharpTree_m13 : String := "LRLR.LRL..R.LRL.R.LRL.R..LR......................RRLR..L.RLR.L.RLR........................."
theorem sharpCase_m13 : validate (reject profile (some (-13))) sharpTree_m13 = true := by decide +kernel
def sharpTree_m12 : String := "LRLR.LRL..R.LRL.R.LR.................RRLR..L.RLR.L.R....................."
theorem sharpCase_m12 : validate (reject profile (some (-12))) sharpTree_m12 = true := by decide +kernel
def sharpTree_m11 : String := "LRLR.LRL..R.LRL.R..............RRLR..L.RLR..................."
theorem sharpCase_m11 : validate (reject profile (some (-11))) sharpTree_m11 = true := by decide +kernel
def sharpTree_m10 : String := "LRLR.LRL..R.LR...........RRLR..L.R..............."
theorem sharpCase_m10 : validate (reject profile (some (-10))) sharpTree_m10 = true := by decide +kernel
def sharpTree_m9 : String := "LRLR.LRL..R........RRLR..L.R..............."
theorem sharpCase_m9 : validate (reject profile (some (-9))) sharpTree_m9 = true := by decide +kernel
def sharpTree_m8 : String := "LRLR.LR......RR.........."
theorem sharpCase_m8 : validate (reject profile (some (-8))) sharpTree_m8 = true := by decide +kernel
def sharpTree_m7 : String := "LRLR...R........"
theorem sharpCase_m7 : validate (reject profile (some (-7))) sharpTree_m7 = true := by decide +kernel
def sharpTree_m6 : String := "LR....."
theorem sharpCase_m6 : validate (reject profile (some (-6))) sharpTree_m6 = true := by decide +kernel
def sharpTree_m5 : String := "LR....."
theorem sharpCase_m5 : validate (reject profile (some (-5))) sharpTree_m5 = true := by decide +kernel
def sharpTree_m4 : String := "L..."
theorem sharpCase_m4 : validate (reject profile (some (-4))) sharpTree_m4 = true := by decide +kernel
def sharpTree_m3 : String := "."
theorem sharpCase_m3 : validate (reject profile (some (-3))) sharpTree_m3 = true := by decide +kernel
def sharpTree_m2 : String := "."
theorem sharpCase_m2 : validate (reject profile (some (-2))) sharpTree_m2 = true := by decide +kernel
def sharpTree_m1 : String := "."
theorem sharpCase_m1 : validate (reject profile (some (-1))) sharpTree_m1 = true := by decide +kernel
def sharpTree_p1 : String := "."
theorem sharpCase_p1 : validate (reject profile (some (1))) sharpTree_p1 = true := by decide +kernel
def sharpTree_p2 : String := "."
theorem sharpCase_p2 : validate (reject profile (some (2))) sharpTree_p2 = true := by decide +kernel
def sharpTree_p3 : String := "."
theorem sharpCase_p3 : validate (reject profile (some (3))) sharpTree_p3 = true := by decide +kernel
def sharpTree_p4 : String := "LR....."
theorem sharpCase_p4 : validate (reject profile (some (4))) sharpTree_p4 = true := by decide +kernel
def sharpTree_p5 : String := "."
theorem sharpCase_p5 : validate (reject profile (some (5))) sharpTree_p5 = true := by decide +kernel
def sharpTree_p6 : String := "L..."
theorem sharpCase_p6 : validate (reject profile (some (6))) sharpTree_p6 = true := by decide +kernel
def sharpTree_p7 : String := "LRL.RRL............"
theorem sharpCase_p7 : validate (reject profile (some (7))) sharpTree_p7 = true := by decide +kernel
def sharpTree_p8 : String := "LRLR.L....RRL............"
theorem sharpCase_p8 : validate (reject profile (some (8))) sharpTree_p8 = true := by decide +kernel
def sharpTree_p9 : String := "LRLR.LRL........RRLR..L.RL................."
theorem sharpCase_p9 : validate (reject profile (some (9))) sharpTree_p9 = true := by decide +kernel
def sharpTree_p10 : String := "LRLR.LRL..R.L.........RRLR..L.RL................."
theorem sharpCase_p10 : validate (reject profile (some (10))) sharpTree_p10 = true := by decide +kernel
def sharpTree_p11 : String := "LRLR.LRL..R.LRL.R.L...............RRLR..L.RLR.L.RL......................."
theorem sharpCase_p11 : validate (reject profile (some (11))) sharpTree_p11 = true := by decide +kernel
def sharpTree_p12 : String := "LRLR.LRL..R.LRL.R.L...............RRLR..L.RLR.L.RL......................."
theorem sharpCase_p12 : validate (reject profile (some (12))) sharpTree_p12 = true := by decide +kernel
def sharpTree_p13 : String := "LRLR.LRL..R.LRL.R.LRL.R....................RRLR..L.RLR.L.RLR.L.........................."
theorem sharpCase_p13 : validate (reject profile (some (13))) sharpTree_p13 = true := by decide +kernel
def sharpTree_p14 : String := "LRLR.LRL..R.LRL.R.LRL.R....................RRLR..L.RLR.L.RLR.L..RL............................"
theorem sharpCase_p14 : validate (reject profile (some (14))) sharpTree_p14 = true := by decide +kernel
def sharpTree_p15 : String := "LRLR.LRL..R.LRL.R.LRL.R....................RRLR..L.RLR.L.RLR.L..RLR.L..............................."
theorem sharpCase_p15 : validate (reject profile (some (15))) sharpTree_p15 = true := by decide +kernel
def sharpTree_p16 : String := "LRLR.LRL..R.LRL.R.LRL.R....................RRLR..L.RLR.L.RLR.L..RLR.LL................................."
theorem sharpCase_p16 : validate (reject profile (some (16))) sharpTree_p16 = true := by decide +kernel
def sharpTree_p17 : String := "LRLR.LRL..R.LRL.R.LRL.R....................RRLR..L.RLR.L.RLR.L..RLR.LLRL.R......................................"
theorem sharpCase_p17 : validate (reject profile (some (17))) sharpTree_p17 = true := by decide +kernel
def sharpTree_p18 : String := "LRLR.LRL..R.LRL.R.LRL.R....................RRLR..L.RLR.L.RLR.L..RLR.LLRL.R...R.RL.R..L..RRLRL................................................."
theorem sharpCase_p18 : validate (reject profile (some (18))) sharpTree_p18 = true := by decide +kernel
#print axioms sharpCase_plusBulk
#print axioms sharpCase_minusBulk
end Berstein.OutwardGuard
