import Mixed39BoundPilot

namespace Berstein.Mixed39.Grouped.FullPilot
open Berstein.GraphCertificate
set_option maxHeartbeats 0
set_option maxRecDepth 32768

/-- The actual 17 raw 0/1 source rows, in the same order as the address list.
The source file is regenerated from the pinned flat bitmap before elaboration. -/
def rawPayload : ByteArray := (include_str "pilot-mask-rows.raw").toUTF8

def packedOffsetsInput : Input := { localInput with bins := 1 }

def packedOffsets : List MaskRow :=
  rows.zipIdx.map fun (r,i) => { geometry := i, bin := 0, mask := r.mask }

theorem raw_slice_size : rawPayload.size = 544 := by decide +kernel

/-- Recheck the extracted actual raw bytes before using the packed row masks.
Checking that the extraction agrees with its original addresses is separate;
CheckActualPilot reads and compares those bytes from the whole original file. -/
theorem raw_slice_decodes : packedOffsets.all (checkMaskRow packedOffsetsInput rawPayload) = true := by
  decide +kernel

#print axioms raw_slice_decodes
end Berstein.Mixed39.Grouped.FullPilot
