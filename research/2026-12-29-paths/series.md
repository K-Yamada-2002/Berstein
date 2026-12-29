# Exact noncentral cap for every active length

We write $[U;V]_*=[0;U\overline V]$ for two strings, concatenating
before taking the continued fraction. A periodic block need not have
least period. Use the following digit strings.

|Symbol|String|Symbol|String|
|:--|:--|:--|:--|
|$A$|`121122`|$B$|`131123`|
|$P$|`1323`|$D$|`1322`|
|$E$|`1333`|$W$|`12131133`|
|$C$|`132131111113`|$H$|`1113`|

Let $X=[112311;1311]_*$ and $Y=[AB;P]_*$.
For $N=8+4j+r\ge9$, $0\le r<4$, put $p=P^j,q=P^{j+1},t=P^{j+2}$.
The following two candidates are the best fractions on the variable
side. In the first column this side is read **outwards** from the
destination of edge $46\to53$. In the second it is read **inwards**
from the source of $49\to56$.

|$r$|$y_{\rm out}$|$y_{\rm in}$|Larger|
|--:|:---|:---|:---|
|0|$[A;BpD]_*$|$[ABpC;H]_*$|out|
|1|$[A;Bq\,23\,qD]_*$|$[A;BpD]_*$|out|
|2|$[ABqW;tE]_*$|$[ABqWtC;H]_*$|in|
|3|$[A;BqEtD]_*$|$[A;BqWtD]_*$|out|

For $N=9,10$ only the winning entry is needed below. The exact formula is
$$
 B_N=3+X+\max(y_{\rm out},y_{\rm in}).
$$
For $1\le N\le10$ the [finite table](series.json) gives the two fractions
directly. In particular
$$
 B_8=3+[ABC;H]_*+[11232;313231333132313232]_* .
$$

## The digit graph and exact comparisons

Use the two marked roots 1 and 32, after the stems `111111` and
`1231` respectively. The ordinary graph and its active colors come
from the pinned [Hazel chart](../2026-12-20-width/hazel.json) and
[rank data](../2026-12-25-revisable/branch/layers.json).
Use the [eleven rules](../2026-12-28-run/marks.py) from these roots
onwards. The state records the ordinary state and all unfinished
matches. The [graph construction](../2026-12-28-escape/guard.py)
gives 87 states, of which 77 are reachable. Edges are colored
by the ordinary state at which the digit is read.
Indices here are those of this 87-state graph.

For each edge $i\xrightarrow{3}j$ we take the sum of 3, the
fraction read inwards from $i$, and the one read outwards from $j$.
Give every edge $v\xrightarrow{d}w$ a reversed copy
$\sim w\xrightarrow{d}\sim v$ with the same color. From $\sim1$
read `11111131231` to 32 and from $\sim32$ read `13213111111`
to 1, resetting the active count. These connectors go through
the original center. Digits 1 and 2 have heights below 4.
The fixed 3 in the stem has height below 4.135, even before
the active restriction, by [the two-sided enclosure](reader.py)
in `two` using 100 iterations and scale $10^{34}$.

A finite graph with no dead ends gives a largest fractional tail.
Keep all possible current vertices, choose the least digit at
even depth starting at zero, the greatest at odd depth, then
keep all successors for that digit. This is the alternating
lexicographic order of regular continued fractions. A repeated
set with the same parity gives the period. Finite paths for every
prefix give an infinite one by compactness. A backward reading
that never enters a connector need only give a **supremum**.
Every finite part can be prefixed by a path from a root whenever
all the vertices in the graph used are reachable. The two sides
of the marked edge can be chosen independently once its actual
states are fixed.

For $1\le N\le10$ store the run length in the state, starting at
zero, dropping the edge that would bring it to $N$. Take the
reachable graph and remove all vertices without infinite futures.
[The finite calculation](reader.py) in `special` takes every
remaining edge labeled 3. Reachability is preserved in the
pruning since a path ending at a surviving vertex already has
an infinite continuation. Enclose each periodic fraction using
180 digits with free tail $[0,1]$ by rational arithmetic. All
overlapping contenders at the top are resolved by exact digit
comparison of the eventually periodic pairs, possibly exchanging
them. This proves the first ten values and their strict ordering.
At 9 and 10 these independent computations give exactly the
winning entries in the displayed formula.

## Reduction to two edges

Before restricting the active count there are 59 possible 3-edges.
[Calculation](reader.py) `two` checks that 57 of them have supremum
below $4.311224$. Both remaining edges give $3+X+Y=E_{11}$
before the restriction. Since $B_9>4.31135005544417$ and the sets
of admissible sequences increase with $N$, only those two edges
can win for any $N\ge9$.

