from pathlib import Path
import json
from itertools import chain

g = json.loads(Path("tag-trace-table.json").read_text())
rows = []
for key, group in sorted(g.items(), key=lambda it: int(it[0])):
    for state, e, child, ext, _, (pre, per), (lo, hi) in group:
        def word(s):
            return "["+",".join(s)+"]"
        rows.append(f"  ⟨{state},{e},{child},{key},{word(ext)},{word(pre)},{word(per)},{lo},{hi}⟩")
p=Path("Mixed39TagTable.lean")
p.write_text("""import Mathlib.Data.List.Basic

namespace Berstein.Mixed39.TagTable

structure Row where
  state : Nat
  extensionIndex : Nat
  child : Nat
  tag : Nat
  word : List Nat
  preperiod : List Nat
  period : List Nat
  derivativeLo : Nat
  derivativeHi : Nat
  deriving DecidableEq

def rows : List Row := [
""" + ",\n".join(rows) + """
]

structure Matrix where
  a : Nat
  b : Nat
  c : Nat
  d : Nat
  deriving DecidableEq

def foldMatrix (w : List Nat) : Matrix :=
  w.foldl (fun m x => ⟨m.b,m.a + x*m.b,m.d,m.c + x*m.d⟩) ⟨1,0,0,1⟩

def traceClass : Nat → Option (Nat × Nat)
  | 9 => some (1,232)
  | 24 => some (1,38)
  | 28 => some (2,1442)
  | _ => none

def powerWord (k : Nat) (w : List Nat) : List Nat :=
  (List.replicate k w).flatten

def traceOK (k T : Nat) (r : Row) : Prop :=
  let m := foldMatrix r.word
  r.preperiod = [] ∧ r.period ≠ [] ∧ r.word = powerWord k r.period ∧
  m.a*m.d = m.b*m.c+1 ∧ m.a+m.d = T ∧ m.a < m.d

def shapeKey (r : Row) : Nat × Nat × List Nat × List Nat :=
  let m := foldMatrix r.word
  (m.c,m.d,r.preperiod,r.period)

def keyFor (tag : Nat) := (rows.find? fun r => r.tag == tag).map shapeKey

def classified (r : Row) : Prop :=
  if r.tag = 1 then r.word = []
  else match traceClass r.tag with
    | some (k,T) => traceOK k T r
    | none => keyFor r.tag = some (shapeKey r)

instance (r : Row) : Decidable (classified r) := by
  unfold classified traceOK
  split <;> try infer_instance
  split <;> infer_instance

set_option maxRecDepth 8000 in
set_option maxHeartbeats 0 in
theorem table_checked : rows.all (fun r => decide (classified r)) = true := by decide

theorem classified_of_mem {r : Row} (h : r ∈ rows) : classified r :=
  of_decide_eq_true (List.all_eq_true.mp table_checked r h)

theorem same_syntactic_key {r s : Row} (hr : r ∈ rows) (hs : s ∈ rows)
    (htag : r.tag = s.tag) (hunit : r.tag ≠ 1) (htrace : traceClass r.tag = none) :
    shapeKey r = shapeKey s := by
  have h := classified_of_mem hr
  have h' := classified_of_mem hs
  have hunit' : s.tag ≠ 1 := by simpa only [← htag] using hunit
  have htrace' : traceClass s.tag = none := by simpa only [← htag] using htrace
  simp only [classified, if_neg hunit, htrace] at h
  simp only [classified, if_neg hunit', htrace'] at h'
  rw [htag, h'] at h
  exact (Option.some.inj h).symm

#print axioms table_checked
#print axioms same_syntactic_key
end Berstein.Mixed39.TagTable
""")
