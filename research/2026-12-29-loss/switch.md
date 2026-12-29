# Lower bounds for every choice of local rules

We use the [equality inputs](clock.md), [word sums](bounds.md)
and $h=\rho^n$. All constants below are independent of large $n$.
In particular none depends on a presentation of a competing shift.

## A conflict inside every marked window

For each balanced prefix pair $(U,V)\in\mathcal C_n$ we make
three finite words of length $n+2L$, with $L$ fixed. They have
a common central string $U^{\rm rev}3V$ of length $n$, with $L$
further digits on each side. Call the words $A,B,C$ for this pair.

1. $A$ and $B$ are protected, even at the marked 3. In $C$ the
   marked height is strictly above $q$ for all ternary exteriors.
   It has the left arm of $B$ and the right arm of $A$.
2. In all three words all noncentral heights are at most $q-\eta$
   for a fixed $\eta>0$. All three marked heights are above
   $q-\eta/2$. These statements hold for arbitrary ternary exteriors.
3. The marked position in any of the three determines the endpoints
   by performing $n-1$ balanced reads and then extending by $L$
   on both sides.

To prove this, choose an exact pair with the given prefixes.
Follow its entrance and common graph until both prefixes have
been read. Only boundedly many additional digits are needed by
the two-rule comparison and the run bound. From each possible
state fix four distinct infinite paths which eventually emit
only binary digits. These exist by branching, strong connectivity
and the binary continuation test. For example, take a route to
a branching vertex, use two loops with different first digits in
either order with repetition allowed, and then take a route to
a binary cycle. The pairs are distinct by deterministic reading
and digit separation. The left coordinates alone are distinct
since the right coordinate is $q-3$ minus the left one.

Order the four resulting full left fractions as $x_1<x_2<x_3<x_4$.
The separations are at least $c\ell_U$ by the derivative bound,
the bounded length changes and finitely many sets of chosen
continuations. Write $y_i=q-3-x_i$. Use the following pairs.

| word | left | right | sign of central height minus $q$ |
|:--|:--|:--|:--|
| $A$ | $x_1$ | $y_2$ | $-$ |
| $B$ | $x_3$ | $y_4$ | $-$ |
| $C$ | $x_3$ | $y_2$ | $+$ |

All these infinite mixes have the uniform noncentral guard.
Truncate at the specified $L$ digits beyond each original arm
prefix. The effect of arbitrary ternary exteriors at the center
is $O(2^{-L}\ell_U)$ by balance and the product bounds. Within
a fixed additional number of digits beyond $U,V$ the selected
continuations have become binary. Thus the distances from all
retained 3s to both ends grow uniformly with $L$, and the changes
at these positions tend uniformly to zero. Digits 1 and 2 are
safe directly. Choose a fixed large $L$ to keep the signs and a
strict uniform noncentral guard. Since the original central
windows shrink uniformly, the remaining assertions follow.

For each type the sum of the full word weights is comparable to
$h$ by (1). No overcount occurs. A single word cannot carry two
different distinguished positions by the separation of their
heights. With the position fixed, the decoder recovers $U,V$.

## What every inner and outer model must do

Let $Y\subset X$ be given by arbitrary exclusions of length at
most $n$. Equivalently, a sequence belongs to $Y$ whenever every
one of its length-$n$ factors occurs in $Y$. If both $A,B$ occur
in $Y$, take the entire left continuation of an occurrence of
$B$ and the entire right continuation of one of $A$, merging
their common length-$n$ string. Every length-$n$ factor occurs
in one of the two original sequences. This would put $C$ inside
$Y$, impossible. Select one of $A,B$ that does not occur, for
each pair, and denote the resulting family by $\mathcal E(Y)$.
Its weight is again comparable to $h$.

Conversely consider any bilateral concatenation of high words
$C$ and protected words. It belongs to $O_n$.
For a given length-$n$ factor, change every $C$ to $B$ or $A$
so as to preserve that factor. It can meet at most one of the
two length-$L$ flanks of any $C$ because of the common central
string. All components after replacement are protected, yielding
a witness in $X$ for the factor. Different factors need not use
the same replacement.

