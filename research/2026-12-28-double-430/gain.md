# Saturation and the two endpoint exponents at 4.3

In this file $q=43/10$, and $C,G,A,B$ are as in the
[joint gap](joint.md). Let $D$ be the set of fractional left
arms in words attaining their maximum $q$ at the central digit.
By reflection it is also the set of right arms. Write
$\delta=\dim_H D$ and $[Z]$ for saturation of $Z$ by integer
unimodular fractional linear maps. Put
$$
 E_{100}(t)=\{x:\max(\lambda(x),\lambda(100x))\le t\},
 \qquad d_{100}(t)=\dim_H E_{100}(t).
$$

## From arbitrary simultaneous tails to a marked center

At the vertex with suffixes `2221` on $X$, `321` on $Y$ and
matrix $(10,5,4,12)$ prepend
$$
         u=12111111112221\quad(X),\qquad v=11213211321\quad(Y).
$$
Indeed $F_v^{-1}(13/10-F_u(\cdot))$ has this matrix.
Both incoming words can be read separately into that vertex
in $C$, by the [backwards test](gap.py). Hence all heights
on later digits change by at most the respective $1/Q^2$
from those on bi-infinite $C$ paths, using the two individual
past extensions. Both upper estimates are below $q$, since
$Q(u)=2623,\ Q(v)=1695$ and the maximum in $C$ is $A$.
The 3s inside the prefixes have heights below $4.11$ by
the full visible words $u^{\rm rev}3v$. Thus the central
height $q$ is maximal. Strong connectivity allows a fixed
connector to precede paths beginning at any other vertex.

A point of $E_{100}(A)$ eventually follows $C$. Indeed all
$R_{137}$ bans are strictly excluded eventually, so the
initial cut and trimming argument applies. The entrance above
gives $[E_{100}(A)]\subseteq[D]$. Conversely every exact
marked word has ternary digits and central digit 3, with
$x+y=13/10$ on its arms. Both limsups are at most $q$.
By [unimodular reduction](../2026-12-28-double/graph.md)
the larger is a value of $\mathcal L_{100}$. It is at most
$A$ by the gap. This proves, for $A\le t<B$,
$$
           E_{100}(t)=E_{100}(A),\qquad [E_{100}(t)]=[D],
           \qquad d_{100}(t)=\delta.
$$
The unmarked calculation at $4.1$ had one further countable
class. Here there is only one component. Taking a path visiting
the two types of $A$-maximizer in the entrance construction
shows that both marked arms can have limsup $A$ simultaneously.

## Weights and loss on the left

