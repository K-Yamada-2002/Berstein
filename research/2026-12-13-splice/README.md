# A finite-word formulation of Berstein's question

Write $H_i$ for the Perron height at position $i$, $m=\sup_i H_i$,
and $X_t=\{z:m(z)\le t\}$. Let

$$
 B=4.343896680136368212,\qquad J_0=[4.1,B].
$$

On this range we can use the ternary alphabet. Even at a slightly
larger threshold a 4 forces height at least $4+2/5$, and digits
above 4 are impossible. A **splice** takes two bi-infinite words
agreeing on a common block, keeps the left part of one and the
right part of the other, and retains that block once.

**Exact criterion.** Given the [coverage from $B$ to 4.52](../2026-12-13-selective-pair/README.md),
the following are equivalent.

1. $[4.1,4.52]\subset M$.
2. For every $t\in J_0$, $X_t$ cannot be described by a finite
   list of forbidden digit words.
3. For every $t\in J_0$ and every $k\ge1$, two words in $X_t$
   agree on a block of length at least $k$ and have a splice
   outside $X_t$.

**Verified finite stage.** For every real $t\in J_0$, statement 3
holds for $k=23$ and hence every smaller $k$. In fact for
$\delta=2^{-80}$ we get two words in $X_{t-\delta}$ whose
splice has marked height strictly greater than $t+\delta$.
Consequently no shift $Y$ defined by bans of length at most
**24** can satisfy
$$
 X_{t-\delta}\subseteq Y\subseteq X_{t+\delta}.
$$
This holds for arbitrary lists, without prespecifying the bans.
It does not restrict how small a language can be used as a
sufficient construction of spectral values. It leaves all larger
lengths to be decided. The criterion is for $M$.

[Python input and guards](run.py) · [Integer comparisons](splice.cpp) ·
[Replay report](verification.json) · [Experiments](experiments.md) ·
[Examples requiring infinitely many states](nonregular.md).

## Why the criterion is exact

There is a gap $(t,t+\eta)$ in $M$ for some $\eta>0$ if and
only if $X_t$ is a shift of finite type. Indeed shrink $\eta$
so $t+\eta<4.4$. Choose a fixed radius such that two ternary
words agreeing on the centered window have heights differing by
less than $\eta/2$ there. Forbid windows on which the minimum
central height exceeds $t$. If $m>t$, then $m\ge t+\eta$ so some
position exceeds $t+\eta/2$ and its window is forbidden. The
converse follows from compactness. Each forbidden cylinder is
compact and disjoint from $X_t$. Since $m$ is lower semicontinuous
as the supremum of continuous functions, it has a minimum strictly
above $t$ on each such cylinder. Take the smallest such excess
over the finite list and also bound it by $4.4-t$. No value
immediately above $t$ is possible.

The Markov spectrum here is closed. For convergent heights
below 4.4 take ternary words shifted to positions approaching their
suprema. A subsequential limit attains the limiting height and
all its positions have height at most that limit. Thus the absence
of right gaps throughout $J_0$ implies inclusion, including 4.1.
Conversely inclusion through 4.52 gives right accumulation even
at $B$.

If the common block has length $k$, every factor of length $k+1$
of the splice occurs in one of the two originals. Conversely
suppose a shift is closed under all such splices. Any word whose
length-$(k+1)$ factors occur in the shift has every finite segment
in the language. To extend by one digit, align an occurrence of
the next $(k+1)$-block on the common $k$ digits and splice.
Closedness gives the entire word. Thus forbidding just the absent
$(k+1)$-blocks defines the shift. This proves 2 equivalent to 3.

## A finite comparison at each radius

There is also a way to look for a counterexample without fixing
its location in advance. For a positive integer $n$ use all
ternary centered words of radius $n$. Compute a rational lower
bound $l(w)$ for the central height by mapping $[0,1]$ through
the two known prefixes and adding the lower endpoints to the
middle digit. Allow exactly the words with $l(w)\le t$ to form
a shift $Y_n(t)$. This contains $X_t$. Then

$$
 [4.1,4.52]\subset M
 \quad\Longleftrightarrow\quad
 \max_{Y_n(t)} m>t\quad\text{for every }n\ge1,\ t\in J_0.
$$

If a maximum is at most $t$, then $Y_n(t)=X_t$. Conversely
the uniform error of the lower bounds tends to zero by continuant
growth, so a right gap gives that equality at some finite $n$.
The splice theorem excludes a failure through $2n+1\le24$.

