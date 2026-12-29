# From the extremal continuations to actual spectrum values

Notation is as in [the active-length proof](series.md) and
[the cost calculation](budget.md). We use the continued-fraction
definitions of Markov and Lagrange values. The Lagrange construction
can be read as a one-sided infinite sequence. A value read to the left
using a finite past differs from any infinite completion by a quantity
tending to zero with that past length.

## A peak far from the original mark

Let a doubled-graph supremum $b$ be given by a 3-edge whose maximizing
inward fraction cannot contain either of the fixed connectors. Then
arbitrarily long centered blocks with heights approaching $b$ are
available **inside the outward graph alone**. In fact each backward
prefix is admissible there and can be joined to a root. If needed take
a subsequence of longer prefixes to realize a two-sided path. The
central height at the given edge is $b$ and every other height is
at most $b$ since any finite block can likewise be read on an arm
reached from a root. The ambiguity in the two tails outside the block
tends uniformly to zero. This gives $b\in M_3$.

For the Lagrange value put successively longer such blocks on a
single arm, joining them by paths through state 16 back to a root
before choosing the next block. Any height on this arm with the
original mark behind it is bounded by $b$. Discarding that original
mark only changes heights by a quantity tending to zero. At the
specified centers the heights converge to $b$. This gives $b\in L_3$.

In the graph with the restriction on active length, every surviving
state has a path to state 16 with a fresh count. Indeed, take an
infinite future until the first reset, which occurs within $N$ digits.
Use a pad of at most four digits to 16 and a 2-loop. For $N\ge8$
this is legal, as all counts have been reset before the pad.
From 16, `1111` and `331` lead back to the two roots without any
active steps. See [the finite check](realize.py).

For $N\ge9$ with $N\not\equiv2\pmod4$ the winning edge is
$46\to53$. The unique maximizing inward fraction has digits
`112311` followed by an infinite repetition of `1311` and does
not contain a connector. This proves the two spectrum inclusions.
No actual noncentral location on a rooted arm attains $B_N$ in
these cases. Equality would require this very expansion by
uniqueness of regular infinite continued fractions and equality in
the two one-sided upper bounds. At $N=9$ use the unique winning edge
of [the finite graph](series.json). The original fixed 3 has a
strictly smaller height.

## When the maximizing path crosses the fixed center

Use the first arm `111111` followed by $3\overline H$, and the second
arm `1231` followed by the strings below. Star on a string means
reversal. The single digit in brackets is the new peak.

* For $N=8$, take
  $$(AB)^*\,[3]\,11232\,\overline{313231333132313232}.$$
* For $N=10+4j$, take
  $$(P^*)^{j+2} W^* (P^*)^{j+1} (AB)^*\,[3]\,112311\,\overline{1311}.$$

Reading inwards from the new peak includes the old connector
`13213111111` and then $3\overline H$, hence exactly $C\overline H$
at the end of the prescribed preperiod. The [reader](realize.py)
checks all the pieces. In the second case each initial `3231`
returns to 32 using four active edges. $W^*$ takes 32 to 7,
using one active digit then seven resets. The first `3231` from 7
returns to 32 using two resets and two active steps. The common
$(AB)^*$ uses seven active steps, three resets and two active steps
before reaching 49. Thus the longest initial runs have length
$4j+9=N-1$. The run through the new peak has length eight in the
second case and seven in the first. The periods are legal and have
a reset, ending with one. These words attain exactly $B_N$ at
the displayed location.

The original center also has to be checked. For the second arm
retain only `1231` followed by $(AB)^*$ in the first case or by
`32313231` in the second. Take the whole remaining interval
$[0,1]$ and the 180-digit enclosure on the first arm. The
[two upper endpoints](realize.json) are below $4.31051<B_8$.
All other positions are covered by the definition of $B_N$, so
this is a Markov representation.

Cut each arm after successively more periods, at a reset. Pad both
to 16 and continue by twos. The noncentral upper bound continues
to apply, and the original center stays below $4.31051$ by the
same prefix bound. Join the resulting blocks in their original
orientation separated by runs of twos of lengths tending to
infinity. Any fixed window far enough along this concatenation
is a window of one such padded realization or consists of twos.
Thus the limsup is at most $B_N$ by uniform continuity in the
window length. At the selected peaks the heights tend to $B_N$.
This gives the Lagrange inclusion and finishes the asserted
attainment criterion for $N\ge9$.

## Two and three added prohibitions

For the longest choices at $k=2,3$ the extremal fractions in
[eight.json](eight.json), in either order, have one entry
$[112323;1323]_*$. The other is $[121123;1323]_*$ or
$[121122131123;1323]_*$ respectively.
Neither arm contains a connector. [Direct checking](reduction.py)
gives pads to 16 of length at most four and the same return
paths to the roots. Thus the first argument applies to each of
$H_2,H_3$. The three fractional values are respectively
$$
 \frac{35-\sqrt{10}}{54},\qquad
 \frac{160-2\sqrt{10}}{213},\qquad
 \frac{98690}{136831}-\frac{\sqrt{10}}{547324}.
$$
They follow by solving the period fixed point and applying the
three prefix matrices. The sums with 3 are checked in
[the reduction record](reduction.json).
