# Arbitrary Cantor subsets on both sides

## Statement and application to Berstein

In the [product tree](README.md), let both coordinates be Cantor
subsets of $C(3)$ followed by arbitrary separate $C^1$
diffeomorphisms. A *local restriction* means a supported cylinder
in which every continuation obeys the restriction. It can be
different on the two sides. The rest of each set is unrestricted.

**Computer-assisted theorem.** No tree exists even with $k=1.001$
in either of the following cases.

* Each coordinate has a local restriction excluding the three
  factors $1313,3131,21312$.
* Just one coordinate has a local restriction excluding $131$.
  The other can use all three digits freely.

If both sides have a local restriction excluding $131$ the
conclusion holds even at $k=1.02$. None of the sets need a finite
description. All descendants can be pruned independently **before**
running the tree.

In particular put $m=(\sqrt{21}-3)/6$, $M=3m$. For a bi-infinite
word of Markov height below
$$
 T=3+\frac{1}{1+M}+\frac{3+m}{4+m}
   =4.32372293656\ldots
$$
the digits are ternary. Indeed a digit $\ge5$ is impossible and
with digits through 4 a 4 gives at least $4+2/5$. The 3 flanked
by $1$ and $13$ (read outwards) gives height at least $T$.
The 3 between two outward $12$ gives at least
$3+2(2+m)/(3+m)>4.387$. Thus all three factors are excluded.
The strict numerical comparisons follow already from
$4.58257569495<\sqrt{21}<4.58257569496$. The same eventual
restriction holds along each forward orbit with limsup below $T$,
by compactness of translates after discarding initial large digits.
If every address in a Cantor coordinate is eventually restricted,
some nonempty cylinder is uniformly restricted past a common
depth, by the closed-set form of Baire's theorem. One can also
prove this by nesting cylinders to force infinitely many violations
if there were no such cylinder.

This rules out the specified product proof in the **entire remaining
part** of Berstein's target below the
[verified interval](../2026-12-28-shift/). Even a method allowing
a different cap at each realized point has this obstruction if all
its arms are eventually restricted. It does not address a tree in
which descendants can be discarded depending on the opposite
point or on the desired sum. The
[projective example](../2026-12-28-projective/) actually covers
intervals under exactly these three bans.

## Conditional pair elimination

Take two very deep supported cylinders, one in each coordinate,
both with points outside the cylinder. Cover their possible points
in local monotone coordinates by two finite lists of disjoint
closed intervals. Suppose the exterior separations are at least
$e_A,e_B$ in these coordinates. The exact meaning of the scale
and distortion bounds is given below.

Start with every pair of list entries. The invariant is that the
product of **all** occupied indices in the two cylinders is
present. Fix a surviving pair $(x,y)$. The possible occupied
indices on the first coordinate are contained in row $y$.
Those on the second are contained in column $x$. This conditional
restriction is essential.

In a row group some consecutive surviving intervals containing
$x$. Its hull width $w$ is an upper bound for the diameter of the
corresponding actual portion, if $x$ is occupied. The minimum $g$
of the left and right separations to the remaining intervals in
the row (ignoring missing sides), capped by $e_A$, bounds the
separation from below. Do likewise with a column group containing
$y$, giving width $v$ and separation $h$. **Delete** $(x,y)$ if
$$
                      f w < h,\qquad f v < g.                \tag{3}
$$
Here $f$ includes both the allowed $k$ and the worst relative
distortion between the two coordinates. If the pair were occupied
on both sides, these portions would be nonempty, proper and violate
the [scale test](README.md). Indeed, follow a retained actual pair.
Whichever piece is first contained in its portion leaves too little
room to make the other separation. Even if a portion has width
larger than its own separation, subdividing within it does not
invalidate the argument. Thus the invariant is preserved.
Simultaneously deleting a batch certified using the previous
relation is sound. An empty relation is a contradiction to the
two supported cylinders. Nonempty residuals have **no** positive
meaning.

The first implementation groups the current row by recursively
splitting its largest gap. At each node the smaller of the
previous exterior bound and that gap is a valid separation
for each child. For a fixed pair, walk from its two leaves toward
their roots. As one width increases the first opposite ancestor
with enough separation can only move upward. Every deletion uses
the two strict tests (3). Completeness of this scan is not needed
for a negative certificate. The second implementation grows
intervals in the reverse order, sorting gaps from smallest to
largest and recording the two pieces before each join. It tests
the inequalities with a list of row events during a column sweep.
Both work on integer outer endpoints.

