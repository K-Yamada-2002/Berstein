# A uniform error bound along the Berstein interval

**Computer-assisted result, 2026-12-13.** Every $t\in[4.1,4.34653]$
is within **strictly less than $10^{-11}$** of a point of
$L_3\cap M_3$ with a strict ternary maximum. Combining this with
the [new exact interval](../2026-12-13-ten-letter/README.md)
and earlier inclusions gives the following statement.

> Every open interval contained in $[4.1,4.52]$ and disjoint from
> $L\cap M$ has length strictly less than $2\cdot10^{-11}$.

Apply the distance bound at its midpoint, using exact membership
above 4.34653. This reduces the [previous global bound](../2026-12-10-finer-target-gap-width/README.md)
by a factor of 100. Berstein's conjecture remains open. No approximate
band is recorded in the interval registry.

Two further results explain the choice of states.

* Near $2+\sqrt5$ we prove that an occurrence of `131` must move
  out with the scale, even in the unrestricted Markov problem.
  All three possible distances occur. [A single moving exception](departures.md)
  gives uniform accuracy on infinitely many ranges.
* At 4.2, using the actual shapes jointly with the derivative
  ratio, even allowing both choices of endpoint for each child pair,
  [cannot close one particular equal-grid family](pointwise.md).
  This does not rule out other families or a neighborhood of 4.2.

## Reproduction

From the repository root with Python 3.10+ and assertions, `patch`
and a C++17 compiler supporting signed 128-bit integers, use a
little-endian host. The order below separates the four computations.

```sh
here=research/2026-12-13-shared-shapes
python3 -B "$here/verify.py" | diff -u "$here/verification.json" -
python3 -B "$here/join.py" | diff -u "$here/join.json" -
python3 -B "$here/departures.py" | diff -u "$here/departures.json" -
python3 -B "$here/scaled.py" | diff -u "$here/scaled.json" -
python3 -B "$here/pointwise.py" | diff -u "$here/pointwise.json" -
```

[Absolute bound](verify.py) · [Output](verification.json) ·
[Fixed entry menus](entries.json) · [Rational join](join.py) ·
[Earlier records used](join.json) · [Experiments and limits](experiments.md).

The join uses the separately verified ten-letter result and the
23 earlier ledger records in the output. In particular the
[double-2 argument](../2026-11-22-twofour/LAGRANGE.md) establishes
the Lagrange inclusion for the length-four grafts and their bridge.
The uppermost record keeps its [upstream provenance](../../docs/research-guide.md).
The join checks the overlap of the stated intervals. It relies on
those proofs without replaying all their computations. None of the
new checks is a Lean formalization.

## Moving a forbidden word into the entry

Let $f_i(z)=1/(i+z)$, $F_w=f_{w_1}\circ\cdots\circ f_{w_m}$,
and $J=[5/19,19/24]$. This interval is invariant under
$f_1,f_2,f_3$ and contains every infinite ternary fractional tail.
A 3 marks the center. Read two finite stems outwards. Allow any
words inside them and forbid every **new** completion of a ban
on an arm after its stem. Use the following two languages.

| Target range | Bans | Window radius | Ordinary upper bound |
|---|---|---:|---:|
| $[4.1,4.217]$ | `131,2132,2312,2313,3132` | 2 | $139957/34155$ |
| $[4.217,4.34653]$ | `131` | 3 | $165907/39346$ |

An ordinary window contains no ban. The driver enumerates both
sides of the stated length with the residual tails in $J$. Each
upper bound is strictly below the lowest target minus $10^{-11}$.
Digits at most 2 satisfy the same bound. Both languages are closed
under reversal.

For an arm of length $m\ge2$, a window centered at $m+1$ or
further can reach at most the last two known digits in the first
language or the last three in the second. Check these short suffixes.
For $m=2$ in the second language the third digit inward is the
mark itself, which cannot start `131`. Every later ban in a window
would have been newly completed. For each 3 **in** a stem enumerate
all legal completions out to the window radius. Enough of the
opposite arm is already known. If any such window can be exceptional,
use the following comparison.

### Comparing heights with the same tails

The [Schecker transition test](../../upstream/Schecker/doc/schecker.tex)
compares neighboring conditions before taking separate extrema.
Here the dependence to keep is between the marked and rival heights.
With the rival to the right after an intervening word $w$, write
$x$ for the left tail at the mark, $t$ for the tail beyond the
rival digit 3 and $u=1/(3+t)$. Put

$$
 F_w(z)=\frac{az+b}{cz+d},\qquad L_0=3+x.
$$

Every digit matrix is symmetric, so reversing $w$ transposes
its matrix. The two heights satisfy

