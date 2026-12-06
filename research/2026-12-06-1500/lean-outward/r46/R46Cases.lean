import OutwardGuard
namespace Berstein.R46Guard
open Berstein.OutwardGuard
open Berstein.GuardCases
set_option maxRecDepth 6000
set_option maxHeartbeats 0
def profile : Profile := ⟨[1,1,1,3,2,1], [1,2,1,3,3,1], [[1,3,1,3],[3,1,3,1],[2,1,3,1,2],[3,1,1,1,3,1,2,1,3],[3,1,2,1,3,1,1,1,3],[1,3,1,2,1,2,1,3,1]], 218683839403/50000000000⟩
def tree_plusBulk : String := "LRLR.LRL..R.LRL.R..LR.L.R..LL..RRL...L...L.L.R...R.R..LL..RRL...L...L.L.R...R.R..............................RRLR..L.RLR.L..RL.R.L..RR..LLR...R...R.R.L...L.L..RR..LLR...R...R.R.L...L.L...................................."
theorem case_plusBulk : checked profile 32 none tree_plusBulk = true := by decide +kernel
#print axioms case_plusBulk
def tree_minusBulk : String := "LRLR.LRL..R.LRL.R..LR.L.R..LL..RRL...L...L.L.R...R.R..LL..RRL...L...L.L.R...R.R..............................RRLR..L.RLR.L..RL.R.L..RR..LLR...R...R.R.L...L.L..RR..LLR...R...R.R.L...L.L...................................."
theorem case_minusBulk : checked (reversed profile) 32 none tree_minusBulk = true := by decide +kernel
#print axioms case_minusBulk
def tree_m32 : String := "LRLR.LRL..R.LRL.R..LR.L.R..LL..RRL...L...L.L.R...R.R..LL..RRL...L...L.L.R...R.R..............................RRLR..L.RLR.L..RL.R.L..RR..LLR...R...R.R.L...L.L..RR..LLR...R...R.R.L...L.L...................................."
theorem case_m32 : checked profile 32 (some (-32)) tree_m32 = true := by decide +kernel
#print axioms case_m32
def tree_m31 : String := "LRLR.LRL..R.LRL.R..LR.L.R..LL..RRL...L...L.L.R...R.R..LL..RRL...L...L.L.R...R.R..............................RRLR..L.RLR.L..RL.R.L..RR..LLR...R...R.R.L...L.L..RR..LLR...R...R.R.L...L.L...................................."
theorem case_m31 : checked profile 32 (some (-31)) tree_m31 = true := by decide +kernel
#print axioms case_m31
def tree_m30 : String := "LRLR.LRL..R.LRL.R..LR.L.R..LL..RRL...L...L.L.R...R.R..LL..RRL...L...L.L.R...R.R..............................RRLR..L.RLR.L..RL.R.L..RR..LLR...R...R.R.L...L.L..RR..LLR...R...R.R.L...L.L...................................."
theorem case_m30 : checked profile 32 (some (-30)) tree_m30 = true := by decide +kernel
#print axioms case_m30
def tree_m29 : String := "LRLR.LRL..R.LRL.R..LR.L.R..LL..RRL...L...L.L.R...R.R..LL..RRL...L...L.L.R...R.R..............................RRLR..L.RLR.L..RL.R.L..RR..LLR...R...R.R.L...L.L..RR..LLR...R...R.R.L...L.L...................................."
theorem case_m29 : checked profile 32 (some (-29)) tree_m29 = true := by decide +kernel
#print axioms case_m29
def tree_m28 : String := "LRLR.LRL..R.LRL.R..LR.L.R..LL..RRL...L...L.L.R...R.R..LL..RRL...L...L.L.R...R.R..............................RRLR..L.RLR.L..RL.R.L..RR..LLR...R...R.R.L...L.L..RR..LLR...R...R.R.L...L.L...................................."
theorem case_m28 : checked profile 32 (some (-28)) tree_m28 = true := by decide +kernel
#print axioms case_m28
def tree_m27 : String := "LRLR.LRL..R.LRL.R..LR.L.R..LL..RRL...L...L.L.R...R.R..LL..RRL...L...L.L.R...R.R..............................RRLR..L.RLR.L..RL.R.L..RR..LLR...R...R.R.L...L.L..RR..LLR...R...R.R.L...L.L...................................."
theorem case_m27 : checked profile 32 (some (-27)) tree_m27 = true := by decide +kernel
#print axioms case_m27
def tree_m26 : String := "LRLR.LRL..R.LRL.R..LR.L.R..LL..RRL...L...L.L.R...R.R..LL..RRL...L...L.L.R...R.R..............................RRLR..L.RLR.L..RL.R.L..RR..LLR...R...R.R.L...L.L..RR..LLR...R...R.R.L...L.L...................................."
theorem case_m26 : checked profile 32 (some (-26)) tree_m26 = true := by decide +kernel
#print axioms case_m26
def tree_m25 : String := "LRLR.LRL..R.LRL.R..LR.L.R..LL..RRL...L...L.L.R...R.R..LL..RRL...L...L.L.R...R.R..............................RRLR..L.RLR.L..RL.R.L..RR..LLR...R...R.R.L...L.L..RR..LLR...R...R.R.L...L.L...................................."
theorem case_m25 : checked profile 32 (some (-25)) tree_m25 = true := by decide +kernel
#print axioms case_m25
def tree_m24 : String := "LRLR.LRL..R.LRL.R..LR.L.R..LL..RRL...L...L.L.R...R.R..LL..RRL...L...L.L.R...R.R..............................RRLR..L.RLR.L..RL.R.L..RR..LLR...R...R.R.L...L.L..RR..LLR...R...R.R.L...L.L...................................."
theorem case_m24 : checked profile 32 (some (-24)) tree_m24 = true := by decide +kernel
#print axioms case_m24
def tree_m23 : String := "LRLR.LRL..R.LRL.R..LR.L.R..LL..RRL...L...L.L.R...R.R..LL..RRL...L...L.L.R...R.R..............................RRLR..L.RLR.L..RL.R.L..RR..LLR...R...R.R.L...L.L..RR..LLR...R...R.R.L...L.L...................................."
theorem case_m23 : checked profile 32 (some (-23)) tree_m23 = true := by decide +kernel
#print axioms case_m23
def tree_m22 : String := "LRLR.LRL..R.LRL.R..LR.L.R..LL..RRL...L...L.L.R...R.R..LL..RRL...L...L.L.R...R.R..............................RRLR..L.RLR.L..RL.R.L..RR..LLR...R...R.R.L...L.L..RR..LLR...R...R.R..................................."
theorem case_m22 : checked profile 32 (some (-22)) tree_m22 = true := by decide +kernel
#print axioms case_m22
def tree_m21 : String := "LRLR.LRL..R.LRL.R..LR.L.R..LL..RRL...L...L.L.R...R.R..LL..RRL...L...L.L.R...R.............................RRLR..L.RLR.L..RL.R.L..RR..LLR...R...R.R.L...L.L..RR..LLR...R...R.................................."
theorem case_m21 : checked profile 32 (some (-21)) tree_m21 = true := by decide +kernel
#print axioms case_m21
def tree_m20 : String := "LRLR.LRL..R.LRL.R..LR.L.R..LL..RRL...L...L.L.R...R.R..LL..RRL..............................RRLR..L.RLR.L..RL.R.L..RR..LLR...R...R.R.L...L.L..RR................................"
theorem case_m20 : checked profile 32 (some (-20)) tree_m20 = true := by decide +kernel
#print axioms case_m20
def tree_m19 : String := "LRLR.LRL..R.LRL.R..LR.L.R..LL..RRL...L...L.L.R...R.R..LL..RR.L.............................RRLR..L.RLR.L..RL.R.L..RR..LLR...R...R.R.L...L.L..RR................................"
theorem case_m19 : checked profile 32 (some (-19)) tree_m19 = true := by decide +kernel
#print axioms case_m19
def tree_m18 : String := "LRLR.LRL..R.LRL.R..LR.L.R..LL..RRL...L...L.L.R...R.R........................RRLR..L.RLR.L..RL.R.L..RR..LLR...R...R.R............................."
theorem case_m18 : checked profile 32 (some (-18)) tree_m18 = true := by decide +kernel
#print axioms case_m18
def tree_m17 : String := "LRLR.LRL..R.LRL.R..LR.L.R..LL..RRL...L...L.L.R...R.......................RRLR..L.RLR.L..RL.R.L..RR..LLR...R...R............................"
theorem case_m17 : checked profile 32 (some (-17)) tree_m17 = true := by decide +kernel
#print axioms case_m17
def tree_m16 : String := "LRLR.LRL..R.LRL.R..LR.L.R..LL..RRL........................RRLR..L.RLR.L..RL.R.L..RR.........................."
theorem case_m16 : checked profile 32 (some (-16)) tree_m16 = true := by decide +kernel
#print axioms case_m16
def tree_m15 : String := "LRLR.LRL..R.LRL.R..LR.L.R..LL..RR.L.......................RRLR..L.RLR.L..RL.R.L..RR.........................."
theorem case_m15 : checked profile 32 (some (-15)) tree_m15 = true := by decide +kernel
#print axioms case_m15
def tree_m14 : String := "LRLR.LRL..R.LRL.R..LR.L.R..................RRLR..L.RLR.L..RL.R......................."
theorem case_m14 : checked profile 32 (some (-14)) tree_m14 = true := by decide +kernel
#print axioms case_m14
def tree_m13 : String := "LRLR.LRL..R.LRL.R..LR................RRLR..L.RLR.L..RL.R.L..R........................"
theorem case_m13 : checked profile 32 (some (-13)) tree_m13 = true := by decide +kernel
#print axioms case_m13
def tree_m12 : String := "LRLR.LRL..R.LRL.R..............RRLR..L.RLR..................."
theorem case_m12 : checked profile 32 (some (-12)) tree_m12 = true := by decide +kernel
#print axioms case_m12
def tree_m11 : String := "LRLR.LRL..R.LRL.R..............RRLR..L.RLR.L..R...................."
theorem case_m11 : checked profile 32 (some (-11)) tree_m11 = true := by decide +kernel
#print axioms case_m11
def tree_m10 : String := "LRLR.LRL..R........RRLR.............."
theorem case_m10 : checked profile 32 (some (-10)) tree_m10 = true := by decide +kernel
#print axioms case_m10
def tree_m9 : String := "LRLR.LRL..R.LR...........RRLR.............."
theorem case_m9 : checked profile 32 (some (-9)) tree_m9 = true := by decide +kernel
#print axioms case_m9
def tree_m8 : String := "LRLR...RR.........."
theorem case_m8 : checked profile 32 (some (-8)) tree_m8 = true := by decide +kernel
#print axioms case_m8
def tree_m7 : String := "LRLR.LR......R........"
theorem case_m7 : checked profile 32 (some (-7)) tree_m7 = true := by decide +kernel
#print axioms case_m7
def tree_m6 : String := "."
theorem case_m6 : checked profile 32 (some (-6)) tree_m6 = true := by decide +kernel
#print axioms case_m6
def tree_m5 : String := "."
theorem case_m5 : checked profile 32 (some (-5)) tree_m5 = true := by decide +kernel
#print axioms case_m5
def tree_m4 : String := "L..."
theorem case_m4 : checked profile 32 (some (-4)) tree_m4 = true := by decide +kernel
#print axioms case_m4
def tree_m3 : String := "."
theorem case_m3 : checked profile 32 (some (-3)) tree_m3 = true := by decide +kernel
#print axioms case_m3
def tree_m2 : String := "."
theorem case_m2 : checked profile 32 (some (-2)) tree_m2 = true := by decide +kernel
#print axioms case_m2
def tree_m1 : String := "."
theorem case_m1 : checked profile 32 (some (-1)) tree_m1 = true := by decide +kernel
#print axioms case_m1
def tree_p1 : String := "."
theorem case_p1 : checked profile 32 (some (1)) tree_p1 = true := by decide +kernel
#print axioms case_p1
def tree_p2 : String := "."
theorem case_p2 : checked profile 32 (some (2)) tree_p2 = true := by decide +kernel
#print axioms case_p2
def tree_p3 : String := "."
theorem case_p3 : checked profile 32 (some (3)) tree_p3 = true := by decide +kernel
#print axioms case_p3
def tree_p4 : String := "LR....."
theorem case_p4 : checked profile 32 (some (4)) tree_p4 = true := by decide +kernel
#print axioms case_p4
def tree_p5 : String := "L..."
theorem case_p5 : checked profile 32 (some (5)) tree_p5 = true := by decide +kernel
#print axioms case_p5
def tree_p6 : String := "."
theorem case_p6 : checked profile 32 (some (6)) tree_p6 = true := by decide +kernel
#print axioms case_p6
def tree_p7 : String := "LRL......."
theorem case_p7 : checked profile 32 (some (7)) tree_p7 = true := by decide +kernel
#print axioms case_p7
def tree_p8 : String := "LRLR.L.........."
theorem case_p8 : checked profile 32 (some (8)) tree_p8 = true := by decide +kernel
#print axioms case_p8
def tree_p9 : String := "LRLR.LRL..R.L.........RRLR..L.............."
theorem case_p9 : checked profile 32 (some (9)) tree_p9 = true := by decide +kernel
#print axioms case_p9
def tree_p10 : String := "LRLR.LRL........RRLR..L.............."
theorem case_p10 : checked profile 32 (some (10)) tree_p10 = true := by decide +kernel
#print axioms case_p10
def tree_p11 : String := "LRLR.LRL..R.LRL.............RRLR..L.RLR.L..RL......................"
theorem case_p11 : checked profile 32 (some (11)) tree_p11 = true := by decide +kernel
#print axioms case_p11
def tree_p12 : String := "LRLR.LRL..R.LRL.............RRLR..L.RLR.L...................."
theorem case_p12 : checked profile 32 (some (12)) tree_p12 = true := by decide +kernel
#print axioms case_p12
def tree_p13 : String := "LRLR.LRL..R.LRL.R..LR.L.................RRLR..L.RLR.L..RL......................"
theorem case_p13 : checked profile 32 (some (13)) tree_p13 = true := by decide +kernel
#print axioms case_p13
def tree_p14 : String := "LRLR.LRL..R.LRL.R..LR.L.................RRLR..L.RLR.L..RL.R.L........................"
theorem case_p14 : checked profile 32 (some (14)) tree_p14 = true := by decide +kernel
#print axioms case_p14
def tree_p15 : String := "LRLR.LRL..R.LRL.R..LR.L.R..LL..RRL...L...L......................RRLR..L.RLR.L..RL.R.L..RR..LL..R.R.L...L............................."
theorem case_p15 : checked profile 32 (some (15)) tree_p15 = true := by decide +kernel
#print axioms case_p15
def tree_p16 : String := "LRLR.LRL..R.LRL.R..LR.L.R..LL....................RRLR..L.RLR.L..RL.R.L..RR..LLR.............................."
theorem case_p16 : checked profile 32 (some (16)) tree_p16 = true := by decide +kernel
#print axioms case_p16
def tree_p17 : String := "LRLR.LRL..R.LRL.R..LR.L.R..LL..RRL...L...L......................RRLR..L.RLR.L..RL.R.L..RR..LLR...R...R.R.L...L............................."
theorem case_p17 : checked profile 32 (some (17)) tree_p17 = true := by decide +kernel
#print axioms case_p17
def tree_p18 : String := "LRLR.LRL..R.LRL.R..LR.L.R..LL..RRL...L...L.L.......................RRLR..L.RLR.L..RL.R.L..RR..LLR...R...R.R.L...L.L.............................."
theorem case_p18 : checked profile 32 (some (18)) tree_p18 = true := by decide +kernel
#print axioms case_p18
def tree_p19 : String := "LRLR.LRL..R.LRL.R..LR.L.R..LL..RRL...L...L.L.R...R.R..LL..RRL...L...L............................RRLR..L.RLR.L..RL.R.L..RR..LLR...R...R.R.L...L.L..RR..LL..R.R.L...L..................................."
theorem case_p19 : checked profile 32 (some (19)) tree_p19 = true := by decide +kernel
#print axioms case_p19
def tree_p20 : String := "LRLR.LRL..R.LRL.R..LR.L.R..LL..RRL...L...L.L.R...R.R..LL..........................RRLR..L.RLR.L..RL.R.L..RR..LLR...R...R.R.L...L.L..RR..LLR...................................."
theorem case_p20 : checked profile 32 (some (20)) tree_p20 = true := by decide +kernel
#print axioms case_p20
def tree_p21 : String := "LRLR.LRL..R.LRL.R..LR.L.R..LL..RRL...L...L.L.R...R.R..LL..RRL...L...L............................RRLR..L.RLR.L..RL.R.L..RR..LLR...R...R.R.L...L.L..RR..LLR...R...R.R.L...L..................................."
theorem case_p21 : checked profile 32 (some (21)) tree_p21 = true := by decide +kernel
#print axioms case_p21
def tree_p22 : String := "LRLR.LRL..R.LRL.R..LR.L.R..LL..RRL...L...L.L.R...R.R..LL..RRL...L...L.L.............................RRLR..L.RLR.L..RL.R.L..RR..LLR...R...R.R.L...L.L..RR..LLR...R...R.R.L...L.L...................................."
theorem case_p22 : checked profile 32 (some (22)) tree_p22 = true := by decide +kernel
#print axioms case_p22
def tree_p23 : String := "LRLR.LRL..R.LRL.R..LR.L.R..LL..RRL...L...L.L.R...R.R..LL..RRL...L...L.L.R...R.R..............................RRLR..L.RLR.L..RL.R.L..RR..LLR...R...R.R.L...L.L..RR..LLR...R...R.R.L...L.L...................................."
theorem case_p23 : checked profile 32 (some (23)) tree_p23 = true := by decide +kernel
#print axioms case_p23
def tree_p24 : String := "LRLR.LRL..R.LRL.R..LR.L.R..LL..RRL...L...L.L.R...R.R..LL..RRL...L...L.L.R...R.R..............................RRLR..L.RLR.L..RL.R.L..RR..LLR...R...R.R.L...L.L..RR..LLR...R...R.R.L...L.L...................................."
theorem case_p24 : checked profile 32 (some (24)) tree_p24 = true := by decide +kernel
#print axioms case_p24
def tree_p25 : String := "LRLR.LRL..R.LRL.R..LR.L.R..LL..RRL...L...L.L.R...R.R..LL..RRL...L...L.L.R...R.R..............................RRLR..L.RLR.L..RL.R.L..RR..LLR...R...R.R.L...L.L..RR..LLR...R...R.R.L...L.L...................................."
theorem case_p25 : checked profile 32 (some (25)) tree_p25 = true := by decide +kernel
#print axioms case_p25
def tree_p26 : String := "LRLR.LRL..R.LRL.R..LR.L.R..LL..RRL...L...L.L.R...R.R..LL..RRL...L...L.L.R...R.R..............................RRLR..L.RLR.L..RL.R.L..RR..LLR...R...R.R.L...L.L..RR..LLR...R...R.R.L...L.L...................................."
theorem case_p26 : checked profile 32 (some (26)) tree_p26 = true := by decide +kernel
#print axioms case_p26
def tree_p27 : String := "LRLR.LRL..R.LRL.R..LR.L.R..LL..RRL...L...L.L.R...R.R..LL..RRL...L...L.L.R...R.R..............................RRLR..L.RLR.L..RL.R.L..RR..LLR...R...R.R.L...L.L..RR..LLR...R...R.R.L...L.L...................................."
theorem case_p27 : checked profile 32 (some (27)) tree_p27 = true := by decide +kernel
#print axioms case_p27
def tree_p28 : String := "LRLR.LRL..R.LRL.R..LR.L.R..LL..RRL...L...L.L.R...R.R..LL..RRL...L...L.L.R...R.R..............................RRLR..L.RLR.L..RL.R.L..RR..LLR...R...R.R.L...L.L..RR..LLR...R...R.R.L...L.L...................................."
theorem case_p28 : checked profile 32 (some (28)) tree_p28 = true := by decide +kernel
#print axioms case_p28
def tree_p29 : String := "LRLR.LRL..R.LRL.R..LR.L.R..LL..RRL...L...L.L.R...R.R..LL..RRL...L...L.L.R...R.R..............................RRLR..L.RLR.L..RL.R.L..RR..LLR...R...R.R.L...L.L..RR..LLR...R...R.R.L...L.L...................................."
theorem case_p29 : checked profile 32 (some (29)) tree_p29 = true := by decide +kernel
#print axioms case_p29
def tree_p30 : String := "LRLR.LRL..R.LRL.R..LR.L.R..LL..RRL...L...L.L.R...R.R..LL..RRL...L...L.L.R...R.R..............................RRLR..L.RLR.L..RL.R.L..RR..LLR...R...R.R.L...L.L..RR..LLR...R...R.R.L...L.L...................................."
theorem case_p30 : checked profile 32 (some (30)) tree_p30 = true := by decide +kernel
#print axioms case_p30
def tree_p31 : String := "LRLR.LRL..R.LRL.R..LR.L.R..LL..RRL...L...L.L.R...R.R..LL..RRL...L...L.L.R...R.R..............................RRLR..L.RLR.L..RL.R.L..RR..LLR...R...R.R.L...L.L..RR..LLR...R...R.R.L...L.L...................................."
theorem case_p31 : checked profile 32 (some (31)) tree_p31 = true := by decide +kernel
#print axioms case_p31
def tree_p32 : String := "LRLR.LRL..R.LRL.R..LR.L.R..LL..RRL...L...L.L.R...R.R..LL..RRL...L...L.L.R...R.R..............................RRLR..L.RLR.L..RL.R.L..RR..LLR...R...R.R.L...L.L..RR..LLR...R...R.R.L...L.L...................................."
theorem case_p32 : checked profile 32 (some (32)) tree_p32 = true := by decide +kernel
#print axioms case_p32
end Berstein.R46Guard
