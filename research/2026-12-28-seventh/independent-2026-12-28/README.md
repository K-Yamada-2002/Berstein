# Independent review of the seven-history certificate

Source: owner PR #152, commit 13aab34242f1c741648c90419e492d545b851c5f.
The certificate extends the verified grouped-history interval using the
same fixed 42-state, 419-bin, 208-height-atom, 19-rank table. Only the
dependent history/partial-cover directories are integrated. The
intermediate detours, prefixes and parts documents explain the
construction and are dependencies of the final checked replay; we did
not independently rerun their intermediate full covers separately.

## Checks and soundness boundary

The ordinary checker and a separate partial-region cross-check were
started from the hash-pinned rank archive, not from successful search
flags. The source generators pin the earlier C++ geometry and rank
checking code; all seven files are reread. The 104 forward history
predicates are compared against the inverse computation over all
reachable ordinary states and their compatible partial menus. This
includes suffixes, empty moves, and simultaneous activations.
The exact guard plan independently regenerates the ordinary mark
superset, and the entry is unchanged from the checked rank table.

For partial height cuts, coordinates are integer multiples of
$2^{40}/1024$ per height atom. The outward inverse uses the correct
rounding direction. It enumerates all original whole-atom parent
rows first, then subtracts only a certainly applicable exclusion
from required parent pieces. Donor supply subtracts every possibly
applicable exclusion before reflection or intersection over child
bins. A conditional arriving ban is handled by replacing the old
hand before landing (local protection disabled); other alarms may
alternatively be dealt with after arrival, but each further
unresolved duty must have strictly smaller rank. Overlapping cuts
are set differences. Successful whole-atom protection results from
earlier stages are retained; failed tests and local-only results are
not cached across resolutions. The cross-check separately computes
clipped complements by sorting grid intervals, tests reflections,
and independently evaluates fractional interpolation. It does not
implement the entire closed-cover algorithm independently.

The good-path argument avoids countable mesh-boundary sets by a
small perturbation of the root coefficient ratio and height. For
each generic root value, the covers give legal hands preserving the
value; partial-menu zero moves cannot continue indefinitely, the
width-ratio bound enforces infinite growth of both arms, and nested
cylinders converge. Compactness and continuity recover the actual
ratio/value including endpoints; the prohibitions are finite-word
safety conditions, so remain valid in the limit.

The 21 literal bans are checked by the owner's comparison with the
seven-history automaton. A further independent program tracks all
matching proper word prefixes instead of longest suffix. It constructs
the complete reachable graph, a forward/reversed graph passing through
the exact central stems, and exact eventual-periodic extremizers by
alternating digit order. It finds 130 states, 319 edges, 101 noncentral
center candidates and exactly two tied upper candidates. The two upper
tails are evaluated by rational arithmetic in $\mathbb Q(\sqrt{10})$.
Every other candidate is bounded outward by 4.311740183437423100;
the fixed extra stem 3 has upper bound 4.134124788900421139. Digits
1 and 2 cannot reach 4. The exact maximum is
$8427089988/1952457169-8153180\sqrt{10}/5857371507$, strictly between
adjacent 18-place decimals ending in 970 and 971. Every rooted state
admits a path of length at most two to an all-2 continuation.
This independently verifies the noncentral bound and padding needed
for Lagrange realization. The new entry reaches 4.312, strictly
overlapping the already checked grouped result, so no intermediate
extension is needed as a separately verified interval.

Mutation checks reject dropping the seventh history, dropping its
second activation source, a wrong origin header, an omitted cut,
duplicate cut, reversed interval and a nonzero pending receipt.
They do not prove checker correctness; the mathematical proof and
previously reviewed geometry and rank invariants are essential.
Not Lean formalized.

## Reproduction

From the repository root with a pinned rank-cache directory CACHE,
use the primary and cross arithmetic modes documented in the parent
README. Each JSON must agree byte-for-byte with verification.json.

The two additional independent checks need only the Python standard
library:

~~~sh
d=research/2026-12-28-seventh/independent-2026-12-28
python3 -BS "$d/guard_independent.py" . | diff -u "$d/guard_independent.json" -
python3 -BS "$d/negative_controls.py" . | diff -u "$d/negative_controls.json" -
~~~

## Fresh complete replay receipts

Both full verifications completed with exit status 0, and both
JSON reports equal the pinned owner's verification.json byte for byte
(SHA256 ca847217823e9795b57d7cd2089e8dae176d787ac8efd618fd1d4d18e3e92dfe).
The ordinary full replay took 36m16.461s elapsed, 32m19.281s user,
9.421s system. The cross arithmetic replay took 40m4.177s elapsed,
35m19.548s user, 11.591s system. All 392,538 ordinary marks and 951
conditional history constraints were checked. Pending atoms by
stage: 3784 -> 1494 -> 1307 -> 982 -> 353 -> 255 -> 16 -> 0.
The cross arithmetic counted 172,073 source complements,
54,895,621 landing complements, 3,015,802 reflections and
32,921,366 fractional interpolations. Both produced the same exact
cover receipt. These are independent fresh executions with separate
partial-region arithmetic, not a reimplementation of the full cover.