For an edge path $p$ let $L(p)=Q(p_X)^{-2}$, where $p_X$ is
its $X$ output. On either finite graph this is comparable
to $Q(p_Y)^{-2}$. The [pressure and bounded multiplicity proof](../2026-12-28-double/loss.md#pressure-and-finite-multiplicity)
uses only the two-stream matrix identity, a uniform run bound,
separated one-digit images and strong connectivity for the
pressure calculation. All hold here, also on each fixed
strongly connected refinement remembering finitely many edges.
In particular on $C$ the pressure root is $\delta$ by the
entrance and saturation proof. The path law at that root
assigns each possible continuation $p$ conditional probability
comparable to $L(p)^\delta$. We have
$$
               0.316859440881258<\delta<0.316859440881259
$$
from the [separate marked calculation](../2026-12-28-rational-variation/README.md).

Set $\eta=r^{2\delta}$. The [two loss estimates](../2026-12-28-double/loss.md#a-small-family-of-words-around-a)
apply verbatim with the four maximal edges of $C$.
A violation above $A-r$ forces two extremal prefixes, one in
each direction, stopped at scale $K r$ for large fixed $K$.
This gives boundedly many edge words of weight $L\asymp r^2$
and length $O(\log(1/r))$. Conversely one prescribed word
stopped at scales $r/8$ forces a height above $A-r/2$ in
**any** continuation. That word can be chosen on $X$.
Avoiding the entire finite family costs at most $O(\eta)$
in dimension by the prefix probability recurrence. Avoiding
the one forced word costs at least $c\eta$ by the conditional
second moment estimate. Hence
$$
               \delta-d_{100}(A-r)\asymp r^{2\delta}.
$$

## Gain on the right

### Lower bound

Take the [loops and crossing](joint.md#attainment-of-the-upper-endpoint)
$P,T,R$. For $c>0$ small choose $k$ least such that
$Q(P_X^k)^{-2}\le cr$. Both coordinates of both periods have
the same trace and determinant, with two distinct positive
eigenvalues. All four scales are comparable to $cr$ uniformly
in $k$. Take blocks
$$
                  p\,P^k T R^k
$$
with $p$ any $C$ path from the $R$ vertex to the $P$ vertex.
These give actual related futures. At the sole high index of
$T_Y$ the error from the crossing is at most a constant times
$cr$, at most $r$ by the choice of $c$. In the rest of $T$ and
the closer halves of the periods use the uniform strict bound
away from the high index. In the other pieces compare with
ordinary paths of $C$. At least a half-period buffer of $k/2$
repetitions up to rounding is available in either comparison
before any difference. Thus both limsups are at most $B+r$.

Here use $Y$ for the prefix code. The unique $W$ in a block
occurs in its fixed crossing, and no additional occurrence
can meet the crossing or be contained in an ordinary part.
If a block is a prefix of another, the $Y$ lengths of $p$
agree. Equality of these words forces the same ordinary
path by appending identical infinite $P$ tails at the common
end, then using the matrix equation and determinism. A loop
reading just $X$ is impossible. Consequently the
[prefix code argument](../2026-12-28-double/gain.md#adding-the-crossing)
applies, exchanging streams: for $s$ just above $\delta$
the sum of minimum derivatives to power $s$ is at least
$c_1 r^{2s}/(s-\delta)$. This uses the bounded connector
estimate at each ordinary length and disjoint word intervals.
Taking $s=\delta+c_2\eta$ with small $c_2$ makes the sum
greater than one already on a finite subfamily. The projected
dimension survives exchange of streams and Smith reduction.

### Upper bound with one marked stream at a time

The marks of $G$ can now occur on **either** stream, with no
second simultaneous mark required. Count edge paths, retaining
the metric weight $L$ above. A pair in $E_{100}(B+r)$ is
eventually in $G$ for small $r$. On deleting a finite beginning,
every fixed-length portion centered at an extra occurrence
lifts to a bi-infinite path of $G$ with heights at most $B+r$.
Here the length can depend on $r$. Indeed otherwise a fixed
offending portion repeats arbitrarily far out and a subsequence
limit supplies such a path. We will only use lengths bounded
in terms of $r$.

Every extra occurrence is therefore $W$ or its reversal with
the indicated 3 on one stream. Index it by the edge reading
that 3. At the initial cuts of the short recorded portion all
four tails agree with the corresponding crossing to $O(r)$,
by [the near equality case](joint.md#the-near-equality-case).
On **both** sides of the index take a segment stopped at
$X$ scale $K r$, with $K$ a sufficiently large fixed constant.
Its $Y$ scale is comparable. Both digit outputs must agree with
the ideal words throughout this segment, even after extending
both ends by a fixed number of edges to see a full 15-digit
factor at any mark inside. To check this, change base from
the short portion to the indexed cut by the recorded bounded
maps. A first difference before the stops would separate some
tail by at least $c_0 K r$, with $c_0>0$ independent of $K,r$,
using bounded single-digit overshoot, comparability on fragments
and a fixed extension. Choose $K$ larger than the closeness
constant divided by $c_0$. The limiting argument just given
is applied to windows including this extension.

There are now boundedly many forced edge words of weight
$L\asymp r^2$, by bounded multiplicity for fixed digit outputs.
Each has length $O(\log(1/r))$. There are **no other marks**
inside it, because the ideal crossing has just one occurrence
of any extra factor across both streams. Each mark interval
therefore extends strictly past the preceding right endpoint
if the intervals overlap or touch. Each additional word in
a connected cluster adds at least its right part apart from
a bounded number of edges. This costs at most $C r^s$ in
weight to exponent $s$, with $O(\log(1/r))$ choices of each
relative position and type. As in the
[cluster sum](../2026-12-28-double/gain.md#counting-overlapping-crossings),
a cluster has total weight at most $C' r^{2s}$ for
$\delta<s<\delta+1/2$.

An intervening segment with no marked edge has total weight
over all lengths and words bounded by $C''/(s-\delta)$.
Indeed both outputs avoid the extra words internally, so a
bounded truncation at both ends lands in $C$ by the product
graph test. The truncation and its possible extensions cost
a bounded factor, and pressure on $C$ gives exponential decay
$\exp(-c_3(s-\delta)n)$ at length $n$. This counts distinct
paths: the product comparison is injective on retained
vertices and on each labeled row. Boundary clusters truncated
at the ends of the whole prefix cost finite factors depending
on $r$. The total level sums are summable whenever
$C_4 r^{2s}/(s-\delta)<1$. Take $s=\delta+C_5\eta$ with
$C_5$ sufficiently large. Restoring discarded finite beginnings
is a countable union. This proves
$$
                     d_{100}(B+r)-\delta\asymp r^{2\delta}.
$$
In particular $d_{100}(B)=\delta$ by monotonicity, and $[A,B]$
is the whole constant component. These estimates give no
positive-length interval in either ordinary spectrum.
