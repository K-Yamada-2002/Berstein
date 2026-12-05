import W13DepthOnly
import GuardWitnessBridge

namespace Berstein.FastGuard
open Berstein.GuardCases

/-- A passing witness for the same W13 bulk guard, whose parser and
arithmetic are proved, without evaluating a giant literal string equality. -/
theorem w13_bulk_witness : ∃ enc, replay w13 none enc = true :=
  exists_receipt_of_tree w13 none bulkC bulkBound bulkC_ok

#print axioms w13_bulk_witness
end Berstein.FastGuard
