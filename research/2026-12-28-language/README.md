# Describing the height sublevel at 4.1 by a context-free grammar

28 December 2026 JST. Base `b2b87a417ff6d6dd72b8eaeae9ae219cec717535`,
upstream `3d149dc34f94e67fee0bd2a9a51642a9ba8fd537` unchanged.
This is a result about **all** finite factors at a level. There is
no requirement to present all of them in an interval proof.

For a bilateral positive integer word let
$h_i=a_i+[0;a_{i-1},\ldots]+[0;a_{i+1},\ldots]$ and let
$X_t$ be the subshift on which every $h_i\le t$. Use
$\mathcal L(X)$ for its language of finite factors. At $q=41/10$
and all nearby levels the alphabet is ternary. A letter at least 5
is impossible, and on four digits a 4 has height at least 4.4.

## Theorem

For positive $\epsilon$ small let $g(\epsilon)$ be the minimum
size of any context-free grammar generating a language $\mathcal A$
with
$$
 \mathcal L(X_{q-\epsilon})\ \subseteq\ \mathcal A\
 \subseteq\ \mathcal L(X_{q+\epsilon}).
$$
Count rules with at most two symbols on the right, allowing unary
rules, empty words, ambiguity and nondeterminism. Equivalently up
to constant factors one can count the total symbols on both sides
of unrestricted context-free productions, by binarization.
Let $D$ be the fractional left arms of all words in $X_q$ with
$h_0=q$ and write $\delta=\dim_H D$. Then
$$
 \boxed{g(\epsilon)\asymp\epsilon^{-\delta}},
 \qquad 0.24449384479379<\delta<0.24449384479380.
$$
The same order holds if $\mathcal A$ must itself be the language
of a shift of finite type, or if either side of the approximation
is required at $q$ itself, or with both of these modifications.
In particular **$\mathcal L(X_{4.1})$ is not context-free**.
The lower bound also holds if the inner language is replaced
by finite factors of words with supremum *strictly* below
$q-\epsilon$. In particular even the language from strict
sublevel $H<q$ is not context-free.

In [the earlier size theorem](../2026-12-20-fiber/size.md) the minimum
number of vertices of a finite graph with one digit per edge was
$\asymp\epsilon^{-\delta}\log(1/\epsilon)$. Here the logarithmic
factor disappears. The grammar upper bound reuses the spellings
of long words across different transitions. For the lower bound
there is no assumption of a finite presentation by digit edges.
The exponent comes from the **marked equality arms**, as in
[the pressure increment theorem](../../theory/verified/sharp-pressure-410.md).
It is different from the dimension of all arms at the sublevel.

* [Upper bound by matching overlaps at neighboring high positions](upper.md)
* [Lower bound by interchanging subtrees at two marked positions](lower.md)
* [A shorter proof of non-context-freeness with just two 3s](short.md)

There is no conclusion here about an open interval around 4.1.
A finite table for a suitable subset of the witnesses is consistent
with these obstructions. A further question is which other rational
levels allow sharp bounds at the exact fiber dimension.

## Inputs

The two proofs below use the [4.1 fiber calculation](../2026-12-20-fiber/README.md)
and the [two-marker construction](../2026-12-20-fiber/size.md).
The following two comparisons at the base above both passed with
Python 3.12.2.

```sh
set -eo pipefail
d=research/2026-12-20-fiber
python3 -BS "$d/check.py" | diff -u "$d/check.json" -
python3 -BS "$d/size.py" | diff -u "$d/size.json" -
```

They give the dimension brackets, prefix counts, uniform height
margin, finite deviation checks, reversal law, synchronizing words
and the terminal gap used here. The new grammar arguments are
analytical and are given in full. There is no claim of priority.

## Other rational levels

The [two-orientation construction](dual.md) gives a uniform lower
bound $g_t(\epsilon)\gtrsim\epsilon^{-1/50}$ for all 11,508 rationals
$t$ in $[4.1,4.52]$ of denominator at most 300. It uses a separate
exact verification. Both commands passed at the same base as above.

```sh
set -eo pipefail
sh theory/verified/2026-12-27-rational-extension/replay.sh
d=research/2026-12-28-language
python3 -BS "$d/dual.py" | diff -u "$d/dual.json" -
```

The second command reconstructs both orientations from data. It
checked 925,900 stem sites and 79,927 exit contexts. The smallest
certified uniform noncentral margin is $19/12900$. This is not an
argument at all real levels. It is also still open here whether
the exact exponents at the other rational levels are given by
their full marked projections.

### Discovery notes

These exploratory searches were run locally in `work/language`.
Their outputs are not needed for the proof. First `seam.py`
looked for palindromic inner blocks among the original paired
returns and short products (1,611 hits). At the residual
$(-7,9;8,4)$, `pal.py` and `pl.py` examined palindromic inner
words on two digits through length 28 and with the five bans on
three digits through 22. Only powers of `12221` appeared in
the new candidates. Neither short search excludes other choices.

We switched to an inverse transpose match. Write $H=M_u^{-1}T M_v$.
If $H=(M_r^{-1} T M_s)^{-t}$ projectively, then
$e=u\widetilde r,f=v\widetilde s$ work in the first data format.
`raw.py` took the initial rows in the order used by the replay.
`meet.cpp` (GCC 14.2, `-O3 -std=c++20`) searched residuals in
both roles starting after six copies of pair 0, checked the suffix
at the join, used the invariant hull $[5/19,19/24]$ and pruned
coefficients larger in absolute value than nine times the
denominator $n$ of the level. It preferred the smaller denominator
side and in mode 1 also tried both in $n\le|c+2d|\le4n$.
Successive passes on the remaining rows used these parameters.

| command | rows | additional hits | states popped |
|---|---:|---:|---:|
| `meet 270 1 1` | 11508 | 3810 | 2463992 |
| `meet 2100 0 1` | 7698 | 7622 | 4072516 |
| `meet 25000 0 2` | 76 | 74 | 183303 |
| `meet 16000 2 2` | 2 | 0 | 894 |

Relaxing to the single ban at `30000 0 2` gave no hit either.
For the last two rows, a breadth-first search in the scratch
`dual.py` started directly at the reflection, allowing one digit
on either arm, the single ban, coefficient bound $6n$ and at most
12,000 states. This provided both missing stems. Failed searches
have no mathematical interpretation. In the replay we use
the maximum ban length as an upper bound (the five bans have
length at most four).
