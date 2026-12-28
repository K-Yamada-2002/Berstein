# A uniform local bound for fibers at either end of a gap

28 December 2026. Analytical continuation at `e90834243b23bb35816649fbc1a32cbbe8d0729c`,
pinned upstream `3d149dc34f94e67fee0bd2a9a51642a9ba8fd537` unchanged.

Let $h_i$ be the Perron heights of a two-sided word $a$ in positive
integers, with
$$
 x=[0;a_{-1},a_{-2},\ldots],\qquad y=[0;a_1,a_2,\ldots],
 \qquad h_0=a_0+x+y,\quad H=\sup_i h_i.
$$
Use $X_t=\{H\le t\}$, its one-arm dimension $d(t)$ and the
support $S$ of variation of $d$, as in the
[principal component result](../2026-12-28-components/support.md).
In particular $S\subset L\subset M$ in $(4.082,4.52173)$.
Consider the approximate centered pairs
$$
 D_t(\epsilon)=\{(x,y): H\le t+\epsilon,\ |h_0-t|\le\epsilon\}
$$
where the conditions must hold for a common word. Thus $D_t(0)$
records **all** centered maxima at $t$, including those outside
the recurrent components.

## Scope at a glance

Assume $D_t(0)$ is nonempty. A gap on one side means an open
interval on that side disjoint from the indicated closed set.
The endpoints themselves are allowed in the set.

|Hypothesis|Assouad dimension of centered maxima and either arm|
|:--|:--|
|Right endpoint of any bounded gap of $M$|[zero by localization of the prediction argument](general.md)|
|One-sided $S$-gap, anywhere in $[4.1,4.52]$|[strictly below .06](middle.md)|
|Missing $S$ on the left in the split ranges below|[zero, with the rate (1)](#theorem)|
|Missing $S$ on the right in the split ranges below|[finite fibers, with error constant one](corners.md#a-sharp-localization-and-the-spectrum-on-the-right)|

A gap of $L$ or $M$ inside the target suffices in each corresponding
row about $S$. Each statement also gives estimates down to
scale $r$ for near-maximizers with error at most $r$.
The small-power loss in the middle row concerns the remaining
range where we have only a weighted split test.

The [four-point argument](upper.md) gives the asymmetric
upper-gap improvement directly. The [graph proof](corners.md)
additionally localizes every sufficiently accurate approximation
to the exact set on the split ranges. It gives
[upper box bounds on the right](corners.md#upper-box-bounds-even-without-the-split-lemma)
even on the remainder of the target.

There are [consequences for the dimension function](variation.md).
At **both ends** of any gap of $S$ in $[4.1,4.52]$, the derivative
of $d$ is zero. At **every left endpoint** in $(4.082,4.4)$ we
also obtain the two-sided comparison
$$
              d(t)-d(t-r)\asymp_t r^{2d(t)}
              \quad (r\downarrow0).
$$
Here the two inequalities estimate a single increment from the left.

## Theorem

Let $t$ lie in the [set $V$ of verified split ranges](../2026-12-28-bands/README.md#results)
below $4.311801590503168319$. In particular the statement covers
the part of $[4.1,4.52]$ still undecided in those ranges.
Assume that for some $g>0$ at least one of
$$
                 (t-g,t),\qquad (t,t+g)
$$
misses $S$. We do not assume $t\in S$. This includes the
corresponding one-sided gap hypothesis for $L$ or $M$.
If $t\in M$ then
$$
                       \dim_{\rm A} D_t(0)=0.
$$
Here $\dim_{\rm A}$ is Assouad dimension. The conclusion
holds also for either coordinate projection.
More precisely, for **all** $0\le\epsilon\le r<R\le1$ and all
centers $v$ in the plane,
$$
 N_r\big(D_t(\epsilon)\cap B(v,R)\big)
 \ \le\
 \exp\!\left(\frac{\log^2(1+\log(R/r))}{\log 3}
             +O_{t,g}(1+\log(1+\log(R/r)))\right).             \tag{1}
$$
Here $N_r$ counts balls of radius $r$ in the maximum norm and
logs are natural. The same estimate holds when the ball condition
only restricts the first coordinate, or only the second.
Consequently any positive Assouad dimension in one such exact
fiber, or either coordinate projection, forces $S$ to accumulate
on **both** sides of $t$.

The earlier [endpoint-fiber theorem](../../theory/verified/gap-endpoint-fibers.md)
gives an upper box dimension of zero at right endpoints of
arbitrary Markov gaps. Here we use the additional split
hypothesis, treat even $S$-gaps and control arbitrarily small
subintervals at every ratio $R/r$. Upper box dimension zero by
itself does not imply this uniform conclusion.

## Proof

Choose $R_0$ as in the [two-cut lemma](splits.md) and decrease it
so that $2R_0<g$ and $10^6R_0^2<1/2$.
If $0<D\le R_0$ and $\max(32\epsilon,10^6D^3)\le s\le D$,
then in any first-coordinate interval of length $D$ we can cover
the first-coordinate projection of $D_t(\epsilon)$ by
$$
                 C(1+\log(D/s))^2
$$
intervals of length $s$, with an absolute $C$. Indeed a larger
separated sample than permitted in the lemma would give points
of $S$ within $2D$ on *both* sides, contradicting the missing
side. A maximal $s$-separated sample covers at cost two such
intervals per point.

Initially take $D=2R$ if $2R\le R_0$, or first split the interval
of length $2R$ into $O_{t,g}(1)$ intervals of length $R_0$.
If $D\le 32r$, no further step is required. Otherwise apply the
last paragraph with
$$
                        s=\max(32r,10^6D^3).
$$
Repeat with $D$ replaced by $s$, until $32r$ is reached.
At every full step $D\mapsto10^6D^3$ the logarithmic cost parameter
$\ell=\log(D/s)$ equals $2\log(1/D)-\log(10^6)>0$.
Successive full steps multiply $\ell$ by 3. All the full steps
have $\ell\ge\log 2$, and their sum, including the possible last
shorter step, is at most $\log(2R/r)$.

Put $U=1+\log(2R/r)$. Reading the full steps backwards gives
at most $O(1+\log U)$ terms, bounded successively by $U/3^j$,
$j=0,1,\ldots$. Hence
$$
  \sum_{\text{full steps}}\log(1+\ell)
  \le \frac{\log^2 U}{2\log 3}+O(1+\log U),
$$
by summing $\log(2U)-j\log3$ up to $j=\lfloor\log_3 U\rfloor$,
with at most a bounded number of terms after that.
The last short step costs $O(1+\log U)$ in the log of the
covering number. The square in the one-step bound now gives (1).
Indeed, over a final interval of length $\le32r$ the second coordinate
varies by at most $34r$ because the central digit is 3.
If $r$ is larger than $R_0/32$ and $\epsilon$ is too large to
fix this digit, the entire unit square costs $O_{t,g}(1)$.
For second-coordinate intervals interchange the two arms.

For any $\alpha>0$ the right side is bounded by
$C(t,g,\alpha)(R/r)^\alpha$. This proves all the dimension
claims without a projection inequality for Assouad dimension.

## What the result leaves open

The proof supplies two padded maxima from a sufficiently rich
sample, including a strict central maximum above $t$. It gives
neither a witness at a prescribed point of a putative gap nor
a lower bound on every exact fiber. A missing interval inside
the target is still possible under this argument. One way to
use the theorem would be to force adequate samples uniformly
at the scales of hypothetical gaps, even just at one endpoint.
The tests for ordered exits do not cover all of
$[4.127328,4.216371]$. See [checks and scope](checks.md).