## Scale and past of a deep prefix

Write $F_d(x)=1/(d+x)$ and let $(c_u,q_u)$ be the bottom row
of the matrix of $F_u$. Use
$$
 r_u=c_u/q_u,\qquad
 D_u=(q_u+c_u/2)^{-2},\qquad X_r(x)=(1+r/2)^2x/(1+rx).
$$
Before the final coordinate change, the cylinder map is
$F_u(0)\pm D_u X_{r_u}(x)$. Also
$$
 r_{ud}=\frac1{d+r_u},\qquad
 \frac{D_{ud}}{D_u}=\left(\frac{1+r_u/2}{d+1/2+r_u}\right)^2.       \tag{4}
$$
The past $r_u$ is the reversed finite continued fraction. For all
sufficiently long words it is inside $J=[.263,.792]$, by uniform
decay of cylinder lengths and the strict inequalities for $m,M$.
In particular it lies in one of the following bins, by the last
digit:
$$
\begin{array}{c|c|c}
 d&1000\,r_u\text{ range used}&1000\,r_0\text{ centers}\\
 \hline
 3 &[263,307]&285\\
 2 &[358,442]&400\\
 1 &[558,640],[640,720],[720,792]&599,680,756 .
\end{array}
$$

**Exterior distance.** Any outside point first diverges at some
digit $d$ after a common prefix $v$, with $vd$ a prefix of $u$.
At a $1$ versus $2$ cut the original first-digit gap is $>.116$
and the right edge of that gap is $<.559$. At a $2$ versus $3$
cut these bounds are $>.05$ and $<.359$ respectively. Write $r=r_v$.
After $F_v$, a first-digit gap of length at least $a$ up to
right endpoint $b$ has width at least
$$
              a\left(\frac{d+.5+r}{1+b r}\right)^2 D_{vd}.
$$
Use the first cut for $d=1$ and the appropriate cut for $d=2$.
For $d=3$ use the second cut. The coefficient exceeds $.25$ in
all cases and $.54$ for $d=3$, as is checked at $r=0,1$ by
monotonicity. For nonadjacent digits we may use the cut adjacent
to $d$. By (4) this gives at least $.25 D_u$. If $u$ ends in 3,
we get at least $.54 D_u$ even for an earlier divergence since
the final factor in (4) is at most $1/9$.

Fix the absolute derivative $L$ of the coordinate change at a
selected supported point in this cylinder. Throughout a sufficiently
deep cylinder the derivative ratio to $L$ lies between $.999$ and
$1.001$. For the exterior bound apply the same estimate just to
the initial segment of length $.25D_u$ or $.54D_u$ from the
cylinder point towards the outside point. This is uniform by
continuity and the positive minimum absolute derivative. Thus in
units $L D_u$ we may safely cap nominal separation by $.2$, or
$.5$ when using the final 3. The small distortion factors below
also fit these margins.

## Two cases for finding the cylinders

In each supported restriction, either there are occurrences of
$131$ ending arbitrarily deep in supported prefixes, or some
deeper cylinder is entirely free of $131$ on subsequent digits.
Use the latter possibility whenever present.

**First case.** Both sides have such $131$-free cylinders. Follow
one address in each as far as needed, with the derivatives at
these points fixed. The geometric scale on either address is
$L D_u$. Fix a very deep first scale and stop the other on first
falling to at most $3.5$ times this scale. Each step in (4) has
factor at least $1/12.25$, so after swapping sides if necessary
the ratio $R$ of second to first scales is in $[1,3.5]$.
Both prefixes can be made arbitrarily deep.
Use nominal coordinates $X_{r_0}$ and $R_0 X_{s_0}$, where
$R/R_0\in[.97,1.03]$. The 22 overlapping choices of $R_0$
in [the generator](pairs.py) cover this range of ratios with
all 25 choices of shape centers.

The shape derivative ratio at $x\in J$ is
$$
    \frac{X'_r(x)}{X'_{r_0}(x)}
       =\left(\frac{(2+r)(1+r_0 x)}{(2+r_0)(1+rx)}\right)^2 .
