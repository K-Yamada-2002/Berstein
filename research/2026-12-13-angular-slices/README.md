# Exact scale changes at 4.2 and the length of a local comparison

Let $q=21/5$ and $S=L_3\cap M_3$. There are two independent results.

1. We increase the radii of two [relative distance bounds](../2026-12-13-projective-search/README.md).
   For every $|e|\le R$, **including both signs**,
   $\operatorname{dist}(q+e,S)\le |e|/(2B+1)$.

   | $B$ | Previous radius | New radius | Bound on a gap inside the new neighborhood |
   |---:|---:|---:|---:|
   | $10^{11}$ | $9\cdot10^{-33}$ | $1.7\cdot10^{-24}$ | $d/10^{11}$ |
   | $10^{14}$ | $10^{-112}$ | $6.8\cdot10^{-41}$ | $d/10^{14}$ |

   Here $d$ is the distance from $q$ to the nearer endpoint.
   Indeed the midpoint of a disjoint open interval of length $g$ gives
   $(2B+1)g/2\le d+g/2$ since $q\in S$. Both classical spectra
   inherit the bounds. For the much larger radius $10^{-3}$ the
   [previous $B=10^9$ result](../2026-12-13-moving-bands/README.md)
   still applies.
2. [The forbidden word length](memory.md) needed to approximate the
   **full** sublevel $X_q$ to height tolerance $\epsilon$ is
   $4\log(1/\epsilon)/\log(5+2\sqrt6)+O(1)$. The same pair
   `2111 / 1112` that changes scale in the first proof attains
   this worst growth rate. The [exact length](length.md) is
   $8n+13$ on a sequence of tolerance intervals, in particular
   **173** at $10^{-43}$. For the smallest finite labeled graph
   the lower and upper growth exponents both lie strictly between
   0.441 and 0.442.

