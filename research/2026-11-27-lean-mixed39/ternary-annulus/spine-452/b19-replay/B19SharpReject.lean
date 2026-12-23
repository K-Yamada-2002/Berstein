import B19SharpBulk

namespace Berstein.B19Sharp
open Berstein.OutwardGuard
set_option maxRecDepth 9000
set_option maxHeartbeats 0

/-- The same finite tree is not a certificate for a rational bound at all
positions. Its exceptional alternatives cannot be erased. -/
theorem omitted_exact_branch_rejected :
    validate (reject testProfile none) fw = false := by decide +kernel
#print axioms omitted_exact_branch_rejected
end Berstein.B19Sharp
