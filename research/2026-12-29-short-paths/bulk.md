# A second series of actual heights

Define $C_k$ on the reachable forward graph of the eleven rules with
the active run kept shorter than $k$. Take all bi-infinite paths
there, without either connector. The supremum over their heights is
a maximum by compactness. Equivalently take the maximum at the
origin after all shifts. This is the limiting supremum available
arbitrarily far out on either arm. For this equivalence a limit of
increasingly remote centered blocks gives a bi-infinite path, while
every centered block of a bi-infinite path can be preceded by a
path from a root and completed with an infinite future.

Use the notation and the proved formulas for
[$B_k$ on the marked graph](../2026-12-29-paths/series.md).
Then $C_k\le B_k$ for every $k$, and
$$
 C_k=3+X+y_{\rm out}(k)\qquad (k\ge9).
$$
Thus for $k=10+4j$ the marked optimum with $y_{\rm in}$ is replaced by
$$
 C_{10+4j}=3+X+[ABP^{j+1}W;P^{j+2}E]_* .
$$

## Finite cases and strong connectivity

[bulk.py](bulk.py) checks $1\le k\le10$ directly, taking the digit
maxima as in [the marked computation](proof.md#exact-evaluation)
after removing both connectors. It checks the same pair up to
exchange whenever there is equality with $B_k$. The strict cases
have disjoint rational enclosures.

|$k$|$C_k$|$B_k$|
|--:|:--|:--|
|2|4.30191418168240719937…|4.30191768817610933349…|
|6|4.30703529529746312281…|4.30703529548845532978…|
|8|4.31083635904984276829…|4.31083635914445523520…|
|10|4.311350055451649975206845663…|4.311350055451649975206845797…|

For the very close comparison at 10 use the [exact enclosures](bulk.json)
and [the marked ones](../2026-12-29-paths/series.json).
The first ten graphs have a reset loop of twos at 16. From 16 they
reach the roots by `1111` and `331`, and every state returns to 16
within four steps. For $k\ge11$ the same returns exist after waiting
for the next reset, using [the old padding argument](../2026-12-29-paths/realization.md).
Any surviving vertex reaches a reset on an infinite path in at most
$k$ steps. From there length four plus the 2-loop is legal. Every
surviving vertex is reachable from a root by construction. So all
graphs are strongly connected.

Concatenate longer and longer centered segments of a maximizing
path using connecting paths in that same graph. Every maximum is
approached this way and all heights remain at most $C_k$. This
proves $C_k\in L_3\cap M_3$. One can alternatively close the segments
to periods. Their periodic Markov values approach $C_k$ from below
or equal it.

## Greedy maxima for all lengths from 11 on

The old marked computation gives an upper bound for every edge.
Only $46\to53$ and $49\to56$ could exceed $4.311224$, and already
$C_9>4.31135005544417$. Increasing the run limit preserves centered
blocks, so the same exclusion applies. For the first edge it suffices
to attain the two old one-sided maxima without fixed connectors.
When $k\equiv2\bmod4$, we must bound the second edge as well.

Remove both fixed strings from the doubled graph, leaving just the 77
forward states and their reverses. The minimum reset costs $c(v)$
in the earlier proof still obey the minimum recurrence on this graph,
with maximum 10. From any vertex, choosing minimizing transitions
leads to a reset in exactly $c(v)$ active steps followed by the reset
edge. After every reset one can do the same again since $k\ge11$.
This proves the viability test $a+c(v)<k$ for a current run of
length $a$. In particular it works for reverse readings without
ever needing a connector. For each backward-infinite word the actual
forward counter at a vertex is determined by the last reset, which
is at finite distance. Such a path is in the reachable product
graph, since every underlying vertex is accessible at limit 11
and one can start the backward block at a reset edge. To justify
access to that reset edge, reach its source first. The next reset
is legal at any incoming count and forgets it.

On $46\to53$, read `1123111` then the period `3111` inwards
and $y_{\rm out}(k)$ outwards. On $49\to56$ at $k\equiv2\bmod4$
read $y_{\rm out}(k)$ inwards and $X$ outwards. The first two
and five active steps on the two sides can still be joined, since
the intervening active edge gives a run of length eight, with a
reset on either side. This is the same finite test as `bridge` in
[series.py](../2026-12-29-paths/series.py). The greedy verification
uses `Proof.run` there with the reduced graph. For $11\le k<28$
it is literal, and for $k=28+r+4h$ the
[affine induction](../2026-12-29-paths/series.md#verifying-the-formula-for-unbounded-n)
checks all $h\ge0$ using nine variable blocks overall. These are
maxima over all admissible continuations at each vertex.
Thus the claimed value is attained. For the other residues the
marked upper bound is already the same number.

This proves strict loss precisely at $k=8$ and $k\equiv2\bmod4$.
It also proves strict increase of $C_k$. For the comparison from
10 to 11 and subsequent comparisons one may use the first differing
digits of consecutive $y_{\rm out}$, exactly as in the marked proof.
The inward-to-outward substitution at residue 2 occurs strictly
after the deciding digit in both adjacent comparisons.

## Size of the correction

On $k=10+4j$ put $\Lambda=19+6\sqrt{10}$. The two variable fractions
start with the same
$$
 U_j=ABP^{j+1}WP^{j+2}.
$$
After this prefix the marked tail is $[C;H]_*$ and the other is
$[E;P^{j+2}E]_*$. As $j$ increases the latter tends to $[E;P]_*$,
different from the former by their third digits. The bottom row of
the matrix of $U_j$ divided by $\Lambda^{2j}$ tends to a strictly
positive row. Indeed the positive matrix for $P$ has determinant 1
and trace 38, so $\Lambda^{-j}F_P^j$ in matrix notation tends to a
positive rank-one projection. The intervening matrix has positive
entries.

Writing the bottom row as $(c_j,d_j)$, the absolute difference of
the images of $u,v$ is
$|u-v|/((c_j u+d_j)(c_j v+d_j))$.
Thus $\Lambda^{4j}(B_k-C_k)$ has a finite strictly positive limit.
The [marked asymptotic](../2026-12-29-paths/series.md)
gives a finite strictly positive limit for
$\Lambda^{2j}(E_{11}-B_k)$, proving the asserted quadratic comparison.
