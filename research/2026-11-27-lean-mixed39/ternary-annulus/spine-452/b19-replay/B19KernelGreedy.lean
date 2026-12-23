import B19SharpBase

namespace Berstein.B19Sharp
open Berstein.OutwardGuard (reversed)
set_option maxRecDepth 9000
set_option maxHeartbeats 0

theorem inwardOK : SecondGuard.greedyReceipt (reversed profile) inwardLabel = true := by decide +kernel
theorem outwardOK : SecondGuard.greedyReceipt profile commonLabel = true := by decide +kernel

#print axioms inwardOK
#print axioms outwardOK
end Berstein.B19Sharp
