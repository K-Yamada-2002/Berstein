# Rational marks near 11,508 base rationals, with Farey-neighbour subfamilies

Independent reconstruction of the arithmetic construction in owner PR #152
at 7cc4d21d98fc67d9bc76c3eaec28ca7e70615a50,
`research/2026-12-29-heights`. The source's 21 replacement rows are
included unchanged; the underlying 11,508 rows come from the previously
reviewed rational-extension and balanced-pair data on main. The source
checker was reproduced byte-for-byte, and a different direct continued-
fraction/forward-matrix checker verifies all its signed plans.

We use a **different counting argument**, requiring only the usual
one-coordinate renewal estimate for a finite expanding continued-fraction
graph. Freeze a slowly growing terminal return word to eliminate the
dependence on a second argument; the small loss in the counting exponent
is harmless for the uniform lower bound below. In particular the argument
does not need the proposed new two-argument transfer theorem or any of
the proposed dimension-derivative estimates. The corrected minimum
derivative bound for a free separator which may be digit 3 is
`(5D)^(-2)`, not `(4D)^(-2)`.

For every reduced rational q in [4.1,4.52] with denominator n <= 300,
there are constants beta,c>0, uniform over the finite family, such
that for both signs, all sufficiently small R>0 and t=q±R, there are
at least c R^(-1/50) distinct rational heights h with

    |h-t| <= R^(1+beta),    den(h) comparable to R^(-1).

Each h admits a positive-dimensional strict marked fiber in the
classical spectra, with noncentral heights < h−1/20000, and h+K−K
is contained in S∩L_3∩M_3 for a compact continued-fraction set K
of Hausdorff dimension at least log(2)/(2 log(5D)).
Here D is the continuant denominator of the finite block before any
cancellation (D comparable to den(h) within each fixed family).
S denotes the relatively closed support of variation of the sublevel
one-arm dimension, as in the verified component-refinement theorem.
The set of sequences whose Markov height is at most h is nonsofic.

In addition, the new bounded join search finds many base rationals
for which the same conclusion holds with the **exact Farey-neighbour
constraint**

    |h−q| = 1/(n den(h)).

The independently checked manifest contains **15,154 signed
base cases**: 8,768 distinct base rationals (of 11,508), with both
signs at 6,386 and one sign at 2,382. The original-row search gives
13,370 signed cases (5,398 both signs, 2,574 one); guarded dual
rows with reversed paired labels add 1,784 previously missing signs.
For the latter, a separated equal-length subsystem gives the requisite
primary pressure lower bound without assuming reversed labels themselves
are prefix-free. The exact finite witness selections are in the compressed
manifests and independent receipts. The search deliberately includes
alternative orientations and complete return suffixes, unrestricted
middle words up to the documented finite depth, and longer middle
words assembled from *partial* paired return prefixes with a short
intermediate word. We assert existence at the successful base points,
not impossibility at any unsuccessful point. This is not a proof of
an included real interval around any q.

See [proof.md](proof.md) for the complete scoped mathematical argument,
finite guard details, and the exact external renewal input. See
[reproduce.md](reproduce.md) for finite audit commands, search limits
and checksums. Neither the interval registry nor the Lean status changes.
