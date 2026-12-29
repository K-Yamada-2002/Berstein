# Derived-set reduction to long nonprincipal cycles

New analytical consequence of the verified departure theorem in this
directory, the [all-2 principal-component dichotomy](../2026-12-28-component-dichotomy/proof.md),
and the [previous exceptional packing estimates](../2026-12-28-component-refinement/proof.md).
No new numerical interval or spectral gap is claimed.

Let $J_0=[4.127328,4.216371]$, the only unresolved **uniform separator
range** in the target after the earlier short-past arguments. Fix
$t\in J_0\setminus S$. One can choose an exact finite overlap graph
$Y=X_u$ with $t<u<4.312$, where $X_u$ consists of all bilateral
words of height supremum $\le u$, such that:

* Its principal SCC $P$, containing the all-2 cycle, has maximum
  $m<t$.
* All graph words have supremum at most some fixed $t_0<u$
  with $t_0\ge t$.

Indeed, the previous support criterion gives an arbitrarily tight
outer graph whose principal maximum is strictly below $t$; this
persists for finer nested graphs with smaller caps. Since $t$ has a
neighborhood disjoint from $S$, the local packing bound $<1$
for $M$ there implies that its closed set has points of complement
arbitrarily close above $t$. Pick such a point $u$ inside the
previous cap and take the radius large enough for the entire
$[u,u+e_k]$ to miss $M$; if necessary, make the radius still
larger for nesting. Every outer graph path has height supremum in
$M$, and at most $u+e_k$. Thus it already has supremum $<u$
(and uniformly separated from $u$ since $u$ is in an open
complementary interval). The reverse inclusion is automatic.
This is exactness at this **chosen gap cap**, not a finite
presentation of every $X_t$.

## Result

If, for one such graph, **every recurrent nonprincipal SCC contains
a periodic orbit of least period at most 16**, then
$$
                          t\notin L', \qquad M'\cap\{t\}=M''\cap\{t\}.
$$
Consequently if either of the proposed derived-set identities
$S=L'$ or $M'=M''$ fails at $t$, then **every** suitable exact
graph as above contains a recurrent nonprincipal SCC in which
ALL periods exceed 16. On $S$ itself both identities hold by
the previously verified dimension-one local structure and
absence of isolated points of $S$.

The same reduction holds for any integer bound $N$ in place of 16
provided **both** departure cost equalities up to $N$ and the
one-parity strict descent theorem up to $N$ at maxima in $J_0$
are available. This is a structural restriction on a possible
counterexample; it does not show that the requisite long-period
SCCs do or do not exist.

## Proof

### Short cycles force simple and one-sided nonprincipal components

Any nonsimple recurrent SCC containing a short periodic orbit
admits both a left and a right departure from that orbit within
the SCC: follow the cycle up to a branching alternative, and use
the same argument in the reversed graph. Distinct edges in an
overlap graph imply a digit difference. Concatenating an infinite
periodic half-line with the alternative legal path is still legal.
Hence both departure minima are at most $t_0$. By the departure
cost equalities there are padded departures in both directions
of height supremum $<u$. As $Y=X_u$, these are graph paths
linking the periodic orbit to the all-2 cycle and vice versa.
Thus the SCC is principal, a contradiction. By the hypothesis
all recurrent nonprincipal SCCs are simple cycles of least
period at most 16. For the same reason **none can have both an
incoming and an outgoing path to other SCCs**. Such paths would
give left and right departures by following the cycle indefinitely
in the opposite direction. This argument does not claim that
either single-direction departure is impossible.

In a sufficiently small neighborhood of $t$ below $u$ and
above $m$, an actual Lagrange generator eventually follows
the chosen overlap graph (its sufficiently late Perron heights
are below $u$, and the finite original past can be completed
with a bounded tail at vanishing cost). Its forward path
eventually remains in one recurrent SCC. It cannot remain in
$P$, whose genuine bilateral maximum is at most $m$ (compare
the late tail with a bilateral extension in that SCC). All other
choices are simple periodic cycles, finitely many, so their
limsup values are a finite list. This proves $t\notin L'$.

### Accumulating Markov values and periodic ends

Suppose $t\in M'$. Choose distinct $v_i\in M$ converging to $t$,
all below $u$ and above $m$; choose centered bilateral
realizations with $h_0=H=v_i$, possible by compactness and
translation at near-maximal sites. Each is a bilateral path in
$Y$. In each direction the path eventually remains in a
recurrent SCC. It cannot have both ends in $P$: that would put
the entire connecting path in the same SCC, with maximum
$\le m$.

