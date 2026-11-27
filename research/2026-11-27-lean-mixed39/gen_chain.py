"""Translate an immutable #39 root-chain JSON into Lean source (no generated proofs)."""
import json
import hashlib
from pathlib import Path
import re
from fractions import Fraction
raw = Path("grouped-roots.json").read_bytes()
EXPECTED = "62d69d1ac23f53f3ac8d9be60d5cc649adc43f7ff7fc48b98671db492b7dfc5a"
assert hashlib.sha256(raw).hexdigest() == EXPECTED, "wrong #39 chain source"
data = json.loads(raw)
assert data["guard_floor"] == "1751/400" and data["upper"] == "444537/100000"
rows = data["chain"]
assert len(rows) == 49
def rat(s):
    q = Fraction(s)
    assert q > 0
    return f"({q.numerator} / {q.denominator})"
def digits(s):
    assert re.fullmatch("[123]+", s)
    return "[" + ", ".join(s) + "]"
lines = []
for lo, hi, l, r, g, k, start, off, end in rows:
    assert all(type(v) is int for v in (g,k,start,off,end))
    assert 0 <= start <= end < 32 and 0 <= g < 676 and -140 <= k <= 140 and off >= 0
    lines.append(f"  ⟨⟨{rat(lo)}, {rat(hi)}⟩, {digits(l)}, {digits(r)}, {g}, ({k}), {start}, {off}, {end}⟩")
out = """import Berstein.FiniteCover
import Mathlib.Data.Rat.Cast.Order

/-!
# Exact rational splice-chain certificate for Berstein #39

This does NOT assert that roots represent actual spectrum intervals.
It proves that the archived rational bands, as given, cover the target exactly,
and verifies prefix-family and offset metadata. Physical graft and successor
closure remain distinct formalization obligations.
-/
namespace Berstein.Mixed39
open Berstein.FiniteCover
set_option maxRecDepth 8192
set_option maxHeartbeats 4000000

structure RootRow where
  interval : Interval ℚ
  left : List Nat
  right : List Nat
  geometry : Nat
  ratioBin : Int
  firstType : Nat
  offset : Nat
  lastType : Nat
  deriving DecidableEq, Repr

private def rationalLe (a b : ℚ) : Bool := decide (a ≤ b)

-- The root families are read outward from the marked 3.
def family (l r : List Nat) : Bool :=
  ([1, 2].isPrefixOf l && [1, 2].isPrefixOf r) ||
  ([1, 1].isPrefixOf l && ([1, 3, 2].isPrefixOf r || [1, 3, 3].isPrefixOf r))

def rowMetadata (r : RootRow) : Bool :=
  (family r.left r.right || family r.right r.left) &&
  decide (r.geometry < 676 ∧ -140 ≤ r.ratioBin ∧ r.ratioBin ≤ 140 ∧
    r.firstType ≤ r.lastType ∧ r.lastType < 32 ∧
    r.offset = ((r.geometry * 281 + (r.ratioBin + 140).toNat) * 32 + r.firstType))

-- Stored right-to-left, precisely as in #39's grouped-roots.json, then reversed
-- for the existing finite-cover combinator's left-to-right convention.
def archivedRows : List RootRow := [
"""
out += ",\n".join(lines)
out += """
]

def floor : ℚ := 1751 / 400
def ceiling : ℚ := 444537 / 100000

theorem archived_count : archivedRows.length = 49 := by decide

theorem accepted :
    FiniteCover.check RootRow.interval rationalLe rowMetadata floor ceiling
      archivedRows.reverse = true := by decide +kernel

private theorem eval_le (a b : ℚ) (h : rationalLe a b = true) : (a : ℝ) ≤ (b : ℝ) := by
  have h' : a ≤ b := of_decide_eq_true h
  exact_mod_cast h'

/-- The 49 exact rational intervals cover the entire target over the reals.
This conclusion is purely about the interval data, not membership in a spectrum. -/
theorem covers_target (x : ℝ) (hx : x ∈ Set.Icc (floor : ℝ) (ceiling : ℝ)) :
    ∃ r ∈ archivedRows, rowMetadata r = true ∧
      x ∈ Set.Icc (r.interval.lower : ℝ) (r.interval.upper : ℝ) := by
  obtain ⟨r, hr, hm, hi⟩ := FiniteCover.check_sound RootRow.interval rationalLe rowMetadata
    (fun v : ℚ => (v : ℝ)) eval_le floor ceiling archivedRows.reverse accepted x hx
  exact ⟨r, List.mem_reverse.mp hr, hm, hi⟩

end Berstein.Mixed39

#print axioms Berstein.Mixed39.accepted
#print axioms Berstein.Mixed39.covers_target
"""
Path("Mixed39Chain.lean").write_text(out)
