# A one-site maximum and a two-site obstruction

Use [the two charts](graph.md) and the notation in the [theorem](README.md).
The verification here is [check.py](check.py).

## Smaller language

Given any directed edge emitting 3 on stream $s$, optimize the
fractional tails seen immediately before and after that 3. For
the past reverse the edges. From a subset of vertices take the
closure under emissions on the other stream, then retain all
destinations giving the desired next digit on $s$. At least one
such emission is possible. For the maximum take the smallest
digit first, then the largest and alternate, for the minimum
start with the largest. Include parity in the subset state.
When the state repeats, this gives an exact ultimately periodic
word. All prefixes lift and finite branching gives an infinite
lift. Prepending a fixed word reverses the choice precisely for
odd length.

In $G_{39}$ there are 229 edges emitting 3. Only four can reach
$4.099$, by exact bounds using the first 48 digits of the two
maximizing tails and $J$. For each of the four the two greedy
words, up to order, are
$$
     2122111121331333\,\overline{121333},\qquad
     1212312\,\overline{113221113222}.
$$
Equality of eventually periodic words is checked through the
longer preperiod plus a common period. Both sides can be chosen
independently across the fixed edge. The four edges belong to
the main component, two on either stream. All heights at
digits 1 or 2 are below 3.6. Thus the maximum anywhere in
$G_{39}$ equals $A$. Moreover for any streams satisfying (1)
and avoiding all 39 words, starting the chart far to the left
and extending the resulting path backwards bounds every height
by $A$ (the error tends to zero). The corresponding claim for
eventual avoidance is a limsup bound.

## Larger language

Only six words are lost from the ban list. At a specified occurrence
use the 3 with greatest elementary lower bound, taking the last one
on a tie. On every eligible edge of $G_{33}$ read backwards and
forwards until just covering the specified word on its stream,
allowing all intervening emissions on the other. This records
the two endpoint vertices and **both** emitted words in forward
order. The finite counts include both choices of stream.

| Required word | Paths | After single-position tests |
|:---|---:|---:|
| `212312132` | 0 | 0 |
| `231213212` | 0 | 0 |
| `2123121333` | 8 | 0 |
| `3331213212` | 4 | 0 |
| `12331213212` | 8 | 2 |
| `21231213321` | 16 | 2 |

At every 3 in either recorded word use the visible digits and
the greedy **minimum** from the appropriate two endpoint vertices.
For 32 paths some 48-digit rational lower bound already exceeds
$B$. For the remaining four permute the streams as recorded in
[the output](replay.json) to call their marked complete quotients
$3+y$ and $3+y'$, with the respective past endpoints $-x,-x'$.
For the source stream containing `12331213212` we use index 7
(counting from zero), or for a required `21231213321` on the
destination we use its index 3. In both cases the other mark
is specified in the last list of the recorded case, which gives
the source stream number and then the two mark indices.

If $u,v$ precede the marks **inside** the recorded paths and
$m$ maps source to destination at the initial vertex, then the
map in complete-quotient coordinates is
$$
 G=(F_v J_0)^{-1}m(F_u J_0)=
        \begin{pmatrix}362&266\\97&71\end{pmatrix},
 \qquad J_0(z)=1/z.
$$
This integer identity is checked up to sign for all four cases.
For all four the two exterior greedy minima, for $y$ in the
future of the source mark and $x'$ in the past of the destination
mark, are exactly
$$
             v_*=\langle21213311213212,133312\rangle .
$$
Set $U=362/97+y,\ V=362/97+x',\ K=100/97^2$.
From $3+y'=G(3+y)$ and $-x'=G(-x)$ the heights are
$$
       h=U+K/V,\qquad h'=V+K/U.
$$
Both $U,V$ are at least $W$. For $T=\max(U,V)$,
$$
       \max(h,h')\ge T+K/T\ge W+K/W=B.                         \tag{2}
$$
Equality forces $U=V=W$. The maxima are compared **across**
streams. Minimizing each height separately would leave four
unresolved branches.

These arguments apply to an occurrence arbitrarily deep on a
one-sided path by passing to a two-sided limit of centered paths,
or to a marked occurrence on two-sided streams by starting far
enough back and passing to the limit. For the latter, the bounded
run length gives positions in the other stream tending arbitrarily
far from the starting cut as well. One can take limits centered
in the two streams separately. The residual at the marked path
takes finitely many values. In either case, under a strict upper
bound $B$, the six words must therefore be absent, eventually
for limsups. We can restart the smaller chart and deduce the
bound $A$. This proves the exclusion in the theorem.

## Stability of a crossing

There is an absolute $\epsilon_0>0$ such that on a bi-infinite
$G_{33}$ path with both ceilings at most $B+\epsilon$,
$0\le\epsilon<\epsilon_0$, only the last column of the table
can occur. Indeed the discarded cases have a fixed positive
margin. By (2) and $1-K/W^2>0$,
$$
       0\le y-v_*,\, x'-v_*\le C\epsilon .
$$
The formulas through $G$ and $G^{-1}$ give $O(\epsilon)$
proximity in $x,y'$ as well. All four marked tails are thus
within $C'\epsilon$ of the explicit [crossing](attainment.md).
The same estimates with a slightly enlarged tolerance apply
to all sufficiently deep occurrences for limsups at most
$B+\epsilon$, $\epsilon>0$. For example, discard an initial
segment so all remaining heights are below $B+2\epsilon$, and
extend the path backwards in its strongly connected component.
The errors at the marks go to zero by contraction. These
estimates will control overlaps of different occurrences.
