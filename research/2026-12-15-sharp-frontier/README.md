# Sharp endpoint for #86 and a complete classification of single extra bans

On 2026-12-15 we obtain a computer-assisted extension
$$
  [B_0,4.3438983]\subset L_3\cap M_3,\qquad
  B_0=\frac{642178711921760-739606324\sqrt{10}}{147834350449265}.
$$
The inward decimal is **4.343891464532065090**, improving the
[previous reach](../2026-12-14-left-guard-branches/README.md) by
0.000000002063934910. With the overlapping earlier intervals this gives
$[4.343891464532065090,4.52]\subset L\cap M$. Sharpness refers to the
ordinary background of #86. The verified ledger entries alone reach
4.51125527. The last stretch uses the [separately recorded upstream
interval](../2026-11-22-connected/README.md) from 4.51104888 to 4.52.
The component endpoint and Berstein's
conjecture remain open.

Separately, [the classification](#one-additional-reversal-pair) answers
the [4.34388 question](../2026-12-13-selective-pair/experiments.md#incomplete-searches)
about **ordinary heights**. It covers additional words of arbitrary
length. Only the first result above extends the interval.

## Interval proof

We use [#86's fixed proof](../2026-12-14-left-guard-branches/verify.py)
at Berstein commit `baabe42bd069c4835e0216c13e7f7c6859da7d34`.
The bans are the 17 in [base](cuts.json) together with `2213111213`
and `3121113122`. They apply separately to the outward arms. Write
$[w]$ for the fractional continued fraction with digits $w$, and
$F_w$ for the composition of $x\mapsto 1/(d+x)$ in digit order.

**Entry.** Keep the mark 3 and entry `11132 / 122112`, geometry
5344, derivative ratio bin $-42$ for pitch $509/500$, atom 13 of 64
(counting from zero). The [old exact entry](../2026-12-14-left-guard-branches/verification.json)
already binds the shapes and ratio, and puts 4.3438983 inside this
adopted atom. The [fixed verifier](../2026-12-12-adaptive-bins/verify.cpp)
requires equal knots $i/64$. If $l,h$ are the extrema of the central
height on this root cylinder, its atom starts at $(51l+13h)/64$.
Bound $l$ from above by appending `1311 / 3132` and then infinite
twos. Bound $h$ from above using all legal four-digit extensions on
each side. With free tail in $[1/4,4/5]$ this gives

$$
 (51l+13h)/64\le 146178813510221/33651593449920
 <4.343891464532065089<B_0<4.343891464532065090.
$$

**Noncentral guard.** The attaining ordinary configuration has a 3
between the two outward arms
$$
 U=11111113121113123313\,\overline{2313},\qquad
 V=121113123313\,\overline{2313}.
$$
The positive fixed point of $F_{2313}$ is $(-5+2\sqrt{10})/3$.
Prepending the stems gives $3+[U]+[V]=B_0$. The two decimal
inequalities follow by squaring positive quantities.

Use the [periodic guard](../2026-12-12-period12/selective.py) with
radius nine. The tail box above is invariant, and the three first-digit
boxes are disjoint in reverse order. Digits below 3 give height at most
3.6. Discard a window if its free-tail upper bound is below the lower
decimal. The only ordinary survivors are `111111131 / 121113123`
and its swap. At offsets $1\le |j|\le9$ from the mark no window
survives, even when only bans wholly inside one arm are enforced.

Nine digits remember every possible crossing ban. From either surviving
prefix the displayed continuation is legal and always chooses the
least legal digit after an even number of digits, the greatest after
an odd number. The checker tests through nine digits beyond each
stem plus one full even period. Both memory and parity then repeat.
The sampled join checks legality across the central 3 as well.
This proves the ordinary maximum by first difference. For a more
distant rival the inward arm must differ before reaching the mark,
since neither `23111` nor `211221` occurs in $U$ or $V$. The samples
contain all factors of these lengths. Reversal preserves legality, so
the same first-difference bound applies. This covers every rival.

**Infinite realization.** The 158,445,613 adopted rows of #86
cover their whole atoms, independently of the guard threshold.
For each target between $B_0$ and the upper endpoint, repeatedly
choose a covering successor. Each step adds at least one digit.
The derivative ratio stays in a compact positive interval. If one
arm stopped, the derivative on the other would tend uniformly to
zero, contradicting this bound. Thus both cylinders shrink to points
and the central height equals the target. All rivals are bounded by
$B_0$, including at equality. This proves the Markov inclusion.

For the Lagrange inclusion use the same 5,776 checked joins of live
suffixes and pads. The suffix `21213111` has no legal next digit.
Pad both ends of increasing centered blocks and separate them by
increasing runs of twos of length at least ten. Longer runs introduce
no ban. Subsequences at bounded distance from a mark have limit words
given by shifts of the constructed word. Limits far from marks are
ordinary legal words and have heights at most $B_0$. The heights at
successive marks converge to the target, proving the limsup assertion.

## One additional reversal pair

Start again with the 17 bans of [the selective pair](../2026-12-13-selective-pair/README.md).
For a nonempty ternary word $w$, also forbid $w$ and its reversal.
Let $H(w)$ be the maximum local height over all ordinary bi-infinite
words of this language. Identify a word with its reversal, including
palindromes. The following are **if and only if** tests. For each row
the criterion holds exactly when $w$ or its reversal occurs as a
contiguous factor of the displayed word. Each row's word therefore
leaves the largest language by inclusion for its criterion.

| Criterion | Word | Classes | Maximum for this word, rounded down to 18 decimals |
|---|---|---:|---:|
| $H(w)\le4.343891466596$ | `1111113121113122` | 96 | 4.343891464532065089 |
| $H(w)<B_0$ | `111111312111312` | 81 | 4.343890508839984502 |
| $H(w)<B_1$ | `1111312111312` | 61 | 4.343880128404866546 |
| $H(w)<B_2$ | `11312111312` | 45 | 4.343866345795115851 |

Here $B_i$ is the exact maximum in row $i$ starting at zero.
[The three new pairs of coefficients](cuts.json) give $B_i=x+y\sqrt{10}$
for $1\le i\le3$. In particular $B_3<4.34388<B_2$, so the last
row also characterizes $H(w)\le4.34388$. At 4.2 the only classes
with $H(w)\le4.2$ are `1`, `3`, `13`. Each rules out the
`11132` entry arm. This restriction concerns the fixed base with
one extra pair and this particular entry.

**Why arbitrary lengths are covered.** Use the following ordinary
witnesses centered on 3. Repeat the final column forever on both sides.

| Left outward stem | Right outward stem | Tail digit |
|---|---|---|
| `1111111312` | `1211131223` | 2 |
| `1111111312` | `1211131223` | 3 |
| `111213111111` | `12231323132` | 2 |
| `1111111312` | `1211131222` | 2 |

Each is legal for the base. Even the free-tail lower bounds exceed
4.343891466596. Thus a qualifying cut must occur up to reversal in
all four witnesses. They share no length-22 factor up to reversal.
Any longer common word would give such a factor. Intersecting the
factor sets at lengths 1 through 21 gives precisely the 96 classes
of the first row. For each successive strict comparison add the
previous row's extremal witness, beginning with $U,V$ above. This
gives exactly the three smaller factor sets. The repeated samples
cover all phases and every factor through length 22. Sufficiency
follows since forbidding a factor eliminates the whole word, and
each row's word achieves the indicated bound.

**Computing all the maxima.** [maxima.py](maxima.py) finds exactly
**17 distinct values** in these 96 cases. The [complete list](maxima.json)
gives each exact value as a digit plus the fractional values of two
arms, each encoded by a stem and repeating block. It removes redundant
bans and repeatedly discards suffix states with no remaining successor.
A surviving state has an infinite continuation by following live edges.
For each central digit branch on both sides, pruning by rational upper
bounds. At radius one less than the longest remaining ban, no future
digit can complete a ban through the center. The two arms then maximize
independently by choosing the preferred live next digit, as in the
guard proof. Repeating the suffix and parity determines a periodic tail.
The search bounds each such pair with 70 digits. It discards a branch
only below an attained lower bound. All surviving contenders at the
maximum must have identical periodic descriptions up to arm exchange.
Distinct reported values have disjoint rational brackets. Thus no
floating-point tie or unbounded search is used.

## Entry tests for the next three languages

[cuts.py](cuts.py) separately verifies sharpness for the three new
words, with the same mark and root as #86. Windows at the indicated
radius all reduce to a single pair up to exchange after retaining the
longest-ban length minus one on each side. The same periodic and
reversed-entry checks apply, and every near window is excluded.
Each extremal arm ends in repeating `2313`.

| Word | Radius | Side labels | Geometry | Atoms in bin −42 | Padded joins |
|---|---:|---:|---:|---|---:|
| `111111312111312` | 16 | 157 | 7879 | 13 | 6,561 |
| `1111312111312` | 13 | 143 | 5739 | 12–13 | 5,329 |
| `11312111312` | 10 | 143 | 6303 | 11–13 | 5,329 |

For these tests we shorten the grammar. Two proper prefixes of bans
have no legal next digit. Forbid both prefixes and their reversals,
then drop redundant longer bans. The prefixes cannot occur on an
infinite arm. Their reversals require a missing predecessor and hence
could occur only at the start of an arm, where the entry excludes
them. The ordinary languages and infinite arms at this entry are
therefore unchanged. [The receipt](cuts.json) includes the reduced lists.
The program checks all joins of live contexts with pads of length at
most four and a separator of twos as long as the longest ban.

The entry tests use two remembered digits, 12 shape refinements, the
same shape seeds as [#86's generator](../2026-11-29-evening-palindrome/src/generate-selective.py)
and 64 target atoms. They check the actual shapes, ten greedy digits
at each extremum with a legal completion, and the derivative ratio
at the two minima. The indicated atoms span $[B_i,4.3438983]$ as
intervals of the root hull. **Closure is UNKNOWN for all three.**
The next question is whether geometry 6303, atoms 11–13 can be
included in a closed successor table. Neither the old mask nor
the guard and entry checks alone establish this.

## Reproduction and scope

Base `9371d9efe35e464c959dea708b610be62da0c6a7`, read-only upstream
`3d149dc34f94e67fee0bd2a9a51642a9ba8fd537`. From the root, with
Python 3.12 and assertions enabled, the following checks completed.

```sh
d=research/2026-12-15-sharp-frontier
python3 -B "$d/verify.py" | diff -u "$d/verification.json" -
python3 -B "$d/cuts.py" | diff -u "$d/cuts.json" -
python3 -B "$d/maxima.py" | diff -u "$d/maxima.json" -
python3 -B "$d/ledger.py"
```

The first check imports #86's verified closure, geometry and padding
as a prior result. It pins the exact report, decompresses and hashes
the mask, checks the entry bit, and proves the changed inequalities.
The full old table was not recomputed in this run. For an optional
full replay with Node and C++17 use `python3 -B "$d/verify.py" --full`.
No new table search or Lean formalization was performed.
