# Exact auxiliary-hull transfer of the Hazel table to the 13-ban language

This is a **conditional local-cover transfer**, not a claimed closed table or spectral interval. The language is Hazel plus `32112131123` and `32113121123`; the exact independent raw-language upper bound and physical root guard are in the R13 audit. The original Hazel chart uses W419/D208, memory 2, suffix split 11/12/21/111, and the optional 23 restriction. The aligned new chart has 46 ordinary states and 10 terminal restrictions.

For a new chart state `i`, let `phi(i)` be its old Hazel state. Use the **old** exact hull endpoints of `phi(i)` as auxiliary endpoints for the new state. The actual new continuation set need only be contained in this interval, not have these endpoints as its own extrema. This containment follows from the language restriction and finite graph morphism. All new ordinary digit edges map to old digit edges; all new zero-digit restrictions map to old terminal restrictions; every new shape interval is contained in the corresponding old shape interval and is preserved by the exact denominator update. Consequently each new digit cylinder is nested within its parent's auxiliary cylinder, using the old exact hull nesting. The new state with the prohibited digit must still have that digit in the **geometry mask** so the verifier does not normalize another branch spuriously to the old endpoint.

The finite table may be copied exactly because W, D, the ratio cuts, orientation and old normalization are identical under `phi`; this copies a candidate mask, not a proof of closure. A fixed local proof accepted on the new graph is a valid conditional covering step in the auxiliary intervals. Iterating a closed accepted table gives nested cylinders along legal new-language paths. The lengths tend to zero on each arm: every step extends at least one positive digit (zero-digit restrictions are terminal and cannot cycle), and an arm with only finitely many positive digits would retain positive length while the other shrinks, violating the positive lower bound on the width ratio. Thus the limiting continued fractions are legal new tails and their sum realizes the selected target. This argument does not require that the auxiliary endpoints themselves be attained in the new language.

The physical pair 1122121 / 1211122 has the same exact extremal tails in both charts and the root ratio and shape coordinates have been independently audited on the actual R13 chart. Hence row 757117, atom 104/208, has the same guarded physical band in both the true-hull and auxiliary-hull charts. The guard remains based on the actual new language, not the old auxiliary hulls.

## Conditional inherited safe rows

Define an all-move safety set S0 by requiring all old zero-digit restriction transitions to have compatible mapped new restrictions, recursively until terminal. For k>0, a state enters Sk if every old positive digit transition is retained, its destination maps to the same old successor and is in S(k-1), and every old zero-digit restriction is retained with mapped destination in Sk (acyclic closure). This deliberately accounts for the terminal menu at depth 8. Every old proof move of total digit length at most 8, including terminal restrictions, is then available from two S8 parent states. Since new shape boxes are subboxes of the old ones, the *old fixed table* closure proof applies locally to those parent rows, **conditioned on the entire copied donor table** remaining available. It cannot be reused automatically after deleting any donor atoms.

The corrected safety census is 40 safe states, not 41 (the initial radius calculation omitted a possible terminal restriction at depth zero). There are 1,340,800 safe parent rows and 1,287,168 potentially affected rows. The initial scan of 1,219,290 older-risk rows was supplemented by all 67,878 additional rows involving state 32, so no row is omitted. Subsequent narrowed tables must verify every affected predecessor; the implementation takes the conservative route of rechecking all nonempty rows.

## Candidate trimming

A failed whole-row sufficient check yields an uncovered residual for a parameter leaf. Remove the atoms intersecting that residual, recheck the entire remaining row, then independently test every removed atom as a singleton against the frozen input donor table. Restore every successful singleton. A passing retained row together with all successful singleton proofs is a finite union of valid local steps. The removed singleton is only a failed sufficient local proof, not necessarily an impossible value. The output mask is a *new candidate*, and the next pass must use it as frozen donor input and recheck all rows (including previously safe ones) until no removals occur. In that event, exact closure plus the separate root/height proof is enough for a theorem. Until then no interval is claimed.

## Reproduction

From this package directory, set `repo` to the Berstein checkout with the original verified Hazel table, and `work` to a fresh writable directory. The 13 words are supplied in `language.json`. Python 3.10+ and C++17/OpenMP are required. The original raw-graph guard checker is in `research/2026-12-26-low-union-guards/audit_literal.py`.

```sh
python3 prepare-aligned.py "$repo" "$work/aligned"
python3 make-root-json.py "$work/aligned"
PYTHONPATH="$repo/research/2026-12-26-low-union-guards" python3 audit-root.py "$work/aligned"
python3 prepare-aux.py "$work/aligned" "$work/aux"
python3 audit-aux.py "$work/aligned" "$work/aux"
python3 radius.py "$work/aligned" "$work/aux"
g++ -O3 -std=c++17 -fopenmp verify-risk.cpp -o "$work/risk"
g++ -O3 -std=c++17 -fopenmp trim.cpp -o "$work/trim"
export HAZEL_GEOMETRY_MASK="$work/aux/geometry" OMP_NUM_THREADS=4
"$work/risk" "$work/aux/chart" "$work/aux/rows" "$work/aux/safe8-corrected.txt" 16 8 0 1 0 > "$work/fail.rows"
RISK_TARGETS="$work/fail.rows" "$work/trim" "$work/aux/chart" "$work/aux/rows" "$work/aux/safe8-corrected.txt" 16 8 0 1 0 > "$work/trim.rows"
python3 apply-trim.py "$work/aux/rows" "$work/trim.rows" "$work/round1.rows"
# After any deletion, recheck ALL nonempty rows, not just the original risk set.
RISK_ONLY_CHANGED=1 RISK_UNFINISHED="$work/unfinished.rows" "$work/trim" "$work/aux/chart" "$work/round1.rows" "$work/aux/safe8-corrected.txt" 16 8 2 1 0 > "$work/round1.trim"
```

The initial corrected risk scan reproduces the union of the two actual tool runs (older 41-state classifier plus 67,878 extra rows). Output order is deterministic. Use `verify-independent.cpp` for a distinct full-table local replay once a candidate has zero deletion; it does not assume the inherited safe-row criterion. The full round1 closure pass was still running when the initial checkpoint was written. No new interval or true gap is claimed.

A fresh portable preparation independently regenerated the actual and auxiliary charts, copied table, and exact root guard; the generated chart, geometry mask and copied table were byte-identical. The distinct full-table arithmetic verifier rejected original row 38036 atom 205 and accepted all 196 remaining atoms of that row in the first trimmed candidate. This is a small negative/positive control, not global closure. The ghost-digit geometry mutation is also rejected by the separate morphism audit.
