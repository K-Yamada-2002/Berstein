import AdaptiveMaskData

namespace Berstein.AdaptiveQuarter
set_option maxRecDepth 50000
set_option maxHeartbeats 12000000

/-- Row-address rule for the packed negative-bin table, with the
    reciprocal side permutation for an originally nonnegative bin. -/
def packedOffset (lg rg : ℕ) (k : ℤ) : Option ℕ :=
  if lg < 56 ∧ rg < 56 ∧ -155 ≤ k ∧ k < 155 then
    let (g,h,b) := if k < 0 then (lg,rg,k) else (rg,lg,-1-k)
    some (8 * ((g*56+h)*155+(155+b).toNat))
  else none

def readWordLE (bs : List ℕ) : Option ℕ :=
  if bs.length = 8 ∧ bs.all (fun b => decide (b < 256)) = true then
    some (bs.foldr (fun b n => b + 256*n) 0)
  else none

def readMask (input : ℕ → Option (List ℕ)) (lg rg : ℕ) (k : ℤ) : Option ℕ := do
  let o ← packedOffset lg rg k
  let bs ← input o
  readWordLE bs

def sampleByteSource (o : ℕ) : Option (List ℕ) :=
  (sampleMaskBytes.find? (fun x => x.1 == o)).map Prod.snd

def Hop.bytesCheck (input : ℕ → Option (List ℕ)) (h : Hop) : Bool :=
  (List.range h.masks.length).all fun i =>
    decide (readMask input h.lg h.rg (h.a+i) = h.masks[i]?)

theorem bytesCheck_sound {input : ℕ → Option (List ℕ)} {h : Hop}
    (hc : h.bytesCheck input = true) {i : ℕ} (hi : i < h.masks.length) :
    readMask input h.lg h.rg (h.a+i) = some (h.masks.get ⟨i,hi⟩) := by
  have h := of_decide_eq_true ((List.all_eq_true.mp hc) i (List.mem_range.mpr hi))
  simpa only [List.getElem?_eq_getElem hi, List.get_eq_getElem] using h

theorem actual_sample_bytes :
    samples.all (fun p => p.hops.all (Hop.bytesCheck sampleByteSource)) = true := by decide +kernel

theorem sample_masks_from_bytes {p : Piece} (hp : p ∈ samples) {h : Hop} (hh : h ∈ p.hops)
    {i : ℕ} (hi : i < h.masks.length) :
    readMask sampleByteSource h.lg h.rg (h.a+i) = some (h.masks.get ⟨i,hi⟩) :=
  bytesCheck_sound ((List.all_eq_true.mp ((List.all_eq_true.mp actual_sample_bytes) p hp)) h hh) hi

def corruptByteSource (o : ℕ) : Option (List ℕ) :=
  (sampleByteSource o).map (fun w => if o = 22776 then w.reverse else w)

theorem corrupt_endian_reject :
    samples.all (fun p => p.hops.all (Hop.bytesCheck corruptByteSource)) = false := by
  decide +kernel

theorem reciprocal_index_check :
    packedOffset 18 0 97 = some 22776 ∧ packedOffset 0 18 (-98) = some 22776 ∧
    packedOffset 18 0 155 = none := by decide +kernel

#print axioms sample_masks_from_bytes
#print axioms corrupt_endian_reject
#print axioms reciprocal_index_check
end Berstein.AdaptiveQuarter
