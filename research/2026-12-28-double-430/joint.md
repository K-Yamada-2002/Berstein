# The determinant-100 gap containing 4.3

Use $q=43/10$. For a pair of streams the order of a pair of words
in this file is $(Y,X)$, with $Y=M(X)$ at the cut. A pair of
words in a height expression instead gives the **two fractional
tails at a single digit**. Use
$$
    \langle u;v\rangle=[0;u,\overline v].
$$
Define the exact heights
$$
\begin{aligned}
 A&=3+\langle12113312;1111111331211211231213113212\rangle\\
  &\quad+\langle112111121311312123121112112;3121311321211111113312112112\rangle,\\
 B&=3+\langle1211311111113;3121121123121311321211111113\rangle\\
  &\quad+\langle112112313311211132111231;2131132121111111331211211231\rangle .
\end{aligned}
$$
All four periods have determinant 1 and trace $182886098$.
The numbers are compared via rational enclosures. A candidate
equality is checked on the infinite words, by comparing through
the longer preperiod plus a common multiple of the periods.

We prove
$$
   [A,B]\cap\mathcal L_{100}=[A,B]\cap\mathcal M_{100}=\{A,B\}.
$$
The [finite verification](gap.py) uses the
[determinant-100 cut proof](../2026-12-28-double/graph.md)
and its [implementation](../2026-12-28-double/pair.py).
The [output](gap.json) includes both graphs and their comparison.

## Two height bounds

For heights below $4.3000523$ on both streams we may again use
the ternary alphabet. The same holds eventually for limsups
strictly below this bound. Indeed a digit at least 5 is excluded
first, and then a 4 would have height at least $4+2/5$.
Thus the same 549 possible initial matrices suffice, choosing
cuts with $5\le|cX+d|\le20$. Take the
[137 words](../2026-12-25-fiber-430/necessary.bans) as data
only. For each, maximize over the visible 3s the lower bound
given by the two outward words and free fractional tails in
$J=[2637/10000,3957/5000]$. All 137 bounds are strictly above
$q$. Exactly 57 are above $4.3000523$. Denote these two lists
by $R_{137},R_{57}$.

