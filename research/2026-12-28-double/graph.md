# Arbitrary synchronized cuts

## Two versions of the paired problem

At a cut in a two-sided stream let $X$ be its fractional future
$[0;a_1,a_2,\ldots]$ and $p$ its fractional past
$[0;a_0,a_{-1},\ldots]$. Use $Y,r$ for a second stream.
The height at the first future digit is $1/X+p$. Put
$F_k(z)=1/(k+z)$ with matrix $(0,1,1,k)$ in row order.
Moving a cut right across $k$ applies $F_k^{-1}$ to both
$X$ and $-1/p$.

We require an integral matrix $m=(a,b,c,d)$ with coprime
entries, $|\det m|=N$, satisfying, in projective notation,
$$
              Y=m(X),\qquad -1/r=m(-1/p).                     \tag{1}
$$
Take the larger of the two suprema of heights and retain finite
values. This defines $\mathcal M_N$. Independent changes of cuts
preserve (1) with $m$ changed by unimodular factors. For the
one-sided problem use the same cuts after stripping integer parts
from $x$ and $Nx$. The initial matrix is affine with integral
entries, primitive, of determinant $N$. Both finite pasts start
at zero, so that (1) holds using infinity. Heights have their
usual continued fraction limsup interpretation.

All primitive matrices of absolute determinant $N$ give the same
set $\mathcal L_N$ when substituted for multiplication by $N$.
Indeed unimodular row and column operations give
$m=U\operatorname{diag}(N,1)V$. To see it, reduce a smallest
nonzero entry to divide both other entries in its row and column
by Euclidean division, then clear them. If it fails to divide
the last entry, add the last row to the first and reduce again.
The pivot decreases at every such restart and the gcd forces
the final pivot to be a unit. Sign changes and a permutation
give the stated form. Unimodular transformations preserve eventual
tail equivalence. This follows on the generators by translation,
inversion and sign change, using
$1-[0;k,w]=[0;1,k-1,w]$ for $k>1$ and
$1-[0;1,j,w]=[0;j+1,w]$. Conversely a common infinite tail gives
such a transformation by multiplying prefix matrices. In particular
$\lambda(m(x))=\lambda(NV(x))$, and dimension is unchanged by $V$
by working on countably many compact pieces avoiding its pole.

## Bounds on the initial matrices

For (1) set
$$
 P(X,Y)=cXY-aX+dY-b,\qquad D=|cX+d|.
$$
At a zero, $|P_X|=N/D$ and $|P_Y|=D$. Substituting the second
zero into the bilinear expansion at the first gives
$$
 c=P_Y\,p/(1+pX)+P_X\,r/(1+rY).                                \tag{2}
$$
Moving the first cut right multiplies $D$ by $1/X$ (using the
old future). Moving the second right multiplies it by $Y$.
These statements follow by multiplying $m$ on the right by
$F_k$ or on the left by $F_k^{-1}$. Primitive normalization
only changes the overall sign. The inverse operations give the
backward rules.

In particular $\mathcal L_N\subseteq\mathcal M_N$. Choose cuts
tending to infinity in the stream realizing the larger limsup
and keep its height at the first future digit tending to that
limsup. Choose the other cuts tending to infinity with $D$
bounded above and below. Indeed the two products of reciprocal
futures tend to infinity, with bounded successive factors for
finite limsups. Compare them at the first crossing. Now (2)
bounds $c$, then $a,d$ and $b$. Take a subsequence with a constant
matrix and converging doubly infinite digit windows on both
streams. It satisfies (1), has heights at most the larger limsup,
and attains it at the marked digit.

For our upper tests use $N=100$ and heights at most $4.10026$
(two-sided), or limsups strictly below that bound (one-sided).
Only digits 1, 2, 3 are needed, eventually in the latter case.
A digit at least 5 violates the bound, then a 4 with two
neighbors at most 4 contributes at least $4+2/5$.
The same cut argument works arbitrarily far along both one-sided
streams. Start with a distant second cut and advance the first
until $D\ge5$. The last multiplier is less than 4, so $5\le D\le20$.
For (1) on two-sided streams we can start arbitrarily far to
the **left** of both specified sites. First move the second cut
far left so that $D$ increases indefinitely, then move the
first left until $D\le20$. Both cuts tend left, with final
$D\ge5$. Products diverge since all ternary tails are at most $4/5$.

