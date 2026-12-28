# Independent analytical and finite audit

The fixed owner proof is at commit d74f18d of PR #152; the complete
even-case exact replay agreed byte-for-byte with its receipt. A separate
standard-library program computes fractional tail bounds by direct
reciprocal recurrence instead of the original matrix hull method and
uses breadth-first lists of all unresolved first-deviation windows.
It verifies the 191 first deviations, all 32 further finite windows,
824 exit/period sites, and the 30-place height brackets. All agree
with the original replay. Matrix identities for the symbolic odd-run
formula were separately evaluated through n=32 as controls; their
all-n justification is the induction in identity.md.

The local algebra at the two sites (endpoint 4 and second 3) is the
key extremal inequality. The bound on digits forces the exterior
prefix 313, the maps g=1-E and E=S f^2 S^{-1} give the two site heights,
and the increasing function s+1/(16s) has equality only for equal
arguments. This yields the common lower bound for all finite runs.
For odd lengths, the palindromic spacer has matrix B f^n B, the
trace and negative conjugate formula are exact, and all remaining
3/4 sites meet the simple uniform guard bounds. Half-infinite runs
use the equality fixed point of E.

For even lengths, the larger exterior is bounded by monotonicity of
x+f^{2k-1}(x). Comparing both second-3 tests gives the common forced
prefix 313(1213)^k31 on both arms. Its remaining fraction cannot
be larger than the displayed eventually periodic candidate: every
first improving digit must be rejected by an exact outward window
lower bound, even after all possible continuations of at most four
digits. At k>=4 the same final 18 forced digits and cap 4.5 apply;
period parity and the last 20 digits recur, so a finite census proves
the unbounded family. The independent window enumeration checks the
converse upper bounds in the periodic tail and the exit to all 2s.
The two formula inequalities also give strict monotonicity of the
even sequence. For Lagrange realization the long padded blocks
preserve the finite windows at all nonexceptional sites and heights
at the exceptional sites converge. Compactness at repeated finite
runs or transitions gives the reverse lower bounds.

Reproduce from the repository root:

~~~sh
d=research/2026-12-28-four-runs
python3 -BS "$d/runs.py" | diff -u "$d/runs.json" -
python3 -BS "$d/independent-2026-12-28/independent.py" |
  diff -u "$d/independent-2026-12-28/independent.json" -
~~~

This is a classification of constrained witness minima, not gaps
of L or M and not a new interval inclusion. It is not Lean formalized.