$$
 Q=L_0+\frac{au+b}{cu+d},\qquad
 Q'=3+t+\frac{a+cL_0}{b+dL_0},\qquad
 (Q-Q')(b+dL_0)=Q\{b-c+d(x-t)\}.
$$

Thus $Q'<Q$ holds precisely when $t-x<(b-c)/d$. Take just the
outward upper bound on $t$ and lower bound on $x$ from the stems.
For a left rival exchange arms. [The driver](verify.py) checks the
positive rational margin and also tests the identity at all four
corners. It needs no fixed ceiling below the start of an entire
projection window for these positions. The 38 margins, with signed
positions in their respective entries, appear in the output.

For example `1113113 / 112211` supplies a missing projection near
4.22702851. For the 3 at position $-4$, $w=111$ has $b=c$.
The test is just $\max F_{113}(J)<\min F_{112211}(J)$.
The entry permits this `131` once and returns to the ordinary
one-ban states. No claim of optimality for the menu is needed.

## Finite precision

Use the [moving knots and induction on precision](../2026-12-13-moving-bands/README.md)
with the two new graphs. The graph remembers the longest suffix
that is a proper prefix of a ban, parity and the last two digits.
A stem containing a ban still has this suffix. To append a digit,
any newly completed ban must extend one of these suffixes. This
explains why entry after an exception is valid. The driver checks
the live suffixes and the exact shape enclosures.

Let $D_i,D_j$ be the absolute derivatives of the two prefix maps at
their minimizing tails. For side parity $p_i$ put $w_i=2+p_i$.
The ratio $D_j/D_i$ has 310 reciprocal log bins with pitch $509/500$.
The $m$-th knot of the sum uses the fraction
$(16m+(2p_i-1)\min(m,64-m))/1024$ of the width on side $i$
and the analogous fraction on side $j$. A level-$h$ atom asserts
that **every** target between consecutive knots has distance at most

$$
 \sqrt{2^{-h}w_iw_jD_iD_j}
$$

from a sum of allowed infinite tails. The [initial gap estimates](../2026-12-13-moving-bands/common.h)
use the convex hulls and six rounds of digit gaps. A move with
derivative factors $X,Y$ may reduce the required child level by
$b\ge1$ if
$2^b X_+Y_+w_{i'}w_{j'}\le w_iw_j$.
Use level zero if the reduction is larger than $h$. The [checker](../2026-12-13-moving-bands/check.cpp)
verifies nesting and every highest claim above the initial estimate
by integer chain comparisons. Each positive dependency descends
strictly in level. This induction gives a finite tolerance.

| Language | Side states | Offered pairs | Checked claims | Split claims | Failures |
|---|---:|---:|---:|---:|---:|
| Five bans | 24 | 14,783 | 4,975,165 | 217,522 | 0 |
| One ban | 18 | 10,247 | 2,943,586 | 163,920 | 0 |

## Projecting at physical entries

The [projector](cover.cpp) starts with the fixed ordinary entries
and adds the next group of exceptional stems when the current
frontier cannot advance. After a stem it follows only legal digit
transitions. For each actual prefix with matrix rows $(a,b),(c,d)$
it tests the shape $c/d$ at least one dyadic unit inside the printed box.
The input audit checks that each printed endpoint is outward by
less than one dyadic unit. The shape comparison uses the rational
$c/d$ directly. The inward test therefore puts the shape in the
audited rational box.

At the minimizing tail $\xi$ put $E=c\xi+d$. The code encloses
$1024E$ by integers, takes an integer lower bound $e$ on $E$,
and uses the **square** of the corresponding left-to-right
denominator ratio to locate all necessary child bins. Take the
intersection of the masks of all such bins. For a requested error
$1/B$, $B=10^{11}$, take the smallest level with

$$
 B\sqrt{2^{-h}w_iw_j}\le e_i e_j .
$$

The square root is rounded up. In fact $e_i<E_i$ since $c>0$
and the infinite extremal tail is irrational. Thus the error is
strictly smaller than $1/B$. Each run projects with its lower end
rounded up and upper end rounded down. Consecutive advances cover
every point between the outward-rounded window ends.

| Range | Entries used | Projected bands |
|---|---:|---:|
| $[4.1,4.14]$ | 5 | 2,684,360 |
| $[4.14,4.18]$ | 12 | 2,753,271 |
| $[4.18,4.217]$ | 4 | 2,404,897 |
| $[4.217,4.34653]$ | 30 | 587,417 |

## Infinite realization

For each target the finite-level statement supplies two infinite
continuations giving a value within the stated tolerance. The
ordinary bound and the strict comparisons show that no other
position attains this value. This proves membership in $M_3$.

Use increasingly long centered blocks of this same word. Cut well
past the stems, pad the two exposed suffix states and separate
successive blocks by a long run of twos. The driver checks every
pad pair, 121 in the first graph and 9 in the second, with a
separator of maximum ban length. Longer runs are valid since no
ban consists solely of twos. Reversal preserves legality. A limit
at bounded distance from a mark is a shift of the original word.
All other limits are legal unmarked words with the ordinary bound.
The heights at the marks converge to the chosen value, so it also
belongs to $L_3$.