All four fractions eventually lie in $[1/4,4/5]$. Normalize
$cX+d$ to be positive for this estimate. From (2),
$$
 |c|\le\tfrac45(D+100/D)\le20,\quad
 -11\le d\le36,\quad |a|\le36,\quad
 |b|\le\tfrac45(36+20)<45.
$$
[The enumeration](pair.py) solves $ad-bc=\pm100$ in these ranges,
testing primitivity and intersection of the range of $cX+d$ with
$[5,20]$. It retains sign crossings (including zero) at the
corners of the square for both $P(X,Y)$ and
$c+ar-dp-bpr$. Extrema of each bilinear function occur at corners.
Independent tests can only enlarge the list. There are 549 matrices
modulo sign before tightening the future bounds.

## The two graphs

Use the existing [39 words](../2026-11-24-near-4p1/necessary-complete.json)
as strings only. Both outward ternary tails at a digit lie in
$J=[2637/10000,3957/5000]$, since all three images lie inside
and cylinder diameters go to zero. For each 3 inside each word
bound its two remainders by applying the visible digits to $J$.
The greatest lower bound so obtained over the positions in that
word exceeds $4.10001$ for all 39 and $4.10026$ for 33. Write
$R_{39},R_{33}$ for the corresponding lists. A strict violation
is excluded eventually for one-sided streams by convergence of
the finite past error to zero.

Store the longest suffix that is a proper prefix of a forbidden
word on each stream. Reject a completed ban and trim states
without infinite continuations. For each surviving suffix,
alternate maximal and minimal possible digits greedily for 48
steps to enclose both extrema of its future. The CF branches
are decreasing, with disjoint ordered one-digit images, so
applying the two prefixes to $J$ gives rigorous outward bounds.

A vertex stores these two suffixes and $m$. Start with empty
suffixes at the initial matrices. Keep the vertex only if the
future rectangle meets $P=0$. At fixed $X$ this is a sign test
at the two $Y$ endpoints, whose expressions are affine in $X$.
Test the two ends, all interior roots and the intervals they
delimit. Write $z$ for the midpoint of the outer span of all
successful pieces. Read from $X$ if $(cz+d)^2\le100$, otherwise
from $Y$. The schedule only selects the stream. Try **every**
legal digit on it, updating the corresponding suffix and the
matrix as above and applying the same rectangle test. The search
terminates by exhaustion, as checked by the code.

| Rules | Admitted starts | Vertices | Edges | Infinite future | Bi-infinite | Edges there | Longest run on one stream there |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 39 | 518 | 8,348 | 10,093 | 7,066 | 899 | 1,047 | 2 |
| 33 | 518 | 7,733 | 9,423 | 6,570 | 841 | 983 | 3 |

The final graphs $G_{39},G_{33}$ come from repeated deletion of
sinks and then sources. Each splits as a large strongly connected
component (875 or 817 vertices), and two disjoint 12-cycles,
without intervening edges. The run bounds are checked by trimming
with only one stream enabled. Any path with a right-infinite
continuation is in this final graph after at most the original
number of vertices. It then reads both streams indefinitely.
Thus every permitted one-sided pair eventually has such a path.
For any two-sided pair start sufficiently far to the left as above.
Any desired finite window on either stream will be read within the
final graph. One may also extract limiting paths.

Conversely every infinite path in a final graph satisfies the
future equation at every cut. At a distant vertex choose any
zero in the future rectangle. Pull it back along the path.
Both prefix images shrink to the actual futures, and the
projective equation is closed. For the past equation push
related pairs forward from remote cuts. At each remote cut choose any projective
$x$ and $m(x)$ a fixed positive projective distance from the
two actual futures. This is possible uniformly by finiteness
of the matrices, for example by choosing among three fixed
distinct points and their three distinct images. The two inverse
prefix maps send these points to the negative reciprocals of
the limiting pasts. Indeed for prefix matrix $(a,b,c,d)$ the
inverse sends $x$ to $(dx-b)/(a-cx)$, and the distance to
$-d/c$ tends uniformly to zero away from the shrinking cylinder
(use $ad-bc=\pm1$ and $c\asymp d$). Here $c/d$ is the finite
reversed fraction. Taking the limit gives (1).
The suffix transitions ensure that all bans in use are avoided.
No height upper bound is inferred just from passing these bans.
