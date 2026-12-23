import B19GuardBase

namespace Berstein.B19Guard
open Berstein.OutwardGuard
set_option maxHeartbeats 0
set_option maxRecDepth 8000

def tightened := {profile with cap := (4373473241262/1000000000000 : ℚ)}

theorem tighter_bound_rejected : checked tightened 22 none far = false := by decide +kernel

theorem short_radius_rejected : checked profile 5 none far = false := by decide +kernel

#print axioms tighter_bound_rejected
#print axioms short_radius_rejected
end Berstein.B19Guard
