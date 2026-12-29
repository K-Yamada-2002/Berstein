# Small exact examples

[check.py](check.py) uses only rational arithmetic for the height
tests. For each centered word take both exterior variables in
$[0,1]$. The lower bound must exceed $a$ at every marked vertex,
the upper bound be below $a$ at every other vertex. Every upper
bound must be below $b$. This stronger test for marking happens
to suffice. The checker trims dead ends, asserts all cyclic
components are simple, and counts paths between cyclic components
through acyclic vertices, recording also the possible marked lists.
See [the results](example.json).

## Classical sublevels

Here $b<3$, so the alphabet is binary. Generate by successive
overlap, excluding only words with a subword forced above $b$.
The surviving upper bound proves the exact presentation of $X_b$.
In the table the single high cycle is given up to rotation.
There are no connectors between distinct cycles. Each window
therefore contains exactly one value of $M$.

| $a$ | $b$ | Radius | Cycles | High period |
|:---|:---|---:|---:|:---|
|2.8|2.9|3|2|`2`|
|2.9|2.98|5|3|`1122`|
|2.98|2.997|7|4|`111122`|

## Imposed finite-type restrictions

For the rest of this note consider **only the specified subshift**
in each example. Its Markov values form a subset of the classical
ones. The upper bound checks that the entire imposed subshift
is in $X_b$. No converse is intended. We use $a=4.12,b=4.21$.
The source for each graph is one long finite word. Allow exactly
the length-50 factors of that word, with vertices its length-49
factors. Write $\bar v$ for the reversal of $v$.

### Low cycles

Take $u=1121221,\ v=112122$. Use the two sources
$$
 \bar u^{32}\,3\,v^{32}\bar v^{32},
 \qquad
 \bar u^{32}\,3\,v^{32}\bar v^{32}\,3\,u^{32}.
$$
Here powers of a reversed word mean repetitions after reversal.
The checker finds precisely the indicated cycles, in order,
with one connector between successive cycles and **no** others.
All cycles are low. All binary sites have height below $4$.
At a 3 with infinite adjacent outer and inner runs the height is
$$
   t=3+[0;u,u,\ldots]+[0;v,v,\ldots].
$$
This is also the value on the reflected transition. Breaking
the $v$ run with $\bar v$ decreases the inward fraction
because $v$ has even length and $\bar v$ begins with 2 in
place of 1. This comparison persists with the other 3
present. Indeed the three connectors are fixed up to turns
at the intervening cycles, and each interior cycle visit
already includes a 49-digit periodic window. Thus the
separating repetitions can vary only by full periods and
the first differing digit is retained. The reflected
comparison works for the other mark too.

If either variable count tends to infinity in the four-cycle
example the maximum tends to $t$. With one variable in
either example the same is true. The maxima actually
take infinitely many values by the fixed-offset argument.
Thus the restricted derived set in the window is the
singleton $\{t\}$, with exponent $1$ in the first example
and $2$ in the second. In particular one cannot replace
the bound four in [the rank theorem](rank.md) by three for
general finite-type restrictions even using the Perron height.

### Two high cycles

Let $u=2211121,\ w=1121111$. Use
$$
       \bar u^{32}(3w)^{32}\,323\,(\bar w3)^{32}u^{32}.
$$
The two inner periods are distinct up to rotation and
are reversals. Their common maximum $t$ occurs at 3.
The checker again finds the indicated chain with one
connector per step and no others. This time the inner
cycles are both high.

No path exceeds $t$. Between consecutive 3s oriented as
in the first high cycle the gap word is $w$, and on the
second it is $\bar w$. The central connector inserts a
gap of one digit 2. The outer connectors use the displayed
binary ends. These statements follow directly by repeating
the cycles within the source, since only full turns can
change and all connector paths are unique. At a 3 every
change on either side from a periodic end past a whole
number of such gap words and their 3s replaces a leading
1 by 2. Each intervening turn has even length, hence
the changes decrease the two fractions. This proves the
required global maximum bound. A finite traversal of both
inner cycles approaches $t$ from below if either count
diverges. All paths with a high end have supremum $t$.
Again there is one derived point in the window and $k=2$.

The ranking and size arguments for a graph satisfying
conditions 1 and 2 apply to these restricted examples
directly. In particular the common-ratio argument applies
to the last example. None of the examples tests for
the absence of **other** classical values near these
restricted derived points.