$$
It is monotone separately in $r,x$, so testing corners suffices.
With the change of coordinate this ratio lies in
$[.979,1.021]$. Hence in units of the first scale each actual
width is at most its nominal bound times $1.021$ on the first
side or $1.021 R/R_0$ on the second, and each exterior or
internal separation is at least the nominal bound times $.979$
or $.979 R/R_0$, respectively. The nominal exterior caps used
are $.2$ and $.2 R_0$ with the latter increased to $.5 R_0$
when the second prefix ends in 3. Taking $f=1.10$ in (3) covers
$k=1.02$ in both directions.

**Second case.** On one side choose a supported prefix ending in
$131$ arbitrarily deep. In the first claim both continuations
avoid the three stated factors. In the second claim, if we
could not use the first case, we can choose the unrestricted side
for the $131$ ending and the other side avoids $131$.
There is no need to impose bans crossing the selected prefix.
The first shape is in $[.780,.792]$ by (4), with center $.786$.
Its derivative ratio before the final change lies in
$[.998,1.002]$. Use the same five bins on the other side,
with derivative ratios in $[.984,1.016]$.

Now stop the second scale at the first step bringing
$R\le 2.5$. By (4) the lower bounds on $R$ are $.225,.415,.915$
for last digits $3,2,1$ respectively. Use overlapping choices of
$R_0$ covering these ranges with $R/R_0\in[.978,1.022]$.
There are 170 cases. The nominal exterior caps are as before,
**including the factor $R_0$ when it is less than one**.
The two checks for $k=1.001$ and $f=1.045$ are
$$
 \frac{1.001^2}{.999}\frac{1.002}{.984\cdot .978}<1.045,
 \qquad
 \frac{1.001^2}{.999}\frac{1.016\cdot 1.022}{.998}<1.045 .
$$
One $1.001$ here is the allowed split factor and one is for
the derivative. As before the lower factors apply also to actual
exterior separations.

## Exact finite computation

[The generator](pairs.py) composes fraction matrices and rounds a
lower endpoint down and an upper endpoint up in units of $10^{-10}$.
Stop at width at most the floor of $10^{10}$ divided by the trial
divisor in these units. The first case uses residual hull $J$.
The two anchored tests first enclose eight further allowed digits
before appending $J$. The hull recursion needs only four digits
of context since the longest ban has length five. It ignores
possible extra restrictions across the root. The digit maps are
decreasing and their images disjoint, so one obtains the extrema
by using the largest and smallest legal digits with the opposite
child extrema. The programs check that list entries are strictly
separated. A job is retained for finer subdivision if any pair
survives after stabilization or 60 rounds. Endpoints, distances
and the comparisons after scaling by the integral factors are
well inside signed 64-bit arithmetic with the asserted input bounds.


Replays from the repository root, with Python 3.12.2 and C++17:
```sh
h=research/2026-12-28-presentation
python3 -BS "$h/check.py"
CXX=g++-14 python3 -BS "$h/pairs.py"
CXX=clang++ python3 -BS "$h/pairs.py" --direct
```

The local first compiler was GCC 14.2 with the macOS SDK selected.
The second run used Apple Clang and the additional options
`-fsanitize=undefined -fno-sanitize-recover=all` through a compiler
wrapper. [The recorded output](pairs.txt) matches for both.
[The second generator](exact.py) computes alternating greedy
extensions directly with fractions and compares every list to the
first. [The second sweep](direct.cpp) is independent of the
[recursive split implementation](pairs.cpp). They share grid
selection, the input convention and the mathematical estimates.
An early comparison stopped at an incorrect end of the list in
the alternative sweep and was interrupted after the mismatch.
In the final sweep the list is ordered by **decreasing** width
and separation as read. Failure of the separation bound terminates
the scan, while failure of the width bound alone must advance it.

|Restrictions|Factor $f$|Jobs|Pending after each successive divisor|
|---|---:|---:|---|
|$131$ both|1.10|550|533, 215, 17, 0|
|three words both, anchored|1.045|170|88, 10, 1, 0|
|unrestricted vs $131$, anchored|1.045|170|40, 1, 0|

This concludes the two-case proof. The contradictions are exact
finite consequences of a hypothesized tree, including all possible
initial relative scales and pasts. They do not require any limiting
inference from the absence of floating-point survivors.
