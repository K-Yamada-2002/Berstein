# Two families of rational centers

Fix a sign and a compact range of magnitudes in $(0,\infty)$.
For dyadic $R=2^{-j}$ write $M=1/R$. A word $W$ below gives a
positive center
$$
 \theta_W=\frac{M}{f(c_W,d_W)},\qquad
             f(x,y)=y^2 f(x/y,1),                             \tag{13}
$$
and we need only the words with $\theta_W$ in that range.
In either family $f$ is an integral binary quadratic form with
nonzero discriminant, and $f(r,1)$ is positive and bounded away
from zero on $[0,1]$. Thus $\ell_W\asymp R$.

## I. Actual nearby heights

For the marked problem use the
[Farey neighbor construction](../2026-12-29-heights/windows.md#farey-neighbors-at-41-and-43)
at $q=41/10$ or $43/10$. Here $W$ is the completed second
stream $B_0$ of [the lower bound](sharp.md#matching-lower-bounds),
built from a fixed entrance and connector to the recurrent
singleton, any even-length loop of the deterministic graph
there, and the fixed completion. Choose the parity for the sign
once. One lift per loop label suffices. We have
$$
 f(x,y)=-7x^2+17xy+4y^2,\qquad
         r=q\pm R\theta_W\in S\cap L_3\cap M_3 .
$$
Here $S$ is the set where the arm dimension varies in every
neighborhood. The actual denominator of $r$ is $f(c_W,d_W)/10$.
The strict noncentral bounds and Lagrange padding are those of
the original construction. In particular this family supplies
actual marks independently of the return test below.

## II. Diagonal translations

Take a primitive suffix graph with reversal-invariant forbidden
list, each forbidden word containing a 3, as in the
[transposed return construction](../2026-12-29-returns/returns.md).
Use $o$ at the 2-loop. Write $W=2^k V2^k$ where $V$ ranges over
loop words at $o$ and $k$ exceeds the maximum forbidden length.
Set
$$
          n=f(c_W,d_W),\qquad f(x,y)=x^2+3xy+3y^2 .
$$
Take $A,B$ to be $W\,12\,W^*$ and $W\,21\,W^*$ in the order
giving $b_A<c_A$. Both are legal loops. Indeed the central
portion between the two copies of $V$ only uses 1 and 2,
the pads shield every join, and the reversed padded $V$ is
legal. The two matrices are transposes, with determinant one.
Their common bottom right entry is $n$, and $c_A=b_A+1$ by
taking the skew of $W[12]W^{\mathsf T}$. Thus
$$
 T_{1/n} A=B\begin{pmatrix}1&0\\1/n&1\end{pmatrix},\qquad
             T_{1/n} A[e]=B[e]T_{1/n}
                     \quad(e=1,2).
$$
Switch $A,B$ for the other sign. Both identities realize the
exact error threshold of [the integer test](grid.md), the first
with $\ell_A=\ell_B=1/n^2$. In the second identity we may use
any succession of choices of $e$. The initial twos reset after
each binary separator. By contraction there are two tails
at $o$ of difference $1/n$, with matching separator code.
This gives a set of contacts of dimension $\gg 1/\log n$.
For example the two first-side branches have disjoint images
on $J$, and minimum derivative at least $(6n)^{-2}$ there.
A uniform binary law stopped at the first crossing of a
diameter has the corresponding power ball bound, by bounded
distortion and disjointness. This family concerns a difference
of tails, with no assertion of a new interval of spectral heights.

## Concentration in short windows

Let $\delta$ be the dimension of the graph providing the words
$V$ between the fixed ends. In I this is the full marked
dimension and in II it is the original tail dimension. Write
$\nu_M=M^{-\delta}\sum_W \delta_{\theta_W}$, with one atom
per word. On the interior of the fixed range these measures
converge weakly on compactly supported tests to a measure
with positive continuous density. Also for every sufficiently
small fixed $\beta>0$ and every $\theta$ in a compact subinterval
of the interior,
$$
     \#\{W:|\theta_W-\theta|\le M^{-\beta}\}
                         \asymp M^{\delta-\beta}.              \tag{14}
$$

Here is a proof that also covers the definite form in II. The
graph for the variable word can use pairs of edges for even
lengths in I, as in the [original count](../2026-12-29-transpose/count.md#return-graphs).
In II we may likewise use even loop lengths throughout. Let
$W=I V E$ with $I,E$ fixed. For a small $\omega>0$ stop
inside $V$ from its right end at the first word of scale at
most $\omega$. Include $E$ in the resulting suffix $Y$ but not
in the scale test. Let $V'$ be the remaining variable part.
The stopping rule depends only on the suffix. The finitely many
possible paths ending at the prescribed final vertex are all
used, grouped by their start. Their scales are comparable to
$\omega$ and
$$
                     \sum_Y\ell_Y^\delta\asymp1 .
$$
For the upper bound count all comparable cylinders from each
starting state. For the lower bound, take words from the
prescribed vertex stopped at a small constant times $\omega$,
then append bounded connectors to the final vertex. They give
$\gg\omega^{-\delta}$ paths, and cutting backwards loses
only boundedly many initial digits. This also works with pairs
of edges. The fixed ends change constants only.

Let $z=F_Y(0)$. It belongs to an outgoing digit interval (or
pair interval) of the current vertex when $\omega$ is small.
With $y=F_{V'}(z)$ and $L=\log(M\omega)$, we have
$$
 \theta_W=a_Y(y)\exp(L-t_{V'}(z,z))(1+O(\omega)),\qquad
 a_Y(y)=\frac{\ell_Y |F_I'(y)|}{\omega f(r_Y,1)}.
$$
This follows from $r_W=r_Y+O(\omega)$ and the chain rule.
The functions $a_Y$ have uniform positive lower bounds and
uniform $C^1$ bounds.

For a fixed smooth compactly supported test $\chi$ apply
[renewal (2)](../2026-12-29-diagonal/operator.md#the-two-argument-operator)
with equal arguments at $z$ and test
$$
                   e^{\delta v}\chi(a_Y(y)e^{-v}).
$$
Multiply by $\omega^\delta$ to recover the unweighted counts
scaled by $M^{-\delta}$. For fixed small $\omega$ let
$M\to\infty$. The discarded relative errors cost
$O_\chi(\omega)$ after summing, since the total masses on
compact ranges are bounded by cylinder counting. The main term
is $c_\omega\int\chi(\theta)\theta^{-1-\delta}\,d\theta$,
by substitution in $v$, with $c_\omega$ positive and bounded
above and below independently of $\omega$. Along any sequence
of $\omega$ tending to zero with $c_\omega$ converging, the
error vanishes. This proves the weak limit with a fixed
positive constant for the full sequence of $M$.

For (14) take $\omega=c_0 M^{-\beta}$ with $c_0$ sufficiently
small, and bound the window by smooth inner and outer test
functions of width comparable to $M^{-\beta}$. The error in
(13) caused by freezing $r_W$ fits within the difference of
the windows. The main term after summation is comparable to
$M^{-\beta}$. The total renewal error is
$O((M\omega)^{-\eta'} M^{(N+1)\beta})$ since
$\omega^\delta$ times the number of suffixes stays bounded.
For small fixed $\beta$ the error is of smaller order.
The count on a fixed interval also follows from weak convergence.

Different words giving the same center have multiplicity
$O_\epsilon(M^\epsilon)$ for every fixed $\epsilon>0$.
Indeed the bottom row is primitive, of size $O(\sqrt M)$.
The forms have discriminants 401 and $-3$, respectively, so
the [primitive binary form bound](../2026-12-29-heights/separation.md)
applies. A given bottom row gives at most two words, from the
finite continued fractions of $c_W/d_W$. In particular in II
there are $M^{\delta-\beta+o(1)}$ **distinct** denominators
in (14), or $M^{\delta+o(1)}$ in any fixed nondegenerate range.

These exponents for II are sharp even allowing *all*
nontrivial returns to any fixed finite set of rational matrices,
with $u=1/n$ up to constants and $\ell_A\gg1/n^2$.
Indeed for $n\asymp M$ a prefix $P$ at scale $R$ in (3)
allows only boundedly many $Q,D$. For fixed $P,Q,D$ the
permitted $1/n$ are within an interval of length $O(R^3)$,
which is less than the spacing of order $R^2$. There are
$O(M^\delta)$ such prefixes $P$. In the smaller window of
(14) one may instead use (10) of the
[pointwise bound](sharp.md#a-scalar-condition-at-scale-r)
with $\psi$ constant equal to $\pm M/n$. Replacing the magnitude
of that constant by $\theta$ costs $O(M^{-\beta})$.
Use (11) with that relaxed error $w=M^{-\beta}$ and the same
renewal argument to count $O(M^{\delta-\beta})$ possible $P$.
All upper bounds use fixed constants, independent of $n$.
