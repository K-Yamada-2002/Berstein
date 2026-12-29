# Reusing the projection bound at each intermediate scale

The estimate in [the first argument](projection.md) uses
$\kappa=\max(d,1/2)$. For $d<1/2$ the cutoff $1/2$ can be removed.
Thus **for all $0<d<1$ one can use $\kappa=d$** in (1), with both
its cardinality and its separation. This matters for the two
marked fibers below dimension $1/2$. Use the same graph, fixed
column and notation as there.

## A weighted form of the projection step

Here $D$ is a large power of 2 and the scale is $1/D$. Fix
$t\in(0,1]$ and a small $\eta>0$. We use directions satisfying
(4) of [the first argument](projection.md) at this scale,
with fixed parameters. There are $\tau,\gamma>0$ as follows.

Take a probability on $[0,1]^2$ such that for all balls
of radius $h\in[1/D,1]$,
$$
                          \mu(B)\le D^\tau h^t .               \tag{8}
$$
Outside a proportion $O(D^{-\gamma})$ of the direction intervals,
for each slope $\theta$ in the interval remove a set of mass
$O(D^{-\gamma})$, allowed to depend on $\theta$. On the remaining
points **every** interval of length $1/D$ under the projection
$\pi_\theta(x,y)=x+\theta y$ has mass at most $C D^{-t+\eta}$.
Mass is measured with the original probability.