## A uniform supply of long protected pieces

Take **any** nonempty subshift $Y\subset X$. If
$Z_m(Y,s)\ge 1/2$, there is, for $m$ sufficiently large, a
family of protected words of lengths in $[m-2b,m+2]$, of total
weight at least $c_3>0$, each containing a length-$m-2b$ core
in the language of $Y$. Here $b$ and $c_3$ are uniform.

Indeed group the words of $Y$ of length $m$ by the middle
$m-2b$ digits. For each such core use the rectangle test on
its two length-$b$ exteriors from these words.
[Sections 2 and 3 of the grid argument](../../theory/verified/grid-pressure.md)
give total weight $O(e^{-\beta b})$ for bad groups, using the
bounded sum over the middle cores in $X$. Take $b$ fixed to
make this less than $1/4$. In every other group the same
two added digits 2 of that argument produce a protected word
containing the unchanged core. The lengths, weight distortions
and number of preimages are bounded in terms of $b$ alone.
This proves the assertion. In particular it does not require
a uniform mixing time for $Y$.

## Insertion without a factor growing with $n$

Fix $K$ large, independently of $n$, and take the integer lengths
$$
                  4n\le m\le K/h
$$
in a progression of step $2b+3$ so that all output length
windows are disjoint. For an inner model suppose for contradiction
that $s-d(Y)<\epsilon h$. For any of these $m$,
$$
 Z_m(Y,s)\ge16^{-m(s-d(Y))} Z_m(Y,d(Y))\ge16^{-K\epsilon}.
$$
After $K$ is chosen, take $\epsilon$ small enough to give the
required $1/2$. For the outer argument simply use $Y=X$ for
the protected pieces, with $Z_m(X,s)\ge1$.

In each case collect the protected pieces from these lengths.
Their total weight is at least $c_4 K/h$ for large $n$. In the
inner argument concatenate $j$ ordered pairs consisting of a
protected piece followed by a word from $\mathcal E(Y)$.
These words occur in $X$ by padding with all 2s.
In the outer argument concatenate the same way using the high
words $C$, with protected pieces from $X$. They occur in $O_n$
as proved above. Each marker family has weight at least $c_5h$.

We detail the bound on parsing multiplicity in the inner case.
Inspect a finished string for **all** contained occurrences of
$\mathcal E(Y)$. No such occurrence can lie entirely inside one
of the unchanged $Y$ cores. Thus all their centers lie within
$O(n)$ of an inserted word or an end of the string, because
only boundedly many digits of a protected piece lie outside
its core. Distinct centers have separation at least $c_6n$.
In fact the center of each occurrence is this far from both
ends of its marker by balance. Another center inside that
marker contradicts its guard, as seen by evaluating the same
padded string. Thus there are at most $C_7 j$ possible centers
for an absolute constant for these two levels. Each chosen set
of centers determines every endpoint and every intervening
piece. The multiplicity is bounded by $2^{C_7 j}$. In the
outer case the centers are exactly the sites above $q$ with
the fixed padding, so parsing is unique.

The product inequalities now give at least
$$
                 (2^{-C_7}4^{-2s}c_4c_5 K)^j
$$
in weight of distinct strings in the appropriate language.
Choose $K$ so the base exceeds 2. Each string has length at most
$2Kj/h$ for $n$ large. In the inner case the uniform word sums
of $X$ bound this weight by $O(1+Kj/h)$, impossible as
$j\to\infty$ with $n$ fixed. In the outer case the argument gives
$P_{O_n}(s)\ge h\log 2/(2K)$. Indeed if pressure were smaller,
submultiplicativity would bound every fixed-length sum by a
constant times an exponential with strictly smaller exponent,
again a contradiction on summing the possible lengths.
Using (2) proves
$$
                 s-d(Y)\gg h,\qquad d(O_n)-s\gg h .
$$
The first estimate is uniform over all $n$-local inner shifts.
Together with (3) and (4) this proves the stated orders.