Every nonprincipal asymptotic end is now periodic, with a maximum
$b$ from a finite list. In particular its limiting height at
the end is $b\le v_i$. After discarding finitely many $v_i$
and passing to subsequences, **all** nonprincipal ends have
$b\le t-\eta$ for some $\eta>0$, as follows. Values of $b>t$
are eventually excluded by $b\le v_i$. If $b=t$ with maxima
on one parity, the strict-descent theorem puts $b\in S$,
contrary to $t\notin S$. If $b=t$ with maxima on both
parities, the general three-site obstruction gives a positive
constant $9/(2000T^2)$ separating the height of any differing
word with that periodic half-line from $b$. The centered
realization is a differing word since $v_i\ne t$, so it cannot
have this half-line as $v_i\to t$. There are finitely many
short periods in the graph; every case $b=t$ is thereby excluded.
The remaining finite list has the asserted uniform margin.

### Reduction to paths with a principal end

If a subsequence already has a principal end, continue with
that subsequence. Otherwise both ends are nonprincipal
(simple cycles). A path never passing through $P$ has at most
a bounded acyclic stretch between its two periodic
asymptotic ends. Indeed no intervening recurrent nonprincipal
SCC can have both an incoming and outgoing path, as proved
above; all other SCCs traversed are transient. If the asymptotic
cycles were the same SCC the whole path would remain there.
Consequently only finitely many shift classes of such bilateral
words occur: the cycle phases and bounded acyclic stretch
are finite choices. A finite number of shift classes gives
a finite number of Markov suprema, regardless of the chosen
center in a word. Similarly paths whose passage through $P$
has bounded length give finitely many such shift classes
(there cannot be two distinct passages through the same SCC).
As the $v_i$ are distinct, we can discard the finite possibilities
and arrange principal stretches of lengths tending to infinity.

The maximum site of a centered word cannot be deep inside the
principal stretch. At distance $r$ from both ends, its
length-$2r+1$ window extends to a bilateral path lying entirely
in $P$ (strong connectivity and finite overlap constraints).
Uniform continued-fraction contraction therefore gives height
at most $m+e_r$, tending to $m<t$. For the chosen sequence
the center remains within bounded distance of one end of this
principal stretch, or outside it. In the half of the long
stretch far away from the center, truncate and continue
indefinitely inside $P$, reversing if necessary. The resulting
word is legal. At the maximum site and every other retained
site a large distance from the cut, the height differs from
the old one by a uniform quantity tending to zero. At retained
sites near the cut and at every new site, compare with a
bilateral principal path sharing a long past inside the stretch
and its chosen continuation. Their heights are at most
$m+o(1)$ uniformly. More explicitly, cut at the midpoint;
in the retained middle near that cut and along the newly added
side there is a common window of growing radius on both sides
in a principal extension, while on the retained side farther
away from the cut, a growing common future window controls the
perturbation. Thus the resulting genuine maximum tends to
$v_i$ up to $o(1)$, and the center retains height tending
to $t$. This gives paths with one principal end and the
remaining nonprincipal periodic end of limiting height
$\le t-\eta$. Their center heights and suprema tend to $t$.
No new spectrum interval follows from these truncations.

### Perfect subsets inside every neighborhood

Let $O$ be any open interval around $t$. Choose one of
the preceding one-principal-end paths with maximum in $O$
and center height $>\max(m,b)$, where $b$ is the limiting
height of its fixed opposite arm. Reverse to put the principal
end on the right. Retain a sufficiently long piece of that
principal end and then continue arbitrarily within $P$ from
its terminal vertex. For every chosen continuation:

* the center and any fixed finite set of retained heights
  change by arbitrarily little, by taking the common piece long;
* the new side and nearby retained sites have height below
  $m+\varepsilon$ by comparison with a full principal path
  sharing the long preceding principal context and continuation;
* sufficiently far into the fixed opposite periodic end
  all heights are below $b+\varepsilon$, uniformly over the
  new right continuations.

Choose the small errors below the available margin, also
retaining the original maximum's distance from the two
endpoints of $O$. By dividing the retained sites according
to distance from the truncation as before, all new suprema
lie in $O$ and exceed $\max(m,b)$. In particular every
new maximum is attained at one of finitely many positions
chosen before varying the principal tail. The possible
principal tails form a compact graph-directed set of positive
dimension (the principal SCC has the fixed safe sublanguage,
dimension $>11/20$, and any starting vertex can reach that
sublanguage); every relative cylinder has positive dimension
by strong connectivity. The closed sets on which each of the
finitely many positions attains the maximum cover this compact
set. Baire's theorem yields some position which maximizes
throughout a nonempty relatively open subset, containing a
relative cylinder. Its height is a fractional-linear function
of the variable right tail with nonzero derivative on the compact
range, hence bi-Lipschitz. That cylinder contains a nonempty
perfect Cantor subset (following two distinct recurrent choices
in the finite positive-dimensional SCC). Its image is a
perfect subset of $M\cap O$. Since $O$ was arbitrary,
$t\in M''$; the reverse inclusion $M''\subset M'$ always
holds for a closed derived set.

