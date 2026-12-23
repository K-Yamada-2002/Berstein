# Independent review of PR #106 on 2026-12-23

Pinned head `4b16f1e5327b89052453dd2f50f82b3b879ad1e4`, original base main
`bf34db7ee7ca3d090256984c4760219d291be32a`. No upstream or GitHub writes.

## Scope and result

The proposed new interval is [4.3118997824499431300111733, 4.312] in both ternary spectra, which overlaps the earlier Hazel interval [B,4.31576] for B=(13369-452√10)/2769, independently of the earlier periodic-departure extension B−2·10⁻⁴⁰. The exact algebraic improvement B−START is strictly between 5.3·10⁻¹⁸ and 5.4·10⁻¹⁸. The new guard ceiling START−2·10⁻²⁶ is strictly below the marked height. The 1.1·10⁻²⁵ bound on remaining improvement by this uniform guard is an obstruction only for this constrained language, not for either spectrum.

The physical realization is valid if all fixed-table closure and rank layers replay. For each parameter tuple and protected atom, a move preserving either tracked periodic continuation needs only child atoms of strictly smaller earned rank, with rank decrease at least the number of appended digits in that arm. If neither continuation remains, the original closed table suffices. Resetting ranks for later starts causes no issue: each individual run begins at a suffix of its first move containing 23; the finite first-entry bounds apply regardless of the parent rank. In a matching run the rank cannot stay positive forever. Zero-digit restrictions cannot occur more than twice consecutively, since a restricted side has no restriction edge until a digit is read. Ratio bounds force both physical arms to grow and hence their hull diameters tend to zero. The first-entry and exit bounds imply at most 19 consecutive digits of the period beginning 2313. For the explicit root 1231 an already present three-letter start also ends by the same rank rule (3+13+2 <20). The other root 111111 has no 2.

The ordinary and near-marker noncentral checks may be oriented in the outward direction of either arm. Both guard implementations use an exact rational tail hull [1/4,4/5], with the reversed orientation permitted because height is invariant under swapping left and right. Near checks include each offset through radius 34; further markers cannot enter a radius-34 window. Positions with digit 1 or 2 are bounded by 3.6. The finite cut-and-splice argument preserves both forbidden words and absence of five periodic repeats near each cut: cutting after a last triple not among the four cyclic triples ensures every crossing periodic match uses at most two retained digits, then at most two pad digits and the first of the separating 2's. Arbitrarily late such cut locations exist because the bound excludes infinite periodic continuation. Concatenating ever-longer saved blocks with long 2 separators yields the same Lagrange limsup, since a radius-34 window cannot meet two markers and marked heights converge.

## Independent computations

From repository root (the scripts are in this directory):
```sh
python3 -B -S research/2026-12-23-guard-independent/audit-chart-entry.py
python3 -B -S research/2026-12-23-guard-independent/audit-period-geometry.py
python3 -B -S research/2026-12-23-guard/audit.py
```

* Raw-string automaton audit: all 5,803 legal length-eight contexts, 17,409 outgoing transitions, 120 early root continuations, 103 exact shape propagations, and 84 direct greedy CF endpoint enclosures pass. Physical entry cell 62405, run [22,199]/208 contains the interval to be certified. The actual archived 37 pads are sound for all 5,803 contexts, and the cut condition was checked on all 4,987 safe final triples with those contexts. The example supplying the uniform guard obstruction was independently evaluated using direct CF composition and rational comparison.
* All six tracked-state axes (81,219 including landing restrictions at depth ≤8) have exact agreement between the C++ at_min/at_max logic and literal periodic-prefix matching, including all 80 preserving axes.
* Independent width calculation: directly compose CF rational maps and compare widths of `g_r(x)=x/(1+rx)`; separate numerator/denominator shape endpoints give safe bounding. Enumeration of 531,071 axes exactly matched every one of the official 504 first-entry and 78 exit bounds. This independently verifies the geometry calculation in reach.py; the residual rank-by-row witness data itself still comes from the complete rank-table replay.
* The separate integer guard audit in PR #106 replayed 308 ordinary nodes, and 4,853/4,182 near-marker nodes in the two orientations.
* Replay of the existing continuation using departure.windows independently confirmed all 807 entrances with max prefix length 13, 333,046 checks, slack 10^-12, last bound 4.520057951421112828345815. Hence the new interval can be joined all the way to 4.52005.

The independent audit scripts reuse Chart for the state numbering, but cross-check its raw-string transition relation and endpoint enclosures. The fixed width-geometry closure and simultaneous rank closure share the original C++ projection implementation (not a wholly independent verifier). No full Lean check is claimed: Budget.lean addresses only the abstract descending-rank arithmetic. Review of that arithmetic by hand finds the claimed 19 bound valid. The complete GCC replay passed on Linux x86_64 using GCC 14.2.0,
Python 3.12.16 and Node.js 24.24.0. `full-replay.json` is byte-for-byte
identical to PR #106's `verification.json` (SHA-256
53f5416cccfb36c7ba8f0b9dc6cb7007330433b7c17cb30d246cf27dda2a1a5e).
All 1,478,232 original fixed-table rows (268,541,842 atoms) and all
392,184 protected rows (71,423,449 atoms) across 13 rank layers passed,
with the last layer recording zero missing atoms and rows.

