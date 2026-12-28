# Accumulation points, one fixed arm and local dimensions

28 December 2026 JST. Base `1fd2dc46634592ba420322ee9ff78a64724cd981`.
Upstream `3d149dc34f94e67fee0bd2a9a51642a9ba8fd537` unchanged.
We use the classical spectra with **arbitrary positive digits**.

Write $E'$ for the accumulation points of a set $E$, and $E''=(E')'$.
Use $X_t$ for all bilateral digit words with supremum of the Perron heights
at most $t$, and $d(t)$ for the Hausdorff dimension of the one-sided
continued-fraction projection of $X_t$. Write $S$ for the set of points
where $d$ is nonconstant in every neighborhood. Use the relative range
$I=(4.082,4.52173)$. Define local Hausdorff and packing dimension by
taking the infimum of the corresponding dimensions over open
neighborhoods of the point.

## Results

**On all of $I$**, the following four descriptions of a point $t$
are equivalent.

1. $t\in S$.
2. The local Hausdorff dimension of $L$ at $t$ is 1.
3. The local Hausdorff dimension of $M$ at $t$ is 1.
4. The local packing dimension of $M$ at $t$ is 1.

In case 1 every neighborhood actually contains a dimension-one set of
values obtained from a **fixed finite word with two free binary tails**.
These values lie in both spectra, using at most four digits, and
three suffice on $V$ below. See the
[local dimension proof](local.md#two-free-arms). The characterization
does not show that $S$ has interior near a specified point.

**On the following set $V$** we also have
$$
                   S=L',\qquad M'=M'' .
$$

* Take $(4.082,4.127328)$ and $(4.216371,4.52005]$.
* Add the 14,526 closed intervals in [bands.txt](bands.txt). After
  the first line, which is their number, each pair of integers
  specifies the two endpoints divided by $10^{12}$.

The additional intervals have total length
$0.03691975$ and the longest is $[4.149988,4.151737]$.
Thus
$$
 |V\cap[4.1,4.52]|=0.36787675,\qquad
 \frac{0.36787675}{0.42}=\frac{1471507}{1680000}=0.8758970238\ldots .
$$
The remaining ranges for these identities in the target have total
length $0.05212325$ and maximum length $0.000693625$. These are
**unclassified ranges for the identities**. No length estimate here
represents new membership in either spectrum.

At every $t\in V\cap(M'\setminus S)$ the local Hausdorff and packing
dimensions of both $M$ and $M\setminus L$ equal $d(t)>11/20$.
More precisely, in some neighborhood of $t$, each Markov value has a
centered representation with one arm from a **fixed finite list of
eventually periodic arms**. Every neighborhood contains a
fractional-linear image of a Cantor set of dimension $d(t)$ in
$M\setminus L$. See the [one-arm argument](local.md#one-free-arm).
At the other points of $V\cap M'$ the local dimensions of $L$ and $M$
are 1 by the first result.

For background, [Erazo, Jeffreys and Moreira, Definition 2.8](https://arxiv.org/pdf/2405.20581#page=9)
introduce good intervals. Their [Theorem 2.11](https://arxiv.org/pdf/2405.20581#page=11)
proves, among other conclusions, $M'=M''$ on good intervals and a
local dimension formula on $M'\setminus L$. Their
[list of examples](https://arxiv.org/pdf/2405.20581#page=18)
does not cover the present target. We give a direct proof with a
different quantifier. We work with actual bounded-height paths, and
our separators may approach equality in either order comparison.
We make no claim that all these intervals satisfy Definition 2.8.

## Scope of the numerical part

For the [two outer ranges of separators](../2026-12-28-crossings/separators.md)
and each new band, a split into distinct futures at a common past
always permits an exit to the constant 2 cycle in a suitably fine
outer graph. This applies also to splits **outside recurrent components**.
The [proof with order, endpoints and padding](check.md) gives the
precise statement. At the top end we instead use
$[4.311772865443973885,4.52005]\subset L_3\cap M_3$ from
[the closed cover](../2026-12-28-grouped/README.md).
Every point of that closed interval belongs to $S$ by the first
result, including its endpoints. This overlaps the upper separator
range $4.216371<t<B_1$.

## Replay

A C++17 compiler supporting signed `__int128` suffices.
[check.cpp](check.cpp) reconstructs all cuts, and
[inspect.cpp](inspect.cpp) verifies the emitted subdivisions and
words by its own interval tests. The latter reads no successful
search flags or cached numerical bounds.

```sh
set -eo pipefail
d=research/2026-12-28-bands
w=$(mktemp -d)
for name in check inspect; do
  "$CXX" -std=c++17 -O3 -Wall -Wextra "$d/$name.cpp" -o "$w/$name"
done
"$w/check" < "$d/bands.txt" | diff -u "$d/report.txt" -
"$w/check" --recipes < "$d/bands.txt" | "$w/inspect" "$d/bands.txt" \
  | diff -u "$d/independent.txt" -
```

See [parameters and exploratory trials](experiments.md). The proofs use
the [principal component criterion](../2026-12-28-components/support.md).
Whether one can remove the remaining exceptions in $S=L'$ and
$M'=M''$, and whether $[4.1,4.52]\subset S$, remain open here.