This proof uses the short-period information to exclude
nonprincipal ends of height exactly $t$; mere equality of
unsigned departure costs would not justify that margin.
It also handles the case of an arbitrarily long principal
stretch BETWEEN two nonprincipal ends, so the conclusion
does not assume all Markov accumulation comes from a single
nonprincipal/principal transition. No assumption about existence
of gaps in the unresolved threshold cells is needed.

## Finite fixed-arm conclusion

The short-cycle hypothesis also recovers the stronger finite-list
statement (not merely countably many eventual-periodic possibilities).
Shrink $O$ about $t$ so that every centered realization at a value
in $O$ is either wholly periodic, or every nonprincipal periodic end
has limiting maximum $b\le t-\eta$, for a fixed positive $\eta$.
This follows by the same finite-list/parity argument above: a wholly
periodic end of maximum $b>t$ is excluded by taking $O$ small; one with
$b=t$ and one parity is excluded by $t\notin S$; and a differing
word with a both-parity end of maximum $b=t$ has supremum separated
from $t$ by the positive obstruction constant. Finitely many
wholly periodic exceptions have only finitely many centered arms.

The nonperiodic paths have at most two nonprincipal ends, neither
of which can be an intermediate SCC, one principal SCC passage
(possibly absent or one-sided infinite), and bounded acyclic
connecting stretches. Along a nonprincipal end at distance at
least $r$ from its finite exit, uniform continued-fraction
contraction bounds its heights by $b+e_r$; along a principal passage
at distance at least $r$ from every finite end of that passage the
same comparison with a bilateral principal path bounds the heights
by $m+e_r$. Fix $r$ so that these bounds are below the lower
endpoint of $O$. The center of a nonperiodic path therefore lies
in a bounded nonprincipal-to-principal/transient connecting piece,
or within $r$ sites of one of its ends. At least one complete arm
from that center is then a nonprincipal periodic half-line preceded
by a uniformly bounded finite word: if the center is near a principal
boundary, take the arm toward that boundary and its nonprincipal
end; if in a transient connecting stretch, or near its periodic
end, take the adjacent nonprincipal end. The number of transient
vertices, the bound $r$, and the finite list of short cycles and
phases bound the number of possible finite prefixes uniformly.
Hence a finite fixed-arm list suffices for all centered
representations of heights in $O$. No global finite-arm classification
for arbitrary $t$ is implied.

## Local dimensions under the same hypothesis

In fact at any $t\in M'\setminus S$ satisfying the short-cycle
hypothesis the local Hausdorff and packing dimensions of both $M$
and $M\setminus L$ equal $d(t)$. Choose a neighborhood $O$ of $t$
in $(m,u)$. Every centered realization of a value in $O$ has at least
one nonprincipal periodic asymptotic end, since both ends in $P$
would force the entire path to be in $P$. Thus it has at least one
complete fractional arm that is eventually periodic. There are only
countably many possible fixed arms, and its other arm belongs to
an appropriate one-sided projection of the exact graph $Y$. By the
previous verified principal/full-graph dimension identity that
projection has packing dimension $d(t)$ (for both directions).
Each fixed arm and central digit gives a translated subset of this
projection. Countable stability of packing dimension proves
$\dim_P(M\cap O)\le d(t)$. This argument does not require
finitely many fixed arms, even for representations with both ends
nonprincipal.

For the lower bound, in every smaller open interval $O_1$ containing
$t$ the preceding principal-tail construction gives a relative cylinder
on which the height is bi-Lipschitz. Every nonempty principal cylinder
has Hausdorff dimension $d(t)$ by strong connectivity and the same
verified dimension identity. Since $L\cap O$ is finite, we can choose
a smaller relative cylinder avoiding those finitely many images (the
height function is injective and all cylinders have positive
dimension). Thus $\dim_H((M\setminus L)\cap O_1)\ge d(t)$.
Combining the bounds proves the local dimension statement. It is
conditional on the short-cycle graph hypothesis, not a claim covering
all of the hard band.
