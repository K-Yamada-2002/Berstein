# From a principal maximum to all near-maximizers

Suppose $(t,t+g)$ misses $S$, $g>0$. First take any
$t\in(4.082,4.4)$, decreasing $g$ if necessary. Then impose the
[split hypothesis](README.md#theorem) for the last two sections.
The first part will also be used for the [dimension law](variation.md).

## A frozen principal component

Take a sufficiently fine [outer graph](../2026-12-28-components/interpolation.md#1-the-finite-graphs)
$Y=A(u,k)$, with $u>t$, $u+e_k<\min(t+g,4.4)$.
Let $P$ be its component of the all-2 word, also denoting the
associated shift by $P$. The maximum over $P$ is at most $t$.
In fact if a height exceeds $t$ in $P$, preserve a long finite
block forcing this and extend in $P$ to constant 2s in both
directions. The resulting maximum belongs to $(t,t+g)\cap S$
by the [principal criterion](../2026-12-28-components/support.md#2-principal-heights).
Thus
$$
                P\subset X_t\subset Y,\qquad \dim_H P^+=d(t),
$$
where $P^+$ denotes the one-sided CF projection. The dimension
identity follows from the small dimensions of the other components.
The maximum equals $t$ if $t\in S$, by that same criterion.
If it equals $t$, arbitrarily long peak windows in $P$ can be
padded in $P$ to give maxima converging to $t$, so $t\in S$.

Use the vertex on the digits $[-k,k-1]$, with $k\ge2$.
At each vertex $v\in P$, the two outward arms in $P$ can be
chosen independently, including their already fixed initial
digits. Let $x_v,y_v$ be their separate maxima and $e_v$ the
central digit. We have
$$
                       e_v+x_v+y_v\le t .
$$
Each maximizing arm is eventually periodic by the finite
[alternating digit rule](../2026-12-28-conjugates/README.md#3-which-endpoint-words-have-quadratic-arms).
At a vertex attaining $t$ the principal pairs with
$h_0\ge t-r$ thus satisfy
$$
              0\le x_v-x,\quad 0\le y_v-y,\qquad
                     (x_v-x)+(y_v-y)\le r .                   \tag{1}
$$
The other principal vertices contribute no such pairs for
sufficiently small $r$.

## At most one larger arm in each direction

Now let the split hypothesis hold and choose $Y$ satisfying also
the [ordered exit lemma](../2026-12-28-bands/check.md#the-graph-argument).
At a principal vertex $v$, among **all** paths in $Y$ through $v$,
there is at most one left fraction strictly larger than $x_v$.

Indeed, for two distinct larger fractions, start from $v$,
follow their common outward prefix and apply the exit lemma at
the first split. The opposite past can be chosen in $P$ and is
common to the two continuations. In the strict case a sufficiently
close padded separator still lies between the two, and gives
a path in $Y$ back to the constant 2 vertex, as shown in that
lemma. In the equality case keep enough initial digits of the
limiting separator both to pass the crossing window tests and
to remain above $x_v$. Either way the completed arm, started
in $P$ and ended at its 2 vertex, must belong to $P$.
This contradicts $x_v$ being its maximum. The same holds on the
right. Each exceptional value, if present, is the maximum in
the full graph from that vertex, hence is eventually periodic.

If $v\notin P$ on a bilateral path, one direction from $v$
cannot reach the constant 2 vertex. The corresponding arm is
unique. Two distinct ones would give such a path by splitting
at the first difference, as in the [one-arm argument](../2026-12-28-bands/local.md#one-free-arm).
This arm is also eventually periodic.

## A sharp localization and the spectrum on the right

For all sufficiently small $r>0$,
$$
                  D_t(r)\subset D_t(0)+[-r,r]^2 .              \tag{2}
$$
In particular if the exact fiber is empty the approximate fibers
are eventually empty. To prove this, take $t+r<u$. At each
principal vertex, pairs with $x\le x_v,y\le y_v$ satisfy the
same argument as (1) even if the paths leave $P$. Every
remaining pair at any vertex has **one fixed arm** from the
finite list just proved. For each vertex and such choice, if
arbitrarily small errors occur then compactness of the paths
and continuity of each site height give a pair at error zero
with this same fixed arm. The other coordinate is determined
by $x+y=t-e_v$. The error in this one coordinate is at most
$r$. Other choices can be discarded below a fixed threshold.
This proves (2) with constant one, and finiteness, with at most
three pairs per principal vertex and one per other vertex.
No quadraticity of the *other* coordinate is needed.

In addition there is $\delta>0$ such that
$$
 L\cap(t,t+\delta)=\varnothing,\qquad
           \dim_{\rm A}(M\cap[t,t+\delta])\le d(t).
$$
For the first statement, in $Y$ each nonprincipal component
supporting a cycle is a simple cycle by the ordered exit lemma.
All Lagrange values in $(t,u)$ must come from these finitely
many cycles since the principal one has maximum at most $t$.
This uses the usual eventual-component argument, and $\delta$
can be chosen smaller than $u-t$. For the second statement,
every value in $(t,t+\delta]$ has a centered witness in $Y$,
by compactness and shifting to near maxima. It must use one of
the fixed arms, so is in a finite union of translates of the
one-sided projections of $Y$ in either direction.

For completeness these projections have Assouad dimension
$d(t)$. Their upper box dimension is $d(t)$ by the
[finite graph dimension formula](../2026-12-28-components/support.md#1-dimension-facts).
In an interval of length $R$, stop at the first prefix with
$Q^{-2}\le R$. Its scale is at least $R/16$. Only a bounded
number of disjoint stop cylinders can meet the interval, by
their lengths on $[0,1]$, each at least $R/32$ for $R<1$.
Every remaining tail belongs to the full projection, and
prefixing is $R$-Lipschitz. At scale $r<R$ this gives a bound
$C_\alpha(R/r)^\alpha$ for any $\alpha>d(t)$, and the lower
bound follows from the Hausdorff dimension. A finite union and
the point $t$ preserve the upper bound. This reasoning does
not assert an Assouad dimension bound for an arbitrary sum of
two Cantor sets.

## Upper box bounds even without the split lemma

For $t\in[4.127328,4.216371]$ under the same hypothesis
$(t,t+g)\cap S=\varnothing$, some $\delta>0$ satisfies
$$
 \overline{\dim}_B (M\cap[t,t+\delta])\le d(t)+\sigma_0<.739,
 \qquad
 \overline{\dim}_B (L\cap[t,t+\delta])\le2\sigma_0<.12,
 \qquad \sigma_0=.05999999 .
$$
These local bounds include the endpoint and control countably
many possible passages between components together. The earlier
[packing bounds](../2026-12-28-components/refinement.md#results)
alone would not imply this.

Take the frozen graph with $k\ge14$ and
$u+e_k<t+10^{-17}$. At a nonprincipal vertex on a bilateral
path take the direction in which no continuation can reach the
constant 2 vertex. Consider all fractions in that direction.
At a principal vertex consider, in each direction, the subset
of fractions **larger** than the corresponding principal maximum.
In both cases no finite sample of those fractions admits a
usable cut from the tests in the [pressure proof](middle.md#what-is-needed-of-a-split).
Indeed the cut would be between two continuations, preserving
the common vertex and all digits up to the cut. Use a common
opposite past, in $P$ if the vertex is principal. For this
argument use precisely the sufficient bridges of the pressure
test. Their cap is valid for **every** past with the tested
suffix, of length at most 11, already fixed before the split.
The all-2 cut is unconditional. At an old site the length-$k$
minimum test in $Y$ is preserved by order between two actual
continuations, just as in the
[ordered exit lemma](../2026-12-28-bands/check.md#the-graph-argument).
The new sites are safe by the cap. This would reach the 2
vertex in the first case, or give a larger principal fraction
in the second. Consequently the discarded-point argument applies.

The [single-tree estimate](middle.md#counting-the-discarded-points)
gives upper box dimension at most $\sigma_0$ in either case,
using a separated sample and starting after the fixed digits
of the vertex. The same argument applies to infinite trees by
taking arbitrary finite samples. In any nonprincipal strongly
connected component supporting a cycle, **both** projections
restricted to that component have this bound. One has it by
the preceding argument (the missing direction is common to the
component), and reversing path words preserves the continuant
and their language sums, so the two upper box dimensions agree.

Now take $0<\delta<u-t$. For $M$ above $t$ the first paragraph
of the proof of (2) applies with the fixed arm replaced by one
of the small sets of arms just bounded. The opposite arm is in
the full projection of $Y$, of dimension $d(t)<.679$ by the
[ceiling test](../2026-12-28-components/refinement.md#from-the-graph-estimates-to-heights).
For $L$ above $t$ take a centered limit in a single nonprincipal
component, so both arms are in the small projections. Upper
box dimension is stable under finite unions and subadditive for
the products used before adding the fractions. Including the
point $t$ proves the bounds.
