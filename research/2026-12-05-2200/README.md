# Dec 5, evening: a height-conditioned guard and two controlled short-language tests

**Exploratory private draft.** The subsequent R7 exact-floor result was
released separately in [PR #50](https://github.com/K-Yamada-2002/Berstein/pull/50).
Nothing else here is a new verified interval, a gap in the full spectrum,
or a Lean theorem. The finite
outer exclusions, finite samples of actual spectral points and proposed
inner successor tables are logically different.

## A genuinely different guard for O6

O6 has chronological bans
`1313,3131,21312,311131213,312131113,131212131,131113` separately in
the two arms; use the reversed list in the outward left coordinate.
For `121213 / 111312` and the exchanged pair, the old test “every
unmarked height of every continuation is at most the interval floor”
fails. The legal outward arms in `o6-unsafe-guard-control.json`, with
eventual 2s, have marked height about 4.37365344825151 and a rival at
distance 4 of about 4.37598629024922. These are exact rational brackets,
not a false alarm from a wide numerical bound.

Nevertheless, both new roots are safe for any realized marked value
in **[4.37341, 4.37360]**. This concerns the dominant position, not
the realization of every height in the interval.

Write (t=3+x+y) for the marked height. For a rival to the right at
distance (j), write (p/q=[3;a_1,ldots,a_{j-1}]) in lowest terms;
swap (x,y) for a left rival. Then its height is
[
  t/((p+qx)|q(3+y)-p|).
]
Indeed the determinant identity gives
(|q(3+y)-p|=1/(qzeta+q_-)), where (zeta=[a_j;a_{j+1},ldots]).
The backward fraction at that rival is
((p_-+q_-x)/(p+qx)), by the transposed prefix matrix. Combining
these and using the expression for (t) gives the formula.

For the new roots the finite bulk guard covers all distant rivals. At
distance at most 5 only the 3 at distance 4 can compete, with (p/q=11/3);
other digits give at most (18/5). On the unexchanged root, (xge175/239)
from its left prefix and the unrestricted tail bracket [1/4,4/5];
(y<2/3) from its right prefix. This yields the simple sufficient
condition
[
  tle (u_0-1/u_0)/3 = 3296865/753806 = 4.373625309429747ldots,
  qquad u_0=11+3(175/239)=3154/239.
]
Indeed ((11+3x)(11+3x-3t)ge1) there. The established bulk bound
(34456/7881<4.37341) for O6 uses only finite windows. Those windows
can be taken with left radius 5 and right radius 4, so beyond the
tested near positions they do not cross the mark. Symmetric radius 5
is sufficient if one does not want to track orientation. Independent
near-rival replay via inverse continued-fraction branches and exact
rational subdivision verified both short roots. This is a use
here of a target-slice guard for those alternate O6 roots, not a
wholesale substitution for the R7 all-position repair.

37 rejected short-root cases were screened. Two whole roots passed the
conditional test in the narrow bridge slab [4.37346, 4.373476836].
The fact that four chart entries have a hull containing the target is
only a geometry test; two of them duplicate the roots after splitting
their parents. A separate exact entry test uses actual continued-fraction
prefixes in the normalized atlas. Downstream successor closure is a
separate experiment.

The same identity can **exclude** all points of a rectangle that are
compatible with a target height strip if the largest possible denominator
product is strictly below 1. `target-rivals.mjs` checks corners, clipped
diagonals and their quadratic maxima; `audit-rivals.py` independently
clips a rational polygon and optimizes on its edges. On six tested global
slabs it makes additional valid cuts relative to the rectangle test, but
no new global gap emerged. Budget-capped outer leaves are not evidence
of inclusion. Use of ({1,2,3}) for the global experiment is justified
as follows: below (22/5), a maximum forbids digits 5 and above;
then a 4 has both tails at least (1/5) and is itself impossible.
A marked height above (18/5) must be centered at 3. A supremum can be
attained after passage to a shifted compact limit; this does not rely on
a root or on an O6 ban.

## An actual gap of the two old O6 rooted sums, not of the spectra

The union of the two original marked roots `11133 / 12132` and
`11133 / 12133` has **no marked height in [4.372846, 4.372849]** under
the O6 arm rules, regardless of the numerical table. The dyadic scan
suggested the slit; the independent exact rational tree closed after
1 and 30 prefix pairs respectively, at depth at most 9, with every
leaf disjoint from the closed target. See `exact-two-root-hole.json`.
The maximal relative open gap has endpoints
4.372845751779885… and 4.372849239903842…. They are attained by the
periodic-arm pairs in `exact-two-root-hole-endpoints.json`; the exact
outer partition uses real extremal tails in each arm and yields width
3.488123956491454…e-6.
This rules out any proof of the earlier broad O6 interval using only
these two roots, not just the particular deletion order of its table.
It does not rule out the narrow bridging interval above this hole.

Other guarded roots bypass the slit. For example,
`121212123 (2)^∞ / 111311122 (2)^∞` at a marked 3 gives exactly
[
  (97019617+20793sqrt{2})/22193551 = 4.372847893633715ldots.
]
It belongs to both spectra by the independent guard at `121212 / 111311`
and block gluing. A second different exact point is in
`points-in-relative-hole.json`. Thus this very same O6 language, with
a different actual root, puts genuine spectral points in the excluded
rooted band. A new point is not a new interval.

## Quantified point density, not interior

Use a legal pair of outward prefixes followed by (2^infty) to get a
quadratic witness. The selector uses approximate arithmetic only to
propose pairs. The Python maker intersects a direct rational CF enclosure
and a symbolic (sqrt2) enclosure. The independent Node version recomputes
direct rational CF bounds, legality and ordering, including the two end
spacings. In the windows below, every open subinterval longer than the
reported upper bound contains a certified point. This bounds lengths of
possible gaps; it does not prove that gaps exist or that the interval
is contained in either spectrum.

- [4.373460, 4.373476835167], O6 `11133 / 12132`: 50,000 distinct
  values, spacing upper bound **3.374e-10**.
- [4.24589, 4.24591], only `131` forbidden, `11121 / 11112`:
  59,991 distinct values, spacing upper bound **1.979e-9**.
  Exact branch-and-bound added 540 more witnesses (no failures). The
  independent replay of all 60,531 values gave **6.084e-10**.
- [4.37346, 4.373476836], alternate conditioned O6
  `121213 / 111312`: 10,000 values, spacing upper bound **1.745e-9**.

There is an analytic upgrade to the finite witnesses. Each listed eventual-2
point lying in the interior of its guarded slab has **local Hausdorff
dimension 1 in (Lcap M)**: every neighborhood has an intersection of
dimension 1. After sufficiently long 2-pads on both arms, insert arbitrary
binary continued-fraction tails. All bans have a 3, so no new ban can be
created across a pad longer than the longest ban. The marked heights stay
in the slab and the guard still applies. This includes the `131` guard
when the first two digits of both arms are binary: a noncentral 3 cannot
have two neighbors equal to 1, so its height is at most
(3+4/9+19/24=305/72).

For (M) the mark realizes the maximum. For (L), concatenate larger and
larger centered blocks of the same witness, separated by 2s. There are only
finitely many 3s in the guarded word being approximated, all in its fixed
finite part. The shifted local height at each such position converges to its
original value, while binary centers elsewhere are bounded by (18/5).
The limsup is therefore the marked height. This argument works for the
binary-tail grafts as well.

For the dimension claim use the binary Gauss–Cantor set (K). The four-digit
cylinders are separated. With bottom row ((c,d)) of a branch matrix the
square root of its minimum derivative on [1/4,4/5] is (5/(5d+4c)).
The sum over 16 branches is greater than 1.06; the lower pressure bound gives
(dim_H K>1/2). By Moreira's
[dimension formula for differentiable images](https://arxiv.org/abs/1611.00933),
Theorem 1, and [nonessential affinity of complete Gauss–Cantor shifts](https://annals.math.princeton.edu/wp-content/uploads/annals-v188-n1-p03-p.pdf),
Proposition 1, applying (3+phi_{
m left}(x)+phi_{
m right}(y)) to
(K	imes K) has dimension one: both partial derivatives are nonzero.
Longer pads keep this image in any desired open neighborhood of the
original witness. In particular, every open subinterval longer than the
point-net bound has intersection of dimension one with (Lcap M).
This statement does not imply nonempty interior or positive measure.

## Controlled chart geometry, with the same short language

An incoming state normally remembers two suffix digits. Higher memory at
**every** state changed the 18-sided chart to 52 states for the rule `131`.
Two matched charts use three remembered digits only after selected pairs:
`11,21,13` (prior failed rows overrepresented them) versus `22,23,33`
(control). Both have 33 states, 32 atoms, 281 ratio bins and the same 10,247
move menu. This changes shape precision, not the language or word menu.
A nonempty appended move plus the 2 already known digits always determines
a requested new 3-digit suffix; an empty move preserves the state. The
independent shape audit checked the new quotient and every used transition.
Both charts admit the same physical prefix pair for the entire chosen band
and need one initial atom. This is not the same as a closed table.

A second intervention deepens the move menu from total length 4 to 6
without changing 18 one-sided states. A literal menu filled with unused
spines exceeds the 16-bit pair index. Exact inactive-pair compression
reduces 605,794 entries to 8,227, and an independent NumPy comparison over
all 324 geometries confirmed exactly identical active move lists.
Removal of some rows by a necessary midpoint filter says only that the
fixed uniform-chart grammar cannot keep those rows; it is not an exclusion
from a rooted physical set. The slower exact inner scope tests closure
separately.

An ambient chart instead retains the six previous endpoint languages while
adding `131` as the actual ban. Every one of the six old bans contains
`131`, so its actual language is identical to the direct 131 language.
The envelopes in the ambient graph are different, which makes this a
controlled representation test rather than a new set of permissible words.

## Reproduction and status

See `REPLAY.md` and `receipts/` for commands, immutable input pins and
separate numerical outcomes. No interval registry, figure, main code, or
upstream code changed.
