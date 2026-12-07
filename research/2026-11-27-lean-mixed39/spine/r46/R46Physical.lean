import R46Guard
import R46RootData

namespace Berstein.R46Guard
open Berstein.DirectChart

theorem physical_checked : ready profile R46RootData.chart0 = true := by decide +kernel

theorem height_range_checked :
    (inner R46RootData.chart0).lo ≤ R46RootData.span.lo ∧
      R46RootData.span.hi ≤ (inner R46RootData.chart0).hi := by decide +kernel

theorem physical_erasure_rejected :
    ready profile { R46RootData.chart0 with
      bits := R46RootData.chart0.bits.set 17 false } = false := by decide +kernel

#print axioms physical_checked
#print axioms height_range_checked
#print axioms physical_erasure_rejected
end Berstein.R46Guard
