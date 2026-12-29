# R13 ternary-root bridge to the earlier Lean numerical range

The already independently verified uniform R13 table of round 34 is
unchanged. This package checks one additional physical root, allowing
fixed noncentral 3s inside the outward prefixes. It is not a new
leftmost numerical endpoint or a Lean proof.

- Prefixes `112121` and `12133`, read outward from the central 3.
- Frozen row 353477, closed normalized band [36,194]/208.
- Exact guaranteed physical endpoints in receipt.json; inward-rounded
  18-digit interval **[4.311796304737024155, 4.312217420653900640]**.
- Strictly overlaps both the old R13 upper bound 4.311815649256002567
  and the existing Lean span lower bound 4.3118997824499431300111733.
  When the R13 table and guards are formalized, this supplies the
  otherwise missing numerical connection; no statement that Lean
  already verifies this root or R13 is made.

The numerical search allowed ternary instead of only binary fixed
prefixes, recursively subdividing either arm when their physical
auxiliary hulls could meet the target. The found root is checked
exactly. At each side, the actual suffix language and the chart are
compared by a full finite product. The old and new greedy streams
agree until paired-state/parity repeats, proving equality of the
actual and auxiliary hull extrema as in the original R13 audit.
The exact continuant shape, ratio bin, orientation and frozen row
band are checked. The old R13 local-cover proof and aux-chart audit
apply without modification.

For the noncentral guard, the two fixed prefixes may now have
internal digits 3. Every digit 1 or 2 has height at most 18/5.
At the two fixed 3s in `12133` (zero-based outward indices 3,4),
the external CF term is bounded by applying its fixed remaining
prefix to the actual tail hull, and the inward term by applying the
reversed preceding prefix, then the center digit 3, to the other
arm's physical hull. Exact rational upper bounds are about 4.041845082
and 4.042549491, respectively. They lie strictly below the new root
lower endpoint. Beyond either fixed prefix, replace the central
exterior by all-2 padding: the finite suffix automaton product proves
identical future language after padding, so the global raw R13 cap
computed from all legal bilateral windows applies to the padded
sequence. The same signed CF contraction argument as the existing
R13 proof gives upper bounds about 4.311767944 and 4.311708151.
For even prefix length the first difference is nonpositive, and
a positive difference at the next position has contracted by at
least the factor 16/25. The rest of the contraction and padding
argument is exactly the old R13 proof. Thus all noncentral positions
are strictly below the marked height, and the concatenation/gluing
argument again gives both L and M. The language is reversal invariant
and every suffix reaches the all-2 hub (independent literal check).

## Reproduction

In the parent directory `research/2026-12-28-r13-closed`, reconstruct
the public frozen mask according to its README. Then run:

```sh
python3 -BS ternary-bridge/audit.py rows.round34 | diff -u ternary-bridge/receipt.json -
```

The audit rehashes the mask and independently recomputes the raw cap,
root rational enclosures, language product, padding equivalence, and
the exact inequalities including overlap. The parent proof's separate
full local-cover replay remains the source of the closed-cover
certificate; no rerun or change of the table is required here.