To prove this, take the exponent $\epsilon$ of
[Theorem 1.7](https://arxiv.org/pdf/2610.13682#page=6) for the
given spread parameter, $t$ and loss $\eta/3$. Decrease $\epsilon$
if needed. Take $\tau,\gamma>0$ smaller than $\epsilon/10$.
Split dyadic squares of side $1/D$ into classes of comparable
mass (ratio 2). Ignore those of mass below $D^{-4}$, a total
$O(D^{-2})$. Ignore also the $O(\log D)$ classes of total mass
below $D^{-2\gamma}$ each. Each retained class, represented by
the lower-left corners, is a Frostman set in the sense of the
theorem with loss $D^\epsilon$. Indeed a ball of radius $h$
counts at most $O(D^{\tau+2\gamma} h^t)$ times its total size,
by (8). Use half-open squares, choosing the fixed normalization
to lie inside the unit square.

Outside the union of the exceptional directions, project with
any representative of the direction interval. The dyadic
intervals of projected mass above $D^{-t+\eta}$ number at most
$D^{t-\eta}$. In each class the squares meeting their preimage
form a proportion below $D^{-\epsilon}$, since otherwise their
corners project to at least $D^{t-\eta/3}$ dyadic intervals by the
theorem. Each projected interval under consideration uses only
boundedly many such intervals for the corners, even allowing a
change of slope of $1/D$. Remove the mass of these squares and
the ignored classes. This proves the assertion, since an arbitrary
interval meets at most three dyadic intervals of the same length.
All losses can be decreased to a fixed smaller $\gamma>0$.

## Adding the cost of one more angular specification

For $0<u\le 1/(2d)$ let $s(u)=2du$. Here we assume $d<1/2$.
For each $X\ge D^u$ use the paths $A$ with $q_A\asymp X$ and
the point
$$
                        p_A=(( [A]v)_2,([A]v)_1)/(C X).
$$
The annulus constants may be any fixed positive ones. We may
enlarge them to ensure inclusion of a stop at $X$, and use a
fixed $C$ large enough for the annulus.

**Claim.** For every $\epsilon'>0$ some $\gamma'>0$ works as
follows. Discard $O(X^{2d}D^{-\gamma'})$ paths. The remaining
paths satisfy
$$
 \#\{A:p_A\in B(x,h)\}\ \ll\ X^{2d} D^{\epsilon'} h^{s(u)}
                          \qquad (1/D\le h\le1).              \tag{9}
$$
Constants are uniform for $X\ge D^u$. This is a simultaneous
estimate for all centers and sizes after one deletion.

For $u\le1$ use (3). Indeed $X^{2d}h^{2du}\ge1$ and
$h^{2d}\le h^{2du}$. For $u>1$ use induction in steps of
$1/2$ from $u-1/2$. It suffices to treat dyadic $h=1/H$
with $D^{\epsilon'/2}\le H\le D$ since the smaller $H$ cost
only the global bound. Split
$$
        A=B V,\qquad q_B\text{ first reaches }\sqrt H,
        \qquad q_V\asymp X/\sqrt H=Y\ge H^{u-1/2}.
$$
This stop exists since $u>1$. For each scale use the same
enlarged annulus for all $V$, ignoring concatenation constraints
for upper bounds.

Use the weighted projection step at scale $H^{-1}$ with
$t=s(u-1/2)=2du-d$ and $\eta<\epsilon'/2$. For its input use
the induction claim on suffixes with the slack there smaller
than $\tau/2$. After that deletion the normalized counting
measure of the suffix points satisfies (8) with $D$ replaced
by $H$. Take all directions $c_B/q_B$ from the stop. They
satisfy (4) at this scale and there are $O(1)$ prefixes per
direction interval. Discard all pairs with exceptional directions
and, for each other prefix, the suffixes removed by the weighted
step for that direction. The total number discarded, including
the induction exceptions, is
$$
                 O(H^d\, Y^{2d} H^{-c})
                   = O(X^{2d}H^{-c})
$$
for some $c>0$. This bound uses the number of prefix paths and
does not require the remaining suffixes to have common beginning
or end vertices.

In a ball of radius $1/H$ about any given point, the angular
condition on $F_A(a/b)$ allows only $O(1)$ prefixes by (2).
For each of them the first coordinate in (9) equals the first
coordinate of the suffix point plus $c_B/q_B$ times its second
coordinate, multiplied by a factor comparable to 1. In fact
the factor is $q_B/\sqrt H$ times the ratio of the fixed
normalizations for suffix and whole path. The projection step
bounds the number of remaining suffixes in this ball by
$$
               O(Y^{2d} H^{-t+\eta})
                 = O(X^{2d}H^{-2du+\eta}).
$$
Summing the discarded counts over dyadic $H\ge D^{\epsilon'/2}$
gives a power saving relative to $X^{2d}$. On the surviving
paths this proves (9) at all the required scales, hence also
at intermediate radii by rounding up. This closes the induction.

## Last projection

Apply (9) with $u=1/(2d)$ and $X=N=G^{1/(1+d)}$.
Choose $D$ the largest dyadic integer $\le N^{2d}$, so that
$X\ge D^u$. The new $s(u)$ equals 1. Use $q_B$ first reaching
$\sqrt D$ as the prefix stop at the last projection, so the
suffix norm is comparable to $N$. The directions are now
$F_{B^*}(r)$ for any $r\in[0,1]$ as in the original problem.
Again take the union of all suffixes in the enlarged annulus
and apply the weighted step with $t=1$, choosing $\eta$ first,
then $\epsilon'<\tau/2$ in (9). With another fixed $c>0$, at
most $O(G^{2d}D^{-c})$ pairs are lost. For each of the remaining
prefixes, at most $O(N^{2d}D^{-1+\eta})$ surviving paths can
yield values of (1) in any one interval of size $G/D$. This
is the same matrix calculation as before with the factor
$d_B+r b_B$ in place of $d_B$.

For the given $\xi>0$, take $\eta$ small enough that
$2d\eta/(1+d)<\xi/3$. Then choose $\sigma_0>0$ smaller than
both $\xi/3$ and $2dc/(1+d)$. Any collection of the required size
retains at least half its paths. Some prefix accounts for at least
a constant times $N^{2d}G^{-\sigma_0}$ of these, since the
number of prefixes is $O(D^d)$. Its values occupy
$\gg D^{1-\eta}G^{-\sigma_0}$ intervals on the mesh $G/D$.
Extract points in one residue class modulo 3 of the occupied
interval indices. This gives at least $G^{2d/(1+d)-\xi}$ points
at mutual distance at least $G^{(1-d)/(1+d)}$, for large $G$.
This proves the improvement. $\square$

The number of induction steps is bounded in terms of $d$ alone.
No estimate for a single scale is asserted to start the argument
at an unspecified larger scale with the same constants. In each
call the Frostman slack is chosen **after** the requested projection
accuracy. No numerical values for the deletion powers are needed.