Apply the two-suffix graph construction with each list, including
the deterministic policy using the midpoint of the feasible
span, then trim sinks and sources. The matrix equality and
the past relation for two-sided paths, completeness for all
necessary paths, and the passage from eventual membership to
limsup estimates use exactly the [earlier arguments](../2026-12-28-double/graph.md#the-two-graphs).
The run bounds below verify indefinite progress in both streams.

| List | Initial | Reached | With infinite future | Bi-infinite | Edges there | Longest single-stream run |
|---|---:|---:|---:|---:|---:|---:|
| $R_{137}$ | 533 | 23,646 | 22,784 | 4,794 | 6,040 | 3 |
| $R_{57}$ | 533 | 14,985 | 14,453 | 3,383 | 4,221 | 3 |

Each final graph is strongly connected. Call them $C,G$ in
that order. To restore the stronger constraints on paths of
$G$, start at each of its vertices with two additional empty
$R_{137}$ suffixes. Read the path checking both stronger bans.
The product has 41,296 reachable vertices and 51,791 edges.
After the two trimmings, retaining the new suffixes and the
original matrix gives a **bijection** to $C$, preserving every
labeled outgoing row. This is checked by
[`recover`](../2026-12-28-double/check.py). In particular, for
an arbitrarily long finite portion of a $G$ path satisfying
the stronger bans internally, discarding a bounded number of
edges on either side leaves a $C$ path. Use the size of the
product graph as the bound, since repetitions then allow
indefinite extension at both ends.

### Lower edge of the gap

On every edge of $C$ reading a 3, maximize both fractional
tails of that stream. To read a digit on one stream, take
all paths through zero or more intervening steps on the other.
Keep all destinations attaining the desired extreme digit.
Alternate the smallest and largest digit, starting with the
smallest. Reverse the graph on the past side. Repetition of
a vertex subset with parity gives a preperiod and period.
Each such greedy sequence is realized by finite branching,
and both sides can be chosen independently across the edge.

Among 1,627 such edges all except four have upper bounds
strictly below $4.2999$ on truncating both tails to 140 digits.
At each of the four, two on each stream, the greedy words
give $A$ exactly. Every height at a 1 or 2 is below 3.6.
This gives the upper bound $A$ for two-sided paths and for
limsups on eventual $C$ paths. It is attained on both streams
in limsup on a common path by including longer and longer
central pieces of both maximizers, using bounded connectors
in $C$. The matrix relation and Smith reduction give
$A\in\mathcal L_{100}$.

### Upper edge of the gap

For a word of $R_{137}\setminus R_{57}$ take the 3 giving the
largest elementary lower bound, using the last on a tie. Across
each matching edge in $G$, read backwards up to the beginning
of that word and forwards to its end, allowing all intervening
steps in the other stream. For each resulting portion, store both
emitted words and both endpoint vertices. There are 34 portions.
At each 3 in either word combine the visible part of each tail
with the greedy **minimum** from its respective endpoint. Reverse
the extremization for an odd visible length. The 48-digit lower
bounds already force a height above $4.3000523$ in 30 cases.

For the remaining four the indicated word must be
$W=113112131121123$ or its reversal. At index 7, zero based,
the resulting two minimum tails are precisely the two in $B$,
up to order. Hence the height there is at least $B$.
This proves the exclusion: on a two-sided word with supremum
in $(A,B)$ there could be no such occurrence, so every height
would be bounded by $A$. The inclusion
$\mathcal L_{100}\subset\mathcal M_{100}$ was proved by
[balanced cuts](../2026-12-28-double/graph.md#bounds-on-the-initial-matrices).

## Attainment of the upper endpoint

Use the two vertices 20574 and 6571 of $C$ with matrices
$M_P=(6,-8,-5,-10)$ and $M_R=(10,-4,-5,12)$. The words
in the table are in the order read on each stream.

| Path | $Y$ | $X$ |
|---|---|---|
| $P$ | `3111111121231131213211211213` | `12231222112112213311122113` |
| $T$ | `31111111311213112112313311211132111231` | `122312111232111223311312121331133` |
| $R$ | `2131132121111111331211211231` | `12211211222132213112211133` |

$P,R$ are actual loops at the respective vertices of $C$.
For $T$ going from the first vertex to the second the checked
identity is $M_P F_{T_X}=F_{T_Y}M_R$ up to sign. This suffices
to concatenate with arbitrary intervening $C$ paths. Indeed
a future pair satisfying the equation at the end of a finite
portion pulls back to one at its beginning. Take limits by
adding infinite repetitions at the distant endpoint. Thus even
with $T$ inserted we have the required relation on both futures.

On $P^\infty T R^\infty$, only the 3 at index 13 of $T_Y$
has height at least $4.2996$. Its two tails give $B$ exactly.
The check covers the entire crossing and one period to either
side. Farther away, periodic radius-16 windows suffice. The
only factor of $R_{137}$ is $W$ starting at index 6 of $T_Y$.
A finite word of four periods on each side covers all factors
meeting $T$ and all phases of either period.

Take any fixed $C$ connector from the second vertex back to
the first. Concatenate $P^n T R^n$ and that connector for
successive $n=1,2,\ldots$. Every limiting window lies on the
ideal crossing or an ordinary $C$ path. It follows that the
larger limsup is $B$, by uniform convergence of the continued
fractions. This proves attainment in both spectra.

## The near equality case

If a two-sided pair has heights at most $B+r$ for small $r>0$,
at every occurrence from the extra list it has one of the four
portions. Both tails at the indicated site are within $r$ of
their individual minima. The other stream is fixed to within
$O(r)$ there too, in the following precise sense.

The two recorded words are subwords of $T$, after reversing
both streams or interchanging them if required. At their initial
cuts the matrix also agrees with that of the ideal crossing.
For reversal at the far endpoint use $J_0 M_R J_0$ up to sign,
where $J_0(z)=-1/z$, and for exchange use the inverse. Then
advance each cut to its recorded offset. The four offsets
in the transformed $(Y,X)$ order are $(6,5),(5,6),(17,15),(15,17)$.
These matrix identities are checked in [`identify`](gap.py).

On the indicated stream, moving back to the initial cut of
the recorded words preserves the $O(r)$ error by fixed-length
maps and their inverses. On the opposite stream use the matrix
for the future and its conjugate by $J_0$ for the past, or
their inverses. The two projective equations hold, including
for the ideal junction by passage to the limit from the two
periodic ends. The relevant arguments stay away from poles
since all images are finite and the matrices are nonsingular.
Thus the four tails at these cuts are within $O(r)$ of the
ideal ones. In particular at equality they are identical.
This argument concerns the larger of **two** supremum values,
and gives no exclusion for either ordinary spectrum alone.
