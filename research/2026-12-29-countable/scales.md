# All magnifications about an isolated derived point

Under the hypotheses of [the isolated-point argument](rank.md#a-window-with-just-one-accumulation-point),
shrink the window about $t$ if necessary. There is a **sharp
uniform local estimate**
$$
 \sup_{v\in\mathbb R} N_r\big(E\cap[v-R,v+R]\big)
         \ll (1+\log(R/r))^k,\qquad 0<r<R\le 1.                 \tag{10}
$$
Use $k$ for the exponent of [the size theorem](size.md)
in this window. The power cannot be reduced, even for a fixed
sufficiently small $R$, by that theorem and a finite cover.
Thus the local Assouad dimension is zero. We give the details
because the passage from pairs of arms to sums can involve
near cancellation.

## A lemma about a common ratio

Fix $0<u<1$ and a real rational function $F$ of $s$ variables.
On the set of tuples of nonnegative integers $n$ being used,
suppose a polynomial denominator in its given representation
is bounded away from zero at
$$
                         z_n=(u^{n_1},\ldots,u^{n_s}).
$$
Then the image of this set under $n\mapsto F(z_n)$ satisfies
(10) with exponent $s$.

First consider any sum of a fixed finite list of terms $c_j u^{d_j}$
with fixed nonzero real coefficients and integer exponents.
One can discard subsets summing to zero until either the sum
is empty or it has no such subsets. In the latter case its
absolute value is at least $c u^{\min_j d_j}$ for some $c>0$
independent of the exponents. Otherwise take a fixed surviving
sublist along a subsequence, subtract the least exponent,
and pass to a further subsequence on which each exponent
is constant or tends to infinity. The terms with constant
exponents would give a nonempty zero subsum.

Write $F=P/Q$. Fix any one tuple $m$ with image in the interval
being covered. For any other such $n$ the difference of images is
$$
       \frac{P(z_n)Q(z_m)-P(z_m)Q(z_n)}{Q(z_n)Q(z_m)}.
$$
The numerator has fixed coefficients independent of **both**
tuples, and exponents of the form $\alpha\cdot n+\beta\cdot m$.
Discard zero subsums as above. All surviving exponents are at
least $\log_{1/u}(1/R)-O(1)$, since the numerator is $O(R)$.
Keep them up to $\log_{1/u}(1/r)+O(1)$ with a sufficiently
large fixed additive constant. For the denominator it suffices
to keep terms from 0 up to $\log_{1/u}(R/r)+O(1)$. Indeed the
respective errors can be made at most $\epsilon r$ and
$\epsilon r/R$ with arbitrarily small fixed $\epsilon>0$.
The denominator is uniformly separated from zero, so this
computes the difference to within $r/2$.

There are boundedly many subsets of terms to retain.
For each choice all retained exponents are determined by at
most $s$ of them, since $m$ is fixed and their linear parts
in $n$ have rank at most $s$. Each determining exponent has
$O(1+\log(R/r))$ choices. This proves the lemma.
It applies in particular to any bounded family of fractional-linear
maps of one geometric progression if their coefficients lie in
a **fixed finite set** and denominators are separated from zero.

## A periodic accumulation point

Suppose $t\in L$. Every intermediate cycle has the same
maximum $t$ by [the rank argument](rank.md). Each has
expanding eigenvalue in the real quadratic field $\mathbb Q(t)$.
Indeed the maximum is the difference of the fixed points at
a maximizing phase and is irrational, so generates the same
quadratic field as the eigenvalue. The eigenvalues are units,
since the matrices have determinant $\pm1$. The subgroup of
positive real units in this field is cyclic. To see the needed
fact directly, in any bounded interval separated from zero
the norm $\pm1$ bounds their conjugates too. The possible
integer traces and norms then give only finitely many choices.
Take the smallest unit greater than one and divide any other
by the appropriate power. Thus $\Lambda_i=\eta^{d_i}$ for
a common $\eta>1$ and positive integers $d_i$.

We may assume all variable turns are large. Indeed in each
list, for every possible choice of those counts staying
bounded and the others tending to infinity we can take the
bounded ones as fixed. More precisely, use compactness of the
product of one-point compactifications from [the size proof](size.md#paths-and-compactification).
Around a point fix the finite coordinates, and take each
infinite coordinate sufficiently large. A finite subcover
suffices.

At any such point with at least one infinite coordinate,
maxima for the full finite words in a sufficiently small
neighborhood are at bounded offsets from the middle of
**some** variable high run. The fixed connecting portions
in the limit cannot attain $t$ at a site by the trace
comparison. Each has two periodic ends and a genuine
transition. On a variable high run, nonmaximizing phases
well inside have uniform slack, and at a maximizing phase
the two-sided deficit estimate (6) in
[the size proof](size.md#with-one-or-more-high-intermediate-cycles)
applies. Comparison with a middle site on the **same** run
forces the asserted bounded offsets.

For each such choice of site, split all variable counts into
residue classes modulo 4. The two arms are compositions of
fixed continued-fraction maps and powers of the period matrices,
using full counts or, on the central run, half counts rounded
with bounded changes. After division by the expanding eigenvalue
to the appropriate power, each matrix is a constant matrix
plus a constant matrix times $(\pm\Lambda_i^{-2})^{\text{count}}$.
The signs are fixed after the split. With $n_i=4l_i+r_i$ this
expresses each height as a rational function of the $\eta^{-l_i}$.
The arm denominators stay away from zero for large $l_i$.
At infinite counts the normalized powers converge to positive
rank-one matrices by their two eigenvalues and positive
eigenvectors. Fixed digit matrices have nonnegative entries
and no zero row or column, and the end fractions are positive.
This verifies the assertion also for products. The lemma with
$s\le k$ proves (10) since the actual heights are in a finite
union of these images and possibly $\{t\}$.

## A non-Lagrange accumulation point

Now $t\notin L$, so at most two counts vary. We use a
one-variable observation. Any monotone sequence tending to
a limit with successive absolute distances to the limit
decreasing by a factor at most $\rho<1$ satisfies (10) with
exponent 1, with constant depending only on $\rho$.
In an interval within $O(R)$ of the limit, count scales
down to $r$ and cover the remaining tail by a bounded
number of intervals. Farther from the limit only boundedly
many consecutive scales are possible. This observation
applies uniformly to nonconstant fractional-linear images
of a fixed decreasing geometric progression where the
denominator has the form $1+c z$ with $|c|$ bounded,
starting at sufficiently small $z$. Indeed the absolute
distance to the limit is a constant times $z/|1+c z|$.
A constant image presents no difficulty.

When at most one count varies, apply the observation at
the finitely many possible offsets, splitting by parity,
as in [the argument for approach from above](rank.md#the-four-cycle-case-outside-l).
Otherwise $k=2$. Use the notation of (8), and put
$x=\Lambda_B^{-2n},\ y=\Lambda_C^{-2l}$. For both counts
large, the global deficit satisfies
$$
                t-H(A\to B^n\to C^l\to D)\asymp\min(x,y).    \tag{11}
$$
In fact at equality sites on the first limiting transition
the deficit is comparable to $x$ by the first genuine
mismatch after the $B$ run, the sign in (9) and the
continuant estimates in the proof of (6). Similarly on the
last transition it is comparable to $y$. At any equality
site on the middle transition it is comparable to $x+y$
because the two changes have the same sign. All other
sites have uniform slack, proving (11).

For an interval $[v-R,v+R]$ with $|v-t|\le 2R$, values with
deficit at most $r$ need a bounded cover. For the rest
$\min(x,y)$ lies between constant multiples of $r$ and $R$
as lower and upper bounds respectively. Thus we can fix the
count realizing the minimum in $O(1+\log(R/r))$ ways. When
$|v-t|>2R$ we have only boundedly many ways, since the
deficit varies by a factor at most 3. For each fixed count
at each possible maximizing offset the remaining count varies
only one arm. On each parity this again gives a fractional-linear
function of $x$ or $y$. Its normalized denominator coefficient
is uniformly bounded in the fixed count, by the same matrix
limit used above at $(0,0)$. At the central transition the other arm is a fixed
additive term for this slice, which does not affect the
normalized denominator. The one-variable observation proves (10). There is no commensurability assumption on
$\Lambda_B,\Lambda_C$ here.

In particular (10) is stronger at an isolated derived
point than a bound on the number of values distinguishable
on one global scale. We have not established (10) for arbitrary
higher ranks with several different low cycles.
