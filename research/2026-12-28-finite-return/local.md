# From the sample bound to local covering numbers

Write $N_r$ for the number of closed balls of radius $r$ needed
for a cover, using the maximum norm. Put
$B=\log(R/r)$, $0<r\le R\le1$ and $e=(h+12)/m$ as in the
[return estimate](coding.md). We give a uniform constant here
to make its effectiveness transparent.

Take any set of pairs with first coordinate in a given interval
of length $2R$. Assume each pair can be moved by at most $C_0r$
in either coordinate to a path pair in a fixed graph, in one
of at most $F$ classes. Fix $C_0\ge1$. Each class fixes the
root state and initial data for heights, including any chosen
approximations to the two pasts. Assume the geometry and first
two conditions of the return estimate, in particular comparability
of coordinate differences by $2^h$ at a common root. Use
$S_0=0$ and the [geometric bounds](geometry.md).

Choose an integer $G\ge0$ such that the slack and tolerance
hypotheses of the return estimate hold on any finite sample
through cut $b$ below with
$S_b\le\log(1/r)-G+h$. More precisely every representative
must satisfy its bounds on all sites through that cut, with a
common prescription for the errors from the prefixes. Assume
also its join hypotheses and a common upper bound $D\in[0,1]$
on every resulting list score. Let
$$
 \begin{aligned}
 T_0&=G+h(L+2),\\
 C_a&=2+(2+2C_0)2^{10h},\\
 C_b&=(3+2^{3h+G}+2C_0)^2,\\
 C_*&=F\left[
 (3+(2+2C_0)(1+2^h)2^{T_0}+2C_0)^2+
 C_a C_b\,2^{h+e(2h+2)}(4h+6+4/e)
 \right].
 \end{aligned}
$$
Then the original set has covering number bounded by
$$
                    C_* (R/r)^{D+4e}.                         \tag{9}
$$

Indeed, if $B\le T_0$, the first and second coordinates of
each class lie in intervals of lengths at most
$(2+2C_0)(1+2^h)R+2C_0r$. A square grid suffices.
If $B>T_0$, project first and then stop paths at the first cuts
$$
           S_a\ge\log(1/R),\qquad S_b\ge\log(1/r)-G.
$$
Overshoots are at most $h$. Two different first stops from the
same root diverge at an edge after a cut of scale less than
$\log(1/R)$. The [digit gap and derivative estimates](geometry.md)
give separation greater than $R2^{-10h}$ in the first coordinate,
using the additional factor $2^{-h}$ if the other arm was read
there. No first stop is a proper prefix of another. Thus there
are at most $C_a$ first prefixes in a class. At a second stop a
cylinder has diameter at most $2^{3h+G}r$. After enlarging it by
$C_0r$ it costs at most $C_b$ balls.

For each first prefix and fixed $n=b-a$, take one projected
representative per distinct second prefix. We have
$$
        n\ge L,\qquad n\le2(B+h)+2,\qquad S_b-S_a\le B+h.
$$
By (5) the number of second prefixes for this choice is at most
$2^{D(B+h)+e(2B+2h+2)}$. There are at most $2B+2h+3$
values of $n$. Since $2B+2h+3\le(4h+6+4/e)2^{2eB}$, this proves
(9). The same proof works from a second-coordinate interval.
All constants above admit computable integer upper bounds if
bounds on $C_0,F,G$ are supplied. No value of $D$ is needed
to compute the constant.

## Simultaneous application

For the [determinant graph](simultaneous.md), consider the compact
set $K_N(t)$ of future pairs at all roots with some initial pasts
$p,r_0\in[0,1]$ for which all future digit heights on both
streams are at most $t$. Its smaller version $K_N^{\rm bi}(t)$
uses only bi-infinite graph paths with the two height bounds
everywhere. These are bounded sets at a graph cut. Arbitrary
external prefixes are excluded.

Use (9) on $K_N(t+\eta)$ for the parameters of (8).
Take $C_0=1,G=0$. Partition each initial past into intervals
of length $\eta$ and replace it by a fixed endpoint. Since
each continued fraction map on $[0,1]$ is nonexpanding, this
changes every height by at most $\eta$. Thus
$F=P(1+1/\eta)^2$ suffices. The same $3\eta$ errors used in
(8) work from this fixed starting data even when $a$ is large.
Every produced list passes the same test as there. This proves
(9) with $D=D_m(z)$.

Now $D_m(z)\le d_N(t)$ and $D_m(z)\ge d_N(t)-4e$.
The lower lists used in (8) give subsets of $K_N^{\rm bi}(t)$.
Taking $m\to\infty$ gives
$$
 \dim_H K_N^{\rm bi}(t)=\dim_A K_N^{\rm bi}(t)
   =\dim_H K_N(t)=\dim_A K_N(t)=d_N(t),
$$
and the same for each projection. Here $\dim_A$ denotes Assouad
dimension, defined by allowing all centers and scales $r\le R$
in local covering estimates. Intermediate box and packing
dimensions agree as well. For instance, at $N=100,t=4.1$ the
[paired gap calculation](../2026-12-28-double/README.md)
places all these dimensions in
$(0.24449384479379,0.24449384479380)$.
We do not extend the Assouad assertion to the limsup set
$E_N(t)$ allowing arbitrary initial digits.
