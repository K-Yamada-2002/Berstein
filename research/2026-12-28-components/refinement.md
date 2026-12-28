# A smaller exception using the past at a split

Source tree `61f9cbe07c05c57eba1f0789087d854d7515a124`. This sharpens
the estimates in [the interpolation argument](interpolation.md).
No positive-length interval follows from these upper bounds alone.

## Results

Use $I=(4.082,4.52173)$ and $J=[4.1,4.52]$ with $d,S,G$ as in
[the main statement](README.md). The small alternative in the
dichotomy has the following improved bounds. Dimensions here are
packing dimensions.

|Range|$\dim_P G(t)$ for each $t\notin S$|$\dim_P(L\setminus S)$|$\dim_P(M\setminus S)$|
|---|---:|---:|---:|
|$I$|$\le.08$|$\le.16$|$\le.785$|
|$J$|$\le.06$|$\le.12$|$\le.739$|

The last row uses the [connected inclusion](../2026-12-28-shift/README.md)
and its overlap with the earlier span. In particular **it suffices
and is necessary for Berstein's conjecture that
$\dim_H G(t)>.06$ at each $t\in J$**. The same equivalence holds
with packing dimension. When using this criterion, it is enough
to prove the following three assertions.

* $L$ has no missing or isolated points on $[4.1,4.116)$.
* $\dim_H G(t)>.06$ on $[4.116,4.217]$.
* $L$ has no missing or isolated points on $(4.217,C)$, where
  $C=4.31177457930760933725\ldots$ is the exact lower reach.

