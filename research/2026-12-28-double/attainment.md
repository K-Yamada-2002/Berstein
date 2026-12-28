# Realizations

## The identity from the marked center

Take the main component $C$ of $G_{39}$. At the vertex with
suffixes `22` and `2112` and matrix $(2,-9,-8,-14)$ any
right-infinite path gives two fractional tails $X,Y$ with
$Y=m(X)$. Prepend
$$
                 u=21221122211222,\qquad v=12122211222112
$$
respectively. The matrix test is
$F_v^{-1}(11/10-F_u(\cdot))=m$. Hence the new fractions sum to
$11/10$. The two binary prefixes are separately readable into
the vertex on the corresponding streams, as checked backwards
by [seed](check.py). Thus for each stream the past at the start
of the path can be compared with that in a two-sided extension
in $C$, agreeing for at least the 14 digits of the prefix.
All later positions agree for still more digits. The error in
any such past is at most $1/Q(w)^2<10^{-4}$ for $w=u$ or $v$,
where $Q(w)$ is the bottom right entry of the prefix matrix.

Now put the two extended fractions on opposite sides of a 3.
This gives central height $4.1$. The prefixes have only 1 or 2,
and every subsequent height is at most $A+10^{-4}<4.1$ by the
preceding comparison. This argument only needs a separate
backward extension for each of the two estimates. Any other
vertex of $C$ is accessible by a fixed connector from the one
just used.

Take a path visiting increasingly long pieces of the two
maximizers, one for each stream, from [the smaller graph](gap.md).
Strong connectivity supplies the connecting paths. The limsup
on either stream is exactly $A$, since all sites deep on the
path agree to arbitrary precision with heights on two-sided
paths. The preceding construction realizes both limsups on a
single pair in the marked fiber. Smith reduction for $11/10-x$
gives $A\in\mathcal L_{100}$.

## Classification up to unimodular maps

Conversely every pair in the marked fiber consists of ternary
fractions $x,y$ with $x+y=11/10$ (a 4 violates the bound, and
the center must be 3). The heights on each arm have the same
limsup as its one-sided expansion by contraction. They are
at most $4.1$ in limsup, hence at most $A$ by the gap and
Smith reduction. For an arbitrary point of $E_{100}(A)$ the
two future tails eventually follow $G_{39}$. The main component
reduces to the marked construction by the preceding entrance.

Both remaining components are cycles giving rotations of
`111323` on each stream. Their paths give actual related pairs
by the graph argument, so this equivalence class does occur.
To exclude it from $[D]$, restart the $R_{39}$ search with
just the affine relation $Y=11/10-X$ and empty histories. Here
no past equation is needed. Every marked solution avoids all 39
words on each arm, so the future rectangle tests and complete
successor enumeration retain it. The affine search has 1,210
states, 936 admitting infinite continuations. Its bi-infinite
part has exactly the vertices and edges of $C$, as checked by
`marked` using both suffixes and the matrix, independently of
numbering. No projection of $C$ reads ten consecutive copies of `111323`,
by the subset test in `exceptions`. Thus even an eventually
periodic expansion in that class cannot occur in the marked fiber.

Together with Smith reduction and countable stability, this gives
the saturation formula and $d_{100}(t)=\delta$ for $A\le t<B$.
The fractional projections of $C$ have dimension $\delta$ as well.
One direction follows by the entrance construction, the other
by the eventual paths of all the marked arms. Either stream works
by reversing the marked word. All vertices give the same dimension
because a fixed finite connector acts bi-Lipschitzly.

## The larger endpoint

Use the following four pairs of strings. The order in the table
is $(Y,X)$.

| Name | Destination digits $Y$ | Source digits $X$ |
|---|---|---|
| $P$ | `331213` | `331213` |
| $T$ | `331212312113312123121332111321112133133` | `331331211123111233121321213311213212133` |
| $R$ | `312133` | `312133` |
| $S$ | `31213` | `31213` |

Let $m_P=(2,-8,-7,-22)$ and $m_R=(2,-7,-8,-22)$.
For each of the arrows
$$
      P\xrightarrow{P}P,\quad P\xrightarrow{T}R,\quad
      R\xrightarrow{R}R,\quad R\xrightarrow{S}P
$$
with label $(v,u)$ we have $m_{\rm start} F_u=F_v m_{\rm end}$
up to sign. Each of $m_P,m_R$ fixes the fractional infinite
repetition of its own period. Thus at the start of any infinite
path the future equation holds. Indeed one can append the
period at the far end of each finite path and take limits.

The two-sided junctions $P^\infty T R^\infty$ and
$R^\infty S P^\infty$ have only two heights at least $4.09$
in total, both equal to $B$, on opposite streams at indices
17 and 21 in $T$ (starting from zero). For the two marks,
the complete-quotient matrix is $G$ from (2) and the two
exterior fractions are $v_*$. For all sites within eight
digits of a change the direct [exact check](endpoints.py)
uses the positive periodic root
$$
          (a-d+\sqrt{(d-a)^2+4bc})/(2c)
$$
for the period matrix, with discriminant $2$ times an integer
square. Comparisons are in $\mathbb Q(\sqrt2)$. Elsewhere
the radius-eight periodic window suffices. The only factors
from $R_{39}$ are a single `12331213212` in the source of $T$
and its reversal in the destination, both starting at index 14.

Concatenate $P^n T R^n S$ for $n=1,2,\ldots$. Every limiting
window as the index goes to infinity belongs to one of the
junctions or pure periods. Both limsups equal $B$. Smith
reduction for $m_P$ gives $B\in\mathcal L_{100}$, and both
endpoints are in $\mathcal M_{100}$ by inclusion. This finishes
maximality. At $B$ a two-sided occurrence of any extra word
forces the two marked streams above exactly, by equality in
(2) and injectivity of infinite continued fractions.