A [conditional test with 34 sequences](#what-would-prove-interior)
suffices for interior. Its exact coverage hypothesis is open.
We have neither a new inclusion nor an actual gap. Berstein's
conjecture remains open. [Commands and experiments](experiments.md)
· [Rational return checker](returns.py) · [Full replay](verify.py)
· [Results](verification.json).

## Scaling the target and the angle together

Use the [three-ban construction](../2026-12-13-projective-search/README.md).
The outward arms have digits 1–3 and avoid `131,32313,31323`
separately. Mark a 3 and start both arms with `11`. Write $K$
for the allowed fractional tails after `11`, and $F_w$ for the
product of $\left(\begin{smallmatrix}0&1\\1&i\end{smallmatrix}\right)$
in word order, acting also as fractional linear maps.

Put $J=\left(\begin{smallmatrix}4&3\\3&-4\end{smallmatrix}\right)$.
Append a pair of even-length words with matrices $U,V$ satisfying
$U^\mathsf T J V=J$ and ending in `2111 / 1112`. Write

$$
 (c,d)=(1,2)V,\qquad r=c/d,\qquad t=\frac{1-2r}{1-r}.
$$

For $x,y\in K$, let $Y=F_{11}(y),\ Z=6/5-F_{11}(x)$ and
$D_t=Y/(1-tY)-Z/(1-tZ)$. With $H$ the actual marked height,

$$
 H-q=\frac{D_t(x,y)}{(d-c)^2}. \tag{1}
$$

This is the [matched height identity](../2026-12-13-projective-search/limit.md#exact-scaling-and-approximation).
Indeed the displacement numerator after clearing denominators is
$(x,1)J(y,1)^\mathsf T$. The right bottom row is $(c,d)$ and
the left one is $(1,2)U=((4d-3c)/5,(3d+4c)/5)$ by the matched
identity and determinant one. Substituting these rows gives (1).

Write $A=F_{1112}=\left(\begin{smallmatrix}2&5\\3&8\end{smallmatrix}\right)$.
The simple return has matrices $A^\mathsf T,A$. Use

$$
 \lambda=5+2\sqrt6,\qquad \rho=\lambda^2=49+20\sqrt6,\qquad
 \beta=\frac{2\sqrt6-3}{3},\qquad
 \alpha=\frac{2\sqrt6-3}{5}.
$$

The columns $(\beta,1)^\mathsf T,(\alpha,1)^\mathsf T$ are positive
eigenvectors of $A,A^\mathsf T$ for $\lambda$. Choose
$D=2^{48}$, $P=109107459634934$, $t_0=P/D$, and set

$$
 N=2+\beta-t_0(1+\beta),\qquad h=(1+\beta)/N,\qquad
 G_t=(1-h(t-t_0))^2D_t,\qquad k(V)=(c\beta+d)/N.
$$

The factor satisfies
$(d-c)(1-h(t-t_0))=k(V)$. Hence

$$
 H-q=\frac{G_t(x,y)}{k(V)^2},\qquad
 k(VA^n)^2=\rho^n k(V)^2. \tag{2}
$$

This scale change is exact for **every** incoming row. The angle
still changes, with $r\mapsto(3+2r)/(8+5r)$. Its attracting
fixed point is $\alpha$. The two angle intervals below are
invariant under this update in $r$ coordinates.

## The two finite windows

For the parameters in each row we verify

$$
 \forall\ |Dt-P|\le w,\quad \forall\ L\le D|u|\le H_1,\quad
 \exists x,y\in K,\qquad |G_t(x,y)-u|\le |u|/(2B+1).
 \tag{3}
$$

| $B$ | $w$ | $L$ | $H_1$ | Positive runs | Negative runs |
|---:|---:|---:|---:|---:|---:|
| $10^{11}$ | 15000 | 233624230669 | 267401227876 | 1,221,793 | 1,237,616 |
| $10^{14}$ | 5000 | 236420980436 | 236440180436 | 1,625,068 | 1,566,027 |

The new point is how to keep the shared angle in the endpoint test.
Set $X=Y/(1-t_0Y)$, $W=Z/(1-t_0Z)$ and $\delta=t-t_0$. Then

$$
 G_t=(X-W)\frac{(1-h\delta)^2}{(1-\delta X)(1-\delta W)}.
$$

At the projected endpoints $0.7\le X,W\le0.9$ by the integer
enclosures. We have $0.816<h<0.817$ and $|\delta|\le10^{-5}$.
The numerator of the fraction minus its denominator is
$\delta(X+W-2h)+\delta^2(h^2-XW)$. It follows that

$$
 |G_t-G_{t_0}|\le |\delta|\,|X-W|/4. \tag{4}
$$

In a product of two prefix hulls let $M$ bound the largest absolute
value of $X-W$ at the two sum extremes. The same $M$ works at
all four corners. Every moving knot combines separate convex
interpolations on the two sides. Its change after the common
scaling is a convex combination of the four corner changes,
so (4) costs at most $Mw/(4D)$ at either end. This bound keeps
the cancellation of the two arms even at small displacements.
In [coupled.patch](coupled.patch) the integer `h0` bounds $DM$,
and the endpoint scale is $1024D$, giving the upward-rounded
correction `ceil(h0*w*256/D)`.

For the shapes, derivative ratio and denominators, the
[moving-band argument](../2026-12-13-moving-bands/README.md)
uses the **full** interval of $t$ before the common scaling.
Multiplying the two placements by the same positive number
multiplies their error by that number. We reserve $10001/10000$
since $(1-h\delta)^2$ is smaller than this. As in the [earlier
projection](../2026-12-13-projective-search/README.md#projection-and-return-to-physical-height),
use `11 / 11` with the arms exchanged, round each run inward,
and pay for the error at its starting distance. The frontier then
advances across a whole interval of targets, for **every** $t$ in
the box. The verifier rechecks all 6,105,675 fixed rows, the
analytical starting estimates, the graph and both signs.
The extra product with $10001$ is below $2^{112}$ and the product
in the drift calculation below $2^{106}$, within signed 128 bits.
The earlier ratio and denominator bounds are unchanged.

## What would prove interior

A seed is a fixed word pair followed by any number $n\ge0$ of simple
returns. The [34 seeds](34.txt) give 34 specified sequences of rational
angles by `t` in (1) applied to $VA^n$. Each stays in the first angle
box and tends to $(1-2\alpha)/(1-\alpha)$.

**Sufficient condition.** If (3) held with zero error for the first
window on each of these 34 sequences, at all sufficiently large $n$
on that sequence, then $q$ would be interior to $S$. The common
angles do not depend on the sign. Exact coverage at the limit alone
has the weaker [quadratic consequence](../2026-12-13-projective-search/limit.md).

To prove this and use the actual finite error bound, write
$g_i=k(V_i)^2$ in file order. [returns.py](returns.py) checks

$$
 g_i<g_{i+1},\qquad Lg_{i+1}\le H_1g_i,\qquad
 L\rho g_1\le H_1g_{\rm last}.
$$

Thus the intervals $[L,H_1]/(Dg_i)$ overlap consecutively and
meet the next copy divided by $\rho$. All their copies under
division by $\rho^n$ cover $(0,H_1/(Dg_1)]$. For the 34 seeds
the radius is at least $5.8\cdot10^{-26}$. With the
[35 seeds](35.txt) it is at least $1.7\cdot10^{-24}$. Choose the
appropriate $i,n$ for $|e|$ and put $u=e g_i\rho^n$. By (2),
the relative error in (3) passes unchanged to the physical height.
For the sufficient condition, $n$ necessarily tends to infinity as
$e$ tends to zero, so any finite initial exceptions are harmless.

For a single window of this width and this same repeated return,
**34 is optimal for covering the scales**. Taking logarithms modulo
$\log\rho$, each seed contributes at most $\log(H_1/L)$ of length
to the circle for a fixed sign. The checker verifies
$(H_1/L)^{33}<\rho<(H_1/L)^{34}$. This counts only the scale
cover, irrespective of whether the required target values are attained.

## Three successive choices for the narrower window

The second window is much thinner. Instead of listing all products
of word pairs, use [three layers](layers.txt). Read the file backwards
by layers for construction. Their input-to-output conditions are

| Number of choices | Incoming $r$ | Outgoing $r$ |
|---:|---|---|
| 480 | $1/2$ | $I_2$ |
| 200 | $I_2$ | $I_1$ |
| 200 | $I_1$ | $\lvert Dt-P\rvert\le5000$ |

Here $I_1,I_2$ have common center $0.37979589711327124$ and radii $26/10^6$ and $31/10^6$ respectively.
The first pair starts after `11 / 11`, the others have incoming
contexts `11 / 12`. Every pair ends in `2111 / 1112`. For the right
matrix $V=\left(\begin{smallmatrix}a&b\\c'&d'\end{smallmatrix}\right)$,
the new ratio and the factor multiplying the current squared scale
are

$$
 r'=\frac{ra+c'}{rb+d'},\qquad
 g(r)=\left(\frac{\beta(ra+c')+rb+d'}{1+\beta r}\right)^2 .
$$

Both are monotone on the incoming interval, as the fractional
expressions have positive denominators, and the latter is positive.
Test the endpoint images and take bounds $g_-\le g(r)\le g_+$.
The checker encloses $\sqrt6$ between consecutive multiples
of $10^{-40}$ and uses rational operations.

Represent positive amplitudes in units of $L/D$. A record
$([a_0,b_0],c)$ with $[a_0,b_0]\subseteq[1,\rho]$ means that
all amplitudes

$$
 z\rho^{-m},\qquad z\in[a_0,b_0],\quad m\ge c
$$

can reach the desired window using the remaining layers followed
by a nonnegative number of simple returns. This holds for every
angle in the indicated incoming range. Initially, after all three
layers, the record is $([1,H_1/L],0)$. One can take exactly $m$
simple returns by (2).

A word with gain bounds $g_-,g_+$ gives the following record
earlier in the construction, for a nonnegative integer $j$,

$$
 \left(\left[\frac{\rho^j a_0}{g_-},\,\frac{\rho^j b_0}{g_+}\right]
       \cap[1,\rho],\ c+j\right).
$$

Indeed $z g(r)/\rho^j$ belongs to the old interval and $m-j\ge c$.
The exact checker tries three adjacent exponents starting near
$\log_\rho g_-$. It rounds the normalized gains outwards and the
new intervals inwards at scale $10^{18}$. For convenience it uses
the upward rounding of an upper bound for $\rho$ in place of
the endpoint $\rho$ throughout. The same implication holds for
this slightly extended domain, and we only need the part through
$\rho$ at the end.

We merge overlapping closed intervals at equal cost $c$ and skip
costs over 20. At the final step we may increase any lower cost
to 19. The successive unions, ignoring cost only for reporting,
have 126, 7,389 and **one** component. At the start the records
of cost at most 20 cover $[1,\rho]$ and the first interval of cost 19
contains $[1,9.6]$.

The amplitude before any layer is
$|e|((\beta+2)/N)^2D/L$. For $|e|\le6.8\cdot10^{-41}$ this
is at most $9.6\rho^{-19}$ by rational comparison. Every positive
amplitude through this bound is therefore covered. Indeed the
exponents $m\ge20$ give $(0,\rho^{-19}]$ and $m=19$ supplies
the rest. All simple returns are appended **at the end**, preserving
the last angle box. This proves the second bound from (3).

## Realization in both spectra

All pairs in the three files pass the legality and matrix checks
of [the previous construction](../2026-12-13-projective-search/scale.py).
The longest suffix equal to a proper ban prefix is `1` after
`2111` and empty after `1112`. Thus both tails allowed after
`11` can be attached. At $e=0$ indefinitely repeating the simple
pair gives height $q$ by (1) and contraction of both cylinders.
The [two radius-12 checks](../2026-12-04-finite-guard/README.md)
give the bound $4.19761$ at every other position. Each marked height
above is strictly larger and therefore in $M_3$.

Concatenate increasingly long centered pieces of that word,
separating them by at least five 2s. The bans are closed under
reversal, none starts or ends with 2, and none crosses an entire
separator. Local limits far from the marks therefore obey the
ordinary bound. At bounded offsets continued fraction contraction
recovers the original heights, and at the marks the central height
is approached. This gives the required limsup in $L_3$.
