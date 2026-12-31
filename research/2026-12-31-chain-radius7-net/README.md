# The innermost radius-six model gap contains a radius-seven point net

31 December 2026. Base main `9e90aac272dc7edb2042875b62eaced861c62c2d`.
This is a rigorous local upper bound on the widths of any classical
gaps, not an interval inclusion, not a classical gap, and not an
extension of the current connected interval.

The earlier [nested finite-defect gaps](../2026-12-31-chain-nested-gaps/README.md)
establish an exact maximal gap (a,b) of the **restricted** model
F≤6. Its endpoints are about

    a = 4.126042578828871934175946987578727801642237958...
    b = 4.126042578828871934175946993742987236249457350...

and its width is about 6.1642594346072194 × 10^-27. That proof found
one radius-seven escape and forced its marker pair. The present proof
establishes **8,192 distinct explicit points of L₃ ∩ M₃** inside this
model gap, with the same marker pair, and strengthens the local
bound on classical gaps as follows:

> Every open interval contained in (a,b) and disjoint from either
> classical spectrum has length < **1.504 × 10^-30**.

The exact rational audit gives an upper bound of
1.5033603495781720… × 10^-30. This is more than 4,098 times smaller
than the width of the original model gap. The same bound applies
if the open interval is disjoint from the radius-seven model F≤7.
It does not show that any of these three sets contains (a,b).

## Explicit construction

Set

    A = 4.126042578828871934175946987579
    B = 4.126042578828871934175946993742

The independent audit bounds the exact radical endpoints from the
earlier proof using a directed rational enclosure of √3, verifying
a < A < B < b. Divide [A,B] into 8192 equal closed bins of length
7.523193359375 × 10^-31. For every i, point i is represented by
outward words u_i and v_i in grid.jsonl, with both tails then
continued by infinite strings of 2s. The actual bi-infinite word
is ...222 reverse(u_i) 3 v_i 222....

All left words begin 221213212121 and all right words begin
122123312111. Every digit 3 other than the distinguished center
is within seven positions of it; all pairs have radius seven.
The words avoid both 3132 and 2313. The independent audit verifies
each point's central height is strictly inside its corresponding
open bin and each of the three noncentral digit-3 heights is below
4.096437504. Every site with digit at most 2 has height <4.
Consequently the central height is the Markov maximum; each point
also lies in L by the finite-defect return construction: concatenate
copies with lengths of all-2 buffers tending to infinity. Every
late high site is a translate of an original high site on a window
whose size tends to infinity. Uniform continued-fraction contraction
then gives the exact limsup. (This is also described in
[finite-defect return criterion](../../theory/verified/finite-defects-and-returns.md).)

For the gap bound, order the points by their bin indices. The audit
forms intervals with rational endpoints enclosing each actual point
using [√2−1] and exact reciprocal iteration. It checks all consecutive
differences including the distances from a to the first point and
from the last point to b; the maximum is strictly <1.504e-30.
Any open interval in (a,b) avoiding the points must fit in one such
consecutive span. No unverified existence statement is needed.

## Reproduction and separate audit

The finite witness search uses binary cylinder hulls, 192-bit directed
fixed-point arithmetic on Möbius matrices and a depth-first search
prioritizing the child whose padded value is closest to the target.
The independent audit uses direct backwards Fraction reciprocal
iteration and independent √2 and √3 bounds of denominator 10^70.
It does not import or trust the search implementation or its
node counts. The old F≤6 gap endpoints are quoted as exact
rational-plus-radical expressions from the pinned earlier proof.

```sh
xz -dk grid.jsonl.xz
python3 -BS search.py 8192 | diff -u grid.jsonl -
python3 -BS audit.py 8192 grid.jsonl | diff -u audit.json -
sha256sum -c SHA256SUMS
```

All 8192 points found and independently checked; no unprocessed bins.
No interval registry, figure, or upstream changes.

An additional exact quadratic-field check independently folds each
all-2 padded arm in Q(sqrt(2)), starting with sqrt(2)-1 and
rationalizing at every reciprocal step. Every one of the 8192 central
heights has a nonzero sqrt(2) coefficient, so **all 8192 points are
genuinely irrational**. This check is not needed for the gap bound,
but makes the new point net a useful concrete illustration of
the distinction between rational and irrational exact fibers.

```sh
python3 -BS audit_irrational.py 8192 grid.jsonl | diff -u irrational.json -
```

## Dimension-support corollary

By the existing [component-refinement support theorem](../../theory/verified/2026-12-28-component-refinement/mesh-support.md),
on the open range (4.082,4.52173) the dimension-growth support S is
the relative closure of maxima of finite words padded by infinite
2s at both ends. All 8192 points constructed here are themselves
such maxima and therefore lie in S, not just in L₃ ∩ M₃.
Consequently the same numerical bound <1.504e-30 applies to
the length of any open flat interval of the arm dimension d(t)
wholly inside the innermost F≤6 model gap (a,b). This is a local
strengthening of the previously proved global bound 1e-13;
it is not a strict-growth result on the entire model gap.
