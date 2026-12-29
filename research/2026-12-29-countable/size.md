# The exact power of the logarithm in a countable window

Consider **any** of the finite graphs in the
[criterion](criterion.md#test) satisfying the marking requirements
and conditions 1 and 2. Let $E=M\cap[a,b]$. Exclude $E=\varnothing$.
Among paths with both ends low and at least one mark let $m$ be the
greatest possible number of different cyclic components visited.
Count both ends. Put
$$
             k=\max(0,m-2)
$$
and use $k=0$ too if there are no such paths.

**Theorem.** With $N_r$ denoting the minimum number of intervals of
length $r$ needed for a cover,
$$
 N_r(E)\asymp (1+\log(1/r))^k,\qquad
 E^{(k+1)}=\varnothing .                                      \tag{3}
$$
Superscript $(j)$ denotes $j$ successive derived sets, starting
with $E^{(0)}=E$. The constants are for this fixed graph.
In particular the exponent is intrinsic even if one changes the
presentation, subject to the conditions in the theorem.
For a separate estimate at all magnifications in the case of
a single accumulation point see [the local proof](scales.md).

## Paths and compactification

There is at most one value $p$ coming from an end of high type.
With both ends low, all cyclic components of a path through
a mark are simple. The component graph has no cycles, so
there are finitely many choices of the list of components,
edge paths between them and entry and exit vertices of each
simple cycle. At a simple cycle its entry and exit fix the path
between them up to adding a nonnegative integer number of full
turns. At either infinite end a phase suffices. We call one
such description a list and write it from left to right.
If the mark requires a finite stay on a cycle, separate zero
turns from positive counts or include one necessary turn in
the fixed path. In particular for any list obtained from a
marked path, arbitrarily increasing all internal turn counts
preserves at least one mark. The Markov value is invariant
under translation of the entire word.

At most $k$ integers vary. Take each in
$\mathbb N_0\cup\{\infty\}$ with the one-point compactification
topology. An infinite count cuts the path in two at that cycle.
Take the maximum of the suprema over all resulting paths.
This extension is continuous. Indeed changing a count from
$n$ to infinity changes the height supremum by at most
$C2^{-n/2}$, with a uniform constant. On both sides of the
comparison every site has a counterpart agreeing to radius
$\lfloor n/2\rfloor-O(1)$. Use the nearer end of the repeated
block, and for a site far in an infinite periodic end use a
matching phase in the middle. The argument applies also to
either piece after other cuts and to the maximum of several
pieces. Thus capping every count at infinity above
$C'(1+\log(1/r))$ gives the upper estimate in (3).

The $(k+1)$st derivative of the parameter space is empty.
After $j$ derivatives only tuples with at least $j$ infinite
coordinates can remain, by induction. For a continuous image
of a compact metric space each derived set is contained in
the image of the corresponding derived set. At one step,
choose preimages of distinct points and take a converging
subsequence. Apply this also on the compact derived spaces.
Finite unions and passage to subsets give the assertion for $E$.

## Separation with independent repetition counts

Take a list of maximum length with $k\ge1$. Fix one marked path
of that type and add $n_1,\ldots,n_k$ turns in chronological order.
All the resulting values lie in $E$. We record a separation
fact for a fixed site at bounded distance from a specified
junction, using positions measured from that junction independently
in each word.

When two count vectors differ on a given side of the site, let
$j$ be the **first** differing cycle in that direction. For all
sufficiently large counts the first mismatch in digits on that side
is at distance
$$
        \sum_{i\text{ strictly between site and }j} q_i n_i
                    + q_j\min(n_j,n'_j) + O(1),                \tag{4}
$$
where $q_i$ is the cycle length. Here a bounded part of the cycle
at the site can be absorbed in the constant. Only varying cycles
are listed in (4). Indeed the vertex paths first differ on
taking the exit instead of another turn. The shift from vertex
to digit disagreement is bounded by the radius of the recoding.
A discrepancy visible in a vertex cannot be hidden in a
coincidence of the entire digit word. This also works reading
backwards.

On a fixed finite digit alphabet with at least two letters the
first-digit intervals of infinite fractions are separated.
At first difference at distance $D$ the two arms therefore differ
in absolute value between $c\exp(-C D)$ and $C\exp(-c D)$
with fixed positive constants, by the continuant estimates.
Only the nontrivial alphabet is needed since $k>0$.
Choose
$$
             b_i L\le n_i\le 2b_i L,\qquad 1\le i\le k,       \tag{5}
$$
with $b_i$ successively sufficiently large fixed integers, starting
with $b_1=1$. We take $L$ large. With the site at a fixed
junction, each cycle of variable length is assigned to the
side containing all but a bounded part of it. The left
variables have smaller indices than the right variables.
If both sides change, the right change can be made less than
half the left one, uniformly, by taking each $b_j$ large
compared with $1+\sum_{i<j}q_i b_i$. This follows from (4)
using the exponential lower bound on the side with smaller
indices and the upper bound on the other side. For a single
changed arm just use the lower bound. Thus the heights at
corresponding sites are separated by at least
$c_1\exp(-C_1 L)$ for **any two distinct tuples** in (5).

### With no high intermediate cycle

Outside a bounded distance of the junctions the heights are
less than $a$ by the strict bounds on the cycles. Each maximum
is attained at one of a bounded number of junctions and offsets.
Select the same one for a fixed positive fraction of the
$\gg L^k$ tuples. This proves separation as needed.

### With one or more high intermediate cycles

All high cycles have maximum $p$, the maximum of $Y$.
The maximizing sites in a long run of any high cycle of length
$q_i$ have a precise estimate. Let $\Lambda_i>1$ be the expanding
eigenvalue of its continued-fraction matrix over one turn
and put $\gamma_i=2\log\Lambda_i$. At an originally maximizing
phase $j$ full turns into this run the deficit satisfies
$$
        p-h\asymp
          \exp(-\gamma_i j)+\exp(-\gamma_i(n_i-j)).             \tag{6}
$$
Here we consider sites inside the run, a fixed distance away
from its two ends. A bounded error in counting full turns
does not matter.

To prove (6), keep one side unmodified and make the other
side purely periodic by staying on this cycle. This is a path in
$Y$ and cannot exceed $p$. The arm on the unmodified side must
differ from its pure comparison since the eventual end is low.
For sites sufficiently far inside the run this is also immediate
by the first mismatch at the exit in the vertex presentation.
Thus **each** arm change in the full path is strictly negative.
At the end of the common digits the two tails are separated
uniformly. The continuant of $s$ turns, with fixed bounded
phase corrections, is comparable to $\Lambda_i^s$, by the
two eigenvalues of the period matrix. The derivative bound by
constant multiples of the inverse squared continuant gives
(6), also when an odd period is considered. In fact a high
cycle allowing a departure with height at most $p$ cannot have
a maximizing phase of each parity, since a fixed one-sided
change has opposite signs at these phases.

Nonmaximizing phases far from junctions have uniform slack.
For any fixed bounded distance from a junction, the limiting
word as all counts go to infinity has two periodic ends
and is not periodic since it crosses between distinct components.
Equality $h=p$ there is impossible by the
[trace argument](criterion.md#the-periodic-issue-in-the-converse).
This gives uniform slack near the finitely many junctions too.

Let $i$ be the last high cycle in the list. Increase the constants
in (5) successively so that $\gamma_i b_i>2\gamma_j b_j$
for every earlier high cycle $j$. By (6) all maxima are now on
cycle $i$, within a bounded number of turns of the middle.
Their deficits are comparable uniformly to
$\exp(-\gamma_i n_i/2)$. Restrict $n_i$ to multiples of a fixed
large integer, so these deficit ranges for distinct $n_i$
are separated by at least $c_2\exp(-C_2 L)$, still leaving
$\gg L$ choices.

For fixed $n_i$ select one common maximizing site on this run
for a positive fraction of the remaining tuples. There are only
boundedly many candidate sites, uniformly in $n_i$. Formula (4)
on each side now includes an additional fixed portion of cycle
$i$ of length at most $2q_i b_i L+O(1)$. The variables on the
left have indices $<i$, those on the right have indices $>i$.
The same choice of successive large constants gives the separation
bound when both sides change, because the first varying cycle
on the right has index $>i$. Single-side changes again suffice
when no such comparison is needed.

In both cases we have at least $c_3 L^k$ values separated by
$c_4\exp(-C_4 L)$. Taking $L$ a sufficiently small positive
multiple of $\log(1/r)$ proves (3).

## Consequences

Every locally countable point in $M$ has a closed neighborhood
in which the intersection with $M$ obeys (3), by
[necessity in the criterion](criterion.md#necessity-and-a-stronger-local-statement).
The same holds on compact subintervals of the locally countable
part for the upper bound with some finite power, by a finite
subcover. Such points have only eventually periodic centered
witnesses in both directions. Indeed their values are from the
simple paths or are $p$, when every centered witness is
periodic by the converse argument applied at $p$. Thus their
degrees are 1, 2 or 4.

The set $K$ of points all of whose neighborhoods meet $M$
uncountably is closed and has no isolated points. Its complement
in $M$ is countable by using a countable base. If $x\in K$,
every neighborhood of $x$ therefore contains uncountably many
other members of $K$. Consequently
$$
                        M^{(\omega)}
           :=\bigcap_{j\ge0} M^{(j)}=K.
$$
One inclusion uses perfection of $K$, the other the finite
local bound in (3). This identifies the perfect kernel. It
does not prove that the very first derivative already equals it.
