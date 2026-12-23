# Independent audit of the stable-band transfer pilot (PR #105)

Reviewed commit `db6a38607f59f5368e3af58b59e71c3bc8cf9677`.
Upstream stayed at `3d149dc34f94e67fee0bd2a9a51642a9ba8fd537`.
No new interval, spectral gap, endpoint, proof of (H), or Lean result.
The finite search is a precursor to the infinite closure required by (H).

## Independent mathematics and exact arithmetic

The four Python checks here use no project implementation imports.

- `independent.py`: opposite-side rational cylinder enumeration using tail bounds [1/4,4/5], larger-width branching, prefix/suffix DFA with two-sided dead-end pruning, strong connectivity and return to the all-2 hub. The 13/17/29-word languages have 38/61/91 states and return in at most 5 digits. All are reversal-closed, contain every binary sequence on 1,2, and have the needed uniform noncentral height margin. The independent 36 all-2-completion deletion witnesses establish indispensability of every original reversal group at the strict cutoff and of the remaining 15 groups at the relaxed cutoff. Since the relaxed 29-word language satisfies the target cutoff after deleting six groups *together*, it is minimal among reversal-orbit deletions from the original list, not among arbitrary replacements. The rational set enumeration gives 6,184 fractions; removing 41/10 leaves 6,183, and the next is 898/219.
- `max_audit.py`: raw-window branch-and-bound, greedy extremal completions on the independent DFA graph, and exact eventual-periodic quadratic expressions. Legal winning tails and 80-digit separating rational brackets for distinct terminal candidates give the exact maxima: short13=(609−31√26)/110, short17=(305487338−336863√26)/74090500, relaxed29=(287212787−610892√26)/69284713. The latter is <4.100440407, which leaves >10^-5 room below 898/219. The first two are <4.09999. CP35's original exact maximum also agrees.
- `dim_audit.py`: evaluate the transfer operator with an independent binomial expansion for (2/h)^alpha (400 exact-rational terms), independently bounded Taylor coefficients through order72 and a rational absolute-tail estimate on |z|<=7/12. Positivity is certified with the given polynomial input vectors. Both sign tests pass for short13 (0.650457619, 0.650457622) and short17 (0.650650834, 0.650650837). This shares the mathematical transfer operator, not the original implementation.

- `returns_audit.py`: independent matrix construction and explicit transformed rational corners for all 6,184 returns, including the quadratic-field discrimination and signs for the 4.1 binary pair. Counts agree (6,054 without an added composition, 130 with one, 3,036 negative first corners); a wrong return mutation is rejected. Raw table digest agrees.

These checks justify using the new backgrounds *if* (H) is proved. The 29-word version cannot be used for q=4.1.

## Replays of the original implementation

Unlike the four checks above, these are exact reruns of the original code, not independent implementations.

- `bash research/2026-12-21-transfer-audit/replay.sh 25000000`: exit 0, matched all return/guard/deletion/dimension/scale-grid outputs; 133,891 one-arm hulls, 756,243,178 swept pairs, gap_count 0, end 1004000001981814 (units 1/(2·10^15)). Real 6m27.124s, CPU user 5m30.694s, sys 1.912s. The certified finite convex hull cover is **not** a representation of its every point by infinite tails; only proximity follows.
- `bash research/2026-12-21-transfer-audit/joint-recursive/replay.sh <new-work-dir>`: exit 0; pinned input hashes, five/six-level frozen checks, 267 deletions, seven-level 132,331 and two eleven-level 186,920/125,199 keys all agreed, as did all three frozen-table SHA-256 receipts. Both missing-root and missing-leaf mutations were rejected. The inverse audit checked 34,911 rational enclosures and the exact shape-path exclusion. Frozen keys can be supported by larger boxes with greater remaining depth: induction on the *requested* depth justifies finite layers once every key is checked. It does not imply unbounded depth.
- Exact optimistic ordinary-grid elimination for short13 reproduced all 23 values to zero. CP35 reproduced all 25 values to zero, with the exact output matching the original receipt (last 2427, 251, 11, 0). The starting chart and full mask were regenerated for each run with ordinary-grid.py, and the source eliminate.cpp was rebuilt. The elimination only excludes the specific ordinary-state chart and finite move menu; it does not exclude (H), other discretizations, or spectrum interior.
- Pin source clean and complete. All 64 regression tests, interval figure and right-end figure checks passed (read-only attempt initially prevented temporary compiler files; rerun with writable isolated scratch passed). No ledger/figure/upstream change.

All completed replays and the regenerated finite table hashes are summarized in replay_receipt.json. An additional eight-level finite table of 3,760 keys was regenerated and its frozen verification passed; the optional cyclic-pool elimination is not included in the present receipt. Numerical discovery logs which were interrupted or time-limited are not treated as rigorous negative results. We did not rerun every exploratory or aborted search; the published finite certificates above are what were fully replayed.

## Replay these independent checks

At repository root:
```sh
set -eo pipefail
d=research/2026-12-23-transfer-independent
sha256sum -c "$d/source.sha256"
for n in independent max_audit dim_audit returns_audit; do
    python3 -B -S "$d/$n.py" | diff -u "$d/$n.json" -
done
(cd "$d" && sha256sum -c SHA256SUMS)
```

The environment override `BERSTEIN_ROOT` can point to a separate pinned checkout.