For $N\ge11$ compute the maximum on each side of each of those
two edges, temporarily ignoring the active count on the other
side. At both maxima, inwards the first two digits are active
and the third resets. Outwards five digits are active and the
sixth resets. [The check](series.py) in `bridge` follows the
possible edges for all four prefixes, including all sources if
there are several. The middle edge is active, so across the cut
the common run is of length $2+1+5=8$. Pairing the maxima does
not violate the restriction. The other fraction on both edges
is $X$, with the equivalent writing $[1123111;3111]_*$ on
the inward side of $46\to53$.

## Greedy reading with a counter

Use the doubled graph with its two connectors. For a vertex $v$
let $c(v)$ be the smallest number of active steps needed before
a reset edge can be chosen. The recurrence is the minimum over
the outgoing edges of 0 for a reset and $1+c(w)$ for an active
step to $w$. Starting at 100 gives after 20 iterations a fixed
point with maximum 10. Because an active step adds 1, following
a minimizing choice reaches a reset and verifies the minimum.

If $a$ active edges precede $v$ in the reading, viability is
equivalent to $a+c(v)<N$. Necessity is immediate. For sufficiency,
take a shortest way to the reset. In the outward graph a state
with a fresh count has a pad of length at most four to state 16
and then a loop of twos. In the backward graph the reset may
start the connector, or reach another reversed state with fresh
count. All 77 vertices of the ordinary forward graph are
reachable at threshold 11, checked by `product(11)` in `bridge`.
One may therefore continue through the reversed access path
from a root, cross the connector and extend forwards. This
also justifies approximating any infinite backward reading by
finite pasts belonging to the marked problem. The first two
and five digits on the two sides of the distinguished edge
allow these paths to be joined as above.

At a fixed vertex with several possible current counts, the
least count gives all the possibilities. After one step take
the least count for each successor and keep precisely the
viable ones. The check in `Proof.literal` verifies that **no**
better digit has such a successor. It retains the full list
for the requested digit.

## Verifying the formula for unbounded $N$

[The verifier](series.py) checks $11\le N<28$ directly. For
$N=28+r+4h$, $h\ge0$, the displayed strings have $j=5+h$.
Write each variable power as $P^2 P^h P^m$ with $m$ equal to
3, 4 or 5, as appropriate. The four residues use the same
verification rule.

* Outside a variable block every counter is an integer affine
  function of $h$. Inside a block, at repetition $i$,
  set $h=1+i+u$ for independent $i,u\ge0$. The triple
  $(a,b,c)$ represents $a+bi+cu$. Componentwise comparison
  is sufficient for uniform inequalities. At every minimum
  used, one of the forms is checked to be least everywhere.
  A viability test must hold everywhere or fail everywhere.
  No sampling or extrapolation of the comparisons is used.
* For $P^h$, let $S(h)$ be the map of vertex to counter at
  entry. From the first step of four digits when $h\ge1$
  propose an additive increment $\delta_v$ on each vertex.
  Require unchanged keys and constant increments. Check the
  four steps on the entire symbolic input $S(h)+i\delta$.
  The output must be $S(h)+(i+1)\delta$ for all $i,u\ge0$.
  Thus the exit map is $S(h)+h\delta$ by induction, also
  for $h=0$. The parity has not changed.
* The claimed periodic part must give the identical map
  and parity upon return. This proves greedy optimality for
  the entire infinite word. The [record](series.json)
  includes 13 such variable-block induction checks.

Finally compare the two entries in each row of the table.
The first differences are $D$ against $C$, $P$ against $D$,
$E$ against $C$, and $E$ against $W$, each after an even
number of digits. The alternating order gives the winner shown.
To compare successive winners, the four comparisons after common
even prefixes are $D$ against $P$, `23` against $W$, $W$ against
$E$, and $E$ against $D$. Each increases the fraction strictly.

After the prefix $ABP^j$, for each residue the winning continuation
converges to an irrational different from $[0;\overline P]$.
The four limits begin respectively with $D,P\,23,PW,PE$,
all of which force a difference. The continued-fraction matrix
of $P$ has determinant 1 and trace 38. After division by
$\Lambda^j$, $\Lambda=19+6\sqrt{10}$, the bottom row of the
matrix of $ABP^j$ converges to a strictly positive row by
diagonalization. For a matrix of determinant $\pm1$ and bottom
row $(c,d)$ the absolute difference of the images of $x,y$ is
$|x-y|/((cx+d)(cy+d))$. It follows that on each residue
$\Lambda^{2j}(E_{11}-B_N)$ tends to a finite positive constant.
This proves both the asserted convergence and the ratio limit.