The full replay ran from 2026-12-23 06:01:49 to 06:43:27 UTC
(15:01:49 to 15:43:27 JST), wall time 41m37.974s, user CPU
25m51.062s, system CPU 16.340s. The new rank check alone consumed
1011.04 CPU seconds. Logs are included; the CPU counters naturally
depend on machine and load.

The saved `rank-residual.txt.xz` is the actual independently
regenerated residual, with uncompressed SHA-256
84a0460c342271a4a3200a979f2d7547428ebe6635bbd96b3a3f6150e4ffa655,
identical to the archived receipt. Only the complete matching
residual was copied. The file is compressed solely to keep the
audit package small, not as an alteration of the evidence.

## Further independently executed checks

`audit-table-input.py` streams and validates every raw row, finding 1,478,232 rows,
9,517,118 runs, 268,541,842 atoms, and 392,184 tracked rows with 71,423,449 atoms.
It also exhaustively evaluates the finite abstract rank recurrence on
129 distinct (matched length, rank) states, obtaining maximal match 19.
This does not require a Lean installation; no actual Lean execution is claimed here.
Wall time 44.2 s, user CPU 12.6 s.

## Related new thirteen-ban experiment (separate from #106)

Adding the reversal pair 13121123 and 32112131 to Hazel gives a new
ordinary maximum in [4.311667730243655665081343,4.311667730243655665081344],
established by raw legality for 5,801 contexts, independent CF-greedy
evaluation of all four surviving radius-eight windows after 80 visits,
and an explicit legal eventually periodic pair. The corresponding exact
quadratic expression is (34140052-1094661√10)/7115212.

For the first root 111111 / 1231, exact finite radius-24 guards using the
new bans hold with common bound 99103921/22985055
=4.3116677771708616751188979099680... <4.311668.
The node counts are ordinary 100, near first orientation 1,485,
second orientation 1,272, all zero unresolved. All legal 8-letter
contexts admit a pad of length ≤2 followed by arbitrary 2s.
The bans are reversal closed, so long 2 separators can connect marked
blocks while preserving them. New guards, maximum and splice conditions
are independently verified; no new interval is claimed until a
closed table for this distinct 13-ban language is established.

Replay: `python3 -B -S research/2026-12-23-guard-independent/audit-hazel-13.py` (0.35 wall seconds).
This is an independent sub-experiment with no change to #106's result.

The same thirteen-ban guard was tightened further after the first
experiment: using radius 52 and threshold 4.311667730243655665081344
(the upward rounding of the true background maximum), all three
window families pass, with visits 364 / 11,406 / 10,540 and a strict
common rational bound 890456428762468909430498611/206522506944696438991745343
below that threshold. This sharpens the safe lower target for any
future thirteen-ban closed table, but remains conditional on closure.

For the exploratory 52-state chart with W=155, D=128, memory=2 and
next-digit group 23, the literal first entrance binds to row 26805,
bin -10. Direct CF coordinate checks place the new guard target in
atom 46, the old 18-place lower endpoint in atom 55 and 4.312 in
atom 59. Thus a closed run [46,56]/128 would suffice to connect,
and [46,60]/128 would cover to 4.312. No closure is asserted by
this coordinate calculation.

## Reproduce from the integrated repository

`sh research/2026-12-23-guard-independent/reproduce.sh --light`
runs the independent finite input, geometry/rank-residual and guard
checks (including the separate exploratory thirteen-ban test) while
skipping the lengthy original C++ full-table replay. Omitting
`--light` additionally executes the complete original replay and the
807-entry continuation. The scripts locate their inputs relative to
their own directory, so the launch directory is immaterial.

`SHA256SUMS` authenticates the contents of this archived directory.
The independent residual parser checks its uncompressed hash against
the mathematical certificate receipt, so extraction and compression
are transparent.

### Final residual audit, completed

The compressed residual is 159,364 bytes (995,910 bytes uncompressed).
The independent rank-residual audit validated the raw per-layer counts,
sorted intervals and nesting of the residual rows, including that the
layer-six residual is a subset of the original fixed table. It then
recomputed all 531,071 CF-width axes by direct composition, matching
504 first-entry and 78 exit bounds, and independently decoded the
residual row/bin constraints. All per-rank first-entry length sets
matched the archived trace; in particular the length sets are [2..6]
for rank 12 and [3,4] for rank 13. The separate finite recursion on
phase and rank established a worst possible length of 19, with no call
to the original `reach.bound`. The actual root with initial prefix
231 is covered by the same recursion. This check completed in
92.833 s wall time / 86.513 s user CPU and its log is included.

Review verdict: no proof or implementation defect was found. The
verified interval extension is genuine within the stated fixed-table
proof trust boundary. The original and new full-table closure were
replayed on a distinct compiler/machine; the guard, raw input,
geometry bounds, residue decoding, rank arithmetic and literal entry
were separately checked. No claim of an independent full-table
projection implementation or fully formalized Lean proof is made.