The equivalence on the two outside ranges follows from $S=L'$ there.
For $S$ there is also a simpler test than periodic padding. On $I$,
$S$ is the relative closure of the maxima of finite words padded
on both sides with infinite 2s. Indeed, any such word fits every
outer graph of slightly larger threshold and belongs to its principal
component. Conversely close peak windows in that component by
paths coming from and going to the 2 cycle, extending the ends
constantly. The proof of [principal heights](support.md#2-principal-heights)
applies without change.

## The parameters tested

In a nonprincipal component of $A(u,k)$ take the direction with no
cut. The tests use all windows of the actual bilateral words in that
component, with the following ranges. Take $k$ large enough for the
graph error $e_k<10^{-17}$, with $u+e_k<4.52173$ and $2k>50$.

|Alphabet|Range for $u$|Exponent $\sigma$|
|---|---|---:|
|1–3|$[4.115,4.2171]$|.06|
|1–3|$[4.319,4.4901]$|.06|
|1–4|$[4.49,4.52173]$|.08|

For the second row, we only **need** ternary components for $u<4.49$.
For $u\ge4.49$ the four-letter row applies even to ternary components.
Use [the old reduction](interpolation.md#4-components-containing-a-4)
for $u<4.49$ and deal with the isolated all-4 cycle separately.
Outside the union of these ranges the simple-cycle argument applies.
The overlapping endpoints leave room to choose $u$ slightly above a
given $t$ in the limiting proof.

## Rational tests at a node

Here is the full interpretation of [prune.py](prune.py).
Use alphabet $1,\ldots,x$ with $x=3$ or 4. Let $J_x$ be
$[1/(x+1),(x+1)/(x+2)]$ with endpoints rounded out in units
of $10^{-35}$. Each $F_k(y)=1/(k+y)$ maps this interval into it,
and first-digit images are strictly separated. For a fixed subrange
$[a,b]$ of thresholds, write $B=b+10^{-17}$.

All words in this test, including the known past $p$, are chronological
in the chosen direction. At each node let $r$ denote the fractional
tail reading the past backwards, and $z$ the fraction from the next
unread digit onward. Keep an outer interval $R=[r_-,r_+]$ for $r$
and an interval $W=[l,h]$ for the possible values of $z$.
Reading a digit $k$ replaces $R$ by $F_k(R)$ rounded outwards.
The fractional tail at the new location is $z'=1/z-k$.
Our two updates for $W$ are
$$
 J_x\cap[1/h-k,1/l-k]\cap(-\infty,T-k-r_*].
$$

1. For a necessary test use $r_*=r_-$, $T=B$, rounding outwards.
   Every actual path remains possible, since the height at the letter
   is $k+r+z'$. Apply this also to the known past starting with
   $R=W=J_x$. This may keep a spurious path, but cannot reject an
   actual one.
2. For a sufficient test, start **after** the known past, taking its
   resulting $R$ but resetting $W=J_x$. Use $r_*=r_+$, $T=a$,
   rounding inwards. If after a finite word the interval contains
   the enclosure of $\sqrt2-1$ obtained by integer square root,
   that word followed by all 2s has every new height at most $u$
   for every past under consideration. Read the inclusions backwards
   from the last position to check the assertion. The sites in the 2
   tail have height below 4. Old sites use bracketing, so need no
   test of this kind.

In both updates the interval $R$ is always rounded **outwards**.
The code rescales both endpoints by the grid unit $D=10^{35}$.
The reciprocal of a positive integer endpoint $y$ in this scale
uses $\lfloor D^2/y\rfloor$ and $1+\lfloor(D^2-1)/y\rfloor$.
The closed interval for the square root has width $1/D$.

## Forcing and stopping

Only adjacent splits $d,d+1$ need analysis, by the nonadjacent
cuts in [the graph proof](interpolation.md). For child $d$ search
for a **minimum** fractional tail, for child $d+1$ a **maximum**.
Fix the first digit. The search for the minimum prefers larger
digits at odd positions and smaller digits at even positions.
Reverse those preferences for the maximum.

On each child take the first surviving necessary-test word $A$
of length 24 in that order. If none exists the child is impossible.
Find any sufficient-test word $B'$ on the child, followed by
$2^\infty$. The search prefers a word of length 17 to 24, but
even a shorter one works. Every actual tail is constrained by $A$
on the preferred side and by $B'2^\infty$ on the other. For
example, on child $d$ a strictly larger actual fractional value
than the bridge gives an immediate cut between the two children.
The bound from $A$ is in **prefix order**, so does not require
an actual infinite continuation of $A$. Hence the two words'
common prefix through at most 24 letters is forced on that child.
With no sufficient word, or if a search goes past the visit budget,
use just the known first letter. Budget exhaustion never excludes
a continuation.

Use these forced prefixes also at later splits. For each horizon
$L$ in the code, the following returns an upper bound for the
total relative $\ell^\sigma$ cost of a stopping list, with
$\ell_w=Q_w^{-2}$. Start after a common prefix of length at
least 13, so even before its last 11 digits the ratio of the last
two continuants is in $J_x$. Thus the ratio after that prefix is
in $R$ obtained from $p$. The cost $c(w)$ of stopping at a nonempty
extension $w$ is bounded above by starting at the lower endpoint of
$R$, applying $(A,B)\mapsto(B,A+kB)$ to $(r_-,1)$, and raising
the resulting $B$ to $-2\sigma$. Round up in units of $10^{-10}$.
Two integer power comparisons check the answer, independently
of the initial estimate.

* If $pw$ fails the necessary test the cost is zero. When
  $|w|\ge L$, use $c(w)$.
* Otherwise bound further advancement by the maximum over all
  possible ways a tree can continue. Include every single digit
  as a singleton successor. For each adjacent split with both
  children possible include the **sum** of the two recursive
  bounds after their forced prefixes. Use $pw$ as the known past
  at such a split.
* Take the minimum of this maximum and $c(w)$, since one may stop
  now. At the initial split require the sum for its two children,
  **without** the option of stopping at the empty word.

This proves the cost assertion by finite backward induction.
Different alternatives need not use identical stopping lists.
Their maximum supplies a bound for whichever tree actually arises.
In a step, any extension has length at most $L+24$.
At nodes with only one next digit one can always advance one place.
The threshold bisections cover both closed halves, and past
subdivision prepends every digit. All leaves have a bound strictly
below 1 at their chosen horizon. The
[stopping argument](interpolation.md#2-from-a-tree-estimate-to-an-upper-dimension)
now gives the claimed bounds on both projections of the component.

## From the graph estimates to heights

For the full one-sided projections use [ceiling.py](ceiling.py)
and its [rational checks](ceiling.json).

|Alphabet|Path ceiling|Bans|Strict upper bound for $d$|
|---|---|---|---:|
|1–3|4.116|`131 2313 3132 21323 32312`|.660|
|1–3|4.218|`1312 2131 1313 3131`|.679|
|1–3|4.32|`1313 3131`|.697|
|1–4|4.52173|`14 24 41 42 343 434 334 433 31313`|.705|

For each necessary ban take a lower height from the two fractional
intervals at each position, then the largest lower height. If necessary
append two letters on each side in all possible ways and take the
minimum over these tests. In each case the resulting bound strictly
exceeds the ceiling. The data include these lower bounds.

For clarity, the pressure test generalizes the
[27 December convex interpolation check](../../theory/verified/2026-12-27-pressure-support/proof.md).
At each state of the proper-prefix automaton let $f_n(r)$ be the total
weight at exponent $s$ of the allowed extensions of length $n$, with
initial continuant ratio $r$. Each weight is the $-2s$ power of a
positive affine function on $[0,1]$, hence $f_n$ is convex. For
a letter $k$, multiply by $(k+r)^{-2s}$ and continue at $F_k(r)$
in the destination state. On 49 equally spaced grid points compute
an upper operator $A$ using linear interpolation at each new ratio
and upward rounded factors. Convexity bounds the true next grid
vector by $A$ of the previous one. Start at 1, iterate the rounded
operator 28 times and call the resulting vector $w$. The check
$Aw\le\rho w$, $\rho<1$, uses an additional integer rounding up
of the summands. Use homogeneity of the operator **before**
that additional rounding, with the same upper factors. Positivity
of $w$ and induction give $f_n\le C\rho^n$ at all grid points,
then everywhere by convexity. This gives the claimed strict bounds
by [the dimension criterion](support.md#1-dimension-facts).

At a height in $I\setminus S$, choose an outer graph with threshold
sufficiently close above that height as in [the proof of the
exception estimates](support.md#4-the-exceptional-height-sets).
One arm of a Markov representative must end in a nonprincipal
component. Both arms of a Lagrange centered limit do, and any
generating irrational eventually follows such a component. This
gives the first row of results with $.785=.705+.08$.
For the second, all of $[C,4.52]$ belongs to $S$ by the interval
proof and the original dichotomy. For the rest use

* on $[4.1,4.116)$ the simple-cycle argument and .660,
* on $[4.116,4.217]$ the bounds .679 and .06,
* on $(4.217,C)$ the simple-cycle argument and .697.

In the middle case there is room to take the outer ceiling below
4.218 even at the right endpoint. The largest sum is $.739$.
The packing bounds follow using countable stability as before.

## Replay and limits

On Python 3.12.2 at the repository root, use

```sh
set -eo pipefail
m=research/2026-12-28-components
python3 -BS "$m/ceiling.py" | diff -u "$m/ceiling.json" -
python3 -BS "$m/prune.py" | diff -u "$m/prune.json" -
```

The exact local replay of the pressure check passed. The seven
[branch results](prune.json) matched the logged preliminary integer
runs, including all 8,312 leaves, 86,352,369 search visits and
1,953,524 successful comparisons with bridges. Largest cost bound
$9999962915/10^{10}$. The final combined run took about 243 CPU
seconds on one core. These computations use the same algorithm.
The first sweep tested exponent .08 and horizon 7, giving 1,057
leaves. On the two ternary ranges exponent .07 with horizon 9
then .06 with horizon 10 succeeded. The four-letter row keeps .08.
No assertion that any of these choices is optimal.

Exploratory floating point searches tried extrema with 96 digits
and a cap of 8,000 visits on 58 heights starting at 4.103 with
step .0022. The contexts were the full ternary hull or the points
.41, .77 and .27. In shorter ranges the first split alone often
lost the estimate at a sharp change of the greedy word. A second
survey with 12 plus 4 letters, at most 9 known past digits, 28
halvings and horizons 5 to 8 was inconclusive for some splits
even at .08. Initial past pruning, longer viability tests and
further splits are all included in the final check. The floating
point decisions are unused. Excluding *all* nonsimple exceptional
components in the middle range and proving strict increase of $d$
remain open.