For each $n$ the rational cuts partition $J_0$ into finitely
many cells, with a cut included on its right. On a cell $[u,v)$
the maximum needs only to be at least $v$. On a final cell
containing $B$ it must exceed $B$. Compute it on the graph
with length-$2n$ overlaps, retaining edges with bi-infinite
extensions. Fix a central edge. The two missing tails can be
chosen independently on its incoming and outgoing sides.
After each known prefix take the smallest or largest available
next digit according to parity and the desired extremum.
The overlap states and parity repeat, giving eventually periodic
extrema. Maximizing over the finitely many central edges is
therefore an exact comparison of algebraic numbers.
In particular a left endpoint of an actual right gap in $J_0$
belonging to $M$ must be a sum of an integer and two eventually
periodic tails, of degree at most four. These tests do not give
a uniform stopping radius for a positive answer.

## The verified splice

Use the two [ordinary languages and exceptional stems](../2026-12-13-shared-shapes/README.md#moving-a-forbidden-word-into-the-entry).
All arms are read outwards from a marked 3. After a fixed stem
each new digit must complete no ban on that arm. All distinct
entry pairs are used as a menu throughout their respective ranges.

| Range | Bans | Pairs | Ordinary bound | Advances |
|---|---|---:|---:|---:|
| [4.1, 4.217] | `131,2132,2312,2313,3132` | 16 | $139957/34155$ | 2,078,027 |
| [4.217, $B$] | `131` | 30 | $165907/39346$ | 2,022,691 |

The previous `ordinary` and `check_entry` checks run again.
Every 3 outside the stems is bounded by the ordinary estimate.
For the 38 exceptions in the stems the [shared-tail identity](../2026-12-13-shared-shapes/README.md#comparing-heights-with-the-same-tails)
gives a strict bound below the marked height for **all** allowed
extensions. The ordinary estimates lie below the lower threshold
minus $\delta$. Hence for a mixed word it suffices to put its
marked height below $t-\delta$.

Take prefixes of lengths $i,j$ extending a permitted entry with
$i+j\ge22$. At that point choose one legal continuation on each
side giving fractional values $x_0,y_0$. Freeze both. For a
second continuation on each side allow further prefix extensions
and choose values $x_1,y_1$. All four pairings respect the same
entry. The mixed words $(x_1,y_0)$ and $(x_0,y_1)$ agree on a
block of length $i+j+1\ge23$ and their splice gives $(x_1,y_1)$.

Work in units of $2^{-48}$ for $t-3$. Starting at the lower
endpoint rounded down, advance from $f$ to $g>f$ only if

$$
 \overline{x_1}+\overline{y_0}\le f,\qquad
 \overline{x_0}+\overline{y_1}\le f,\qquad
 \underline{x_1}+\underline{y_1}\ge g.
$$

The bars denote upper integer bounds and the underlines lower
ones. Only the update of `best` in `visit` can give progress.
The algorithm reaches the upper endpoint rounded up in both
ranges. Each accepted comparison works on the entire closed
segment from $f$ to $g$, including the joins.

## Continuations and rounding

A state is the longest suffix which is a proper prefix of a ban.
For each state choose two actual continuations by alternating
the digit order, using 42 digits, then the checked pad and
infinitely many twos. The checker needs only legality. Enclose
each chosen continuation by the cylinder of those 42 digits on
$[5/19,19/24]$. The order of the two choices is reversed at
odd prefix length. Appending a digit $k$ changes the prefix
matrix $(a,b;c,d)$ to $(b,a+kb;d,c+kd)$. The denominator is
positive and the determinant sign controls endpoint order.

For $D=2^{48}$ and an input endpoint $u/D$ put
$P=au+bD,\ Q=cu+dD$. The output endpoint $v/D$ is obtained by
directed division of $PD$ by $Q$. For every call the code checks
the rounding in the claimed direction and
$2^{32}|vQ-PD|\ge Q$. Thus each outer bound has slack at least
$2^{-80}$ even before using the widths of the input enclosures.
The sum of two bounds gives at least twice this slack.
With $0\le a,b,c\le d<2^{28}$ we have $P,Q<2^{77}$, so
$PD<2^{125}$ and the rounding remainder shifted by 32 bits is
below $2^{109}$. Signed 128-bit arithmetic suffices.

No search completeness is required. Skipping a branch, limiting
the number of extra digits to ten, or dropping cached descendants
can prevent a successful cover. None of these operations
authorizes an advance. The proof uses no nonzero approximation
error from the previous finite-level table.
