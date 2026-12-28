# Periodic maxima, departure and accumulation from below

28 December 2026 UTC. Base `a90ba64b1bbe0b1383c91587605b3a3d4f67d917`.
Upstream `3d149dc34f94e67fee0bd2a9a51642a9ba8fd537` unchanged.
We use the positive integer alphabet. Put
$$
 h_j(u)=u_j+[0;u_{j-1},u_{j-2},\ldots]+[0;u_{j+1},u_{j+2},\ldots],
 \qquad H(u)=\sup_j h_j(u),\qquad X_t=\{u:H(u)\le t\}.
$$
Take $I=[4.1,4.312]$. This includes the part of the conjecture below
the [ten-rule certified interval](../2026-12-28-period-cap/README.md).
Use $S$ for the support of variation of the one-sided dimension of
$X_t$. In this range $S$ is the closure of maxima with eventual
2s on both sides and lies in $L\cap M$, by the
[component argument](../2026-12-28-components/refinement.md).
We make no new interval claim here.

## Two alternatives for a periodic maximum

Let $u=w^{\mathbb Z}$ have least period $n$ and maximum $b\in I$.

1. Suppose the maximum occurs on **both** parities. Then every
   different word containing a match of length $s=2n$ for even $n$,
   or $s=3n$ for odd $n$, has maximum at least
   $$
                      b+9/(2000\,T^2),
   $$
   where $T$ is the trace of the shortest even period product.
   The comparison is with $u$ aligned at the match. This holds for
   **every** $n$. In particular an expansion of Lagrange constant
   $b$ containing infinitely many such matches is eventually periodic.
   See the [three-site inequality](isolation.md). This isolates the
   orbit in a sublevel shift. Other representations of $b$ can avoid
   these matches.
2. For $n\le16$, if all maxima are on **one** parity, one can
   cut the period in either direction, insert at most one digit
   and continue with all 2s, with **every** height strictly below
   $b$ and supremum $b$ on the remaining infinite periodic side.
   One can also bracket arbitrarily many periods between two such
   cuts. The resulting maxima tend to $b$ from below in $S$. Thus
   $b\in S$ and $b$ cannot be the right endpoint of a gap in
   either spectrum. [Construction and rate](descent.md).

The finite classification covers 4,180,416 primitive ternary periods
up to rotation, keeping the two reading directions. A higher digit
cannot occur at these heights. There are 1,535,259 periods with
maximum in $I$, counting words, **not** distinct heights.

|Maximizing indices|Number in $I$|Conclusion|
|---|---:|---|
|One parity|1,136,200|Accumulation from below|
|Both parities|399,059|Isolation with a specified match|

Among the first group 578 have parity maxima differing by at most
$10^{-4}$, extending the [previous gap endpoint test](../2026-12-28-parity/README.md).
Only two oriented periods require an inserted digit for the
one-sided construction, `3222231122231221` and `3322213223122221`.
A 1 suffices in both cases. The
[independent count and cut check](parity.txt) evaluates every
phase for those two periods to exclude an immediate all-2 ending.

## Departure costs, also above the periodic height

A right departure from $w$ agrees with some phase of $w^\mathbb Z$
on a left half-line and then differs. Let $D_+(w)$ denote the
minimum of $H$ for such departures. This minimum exists by fixing
the first mismatch at 0, taking the finitely many phases and using
compactness at any finite trial bound. Let $P_+(w)$ be the infimum
when the new right tail must be eventually 2. Define $D_-,P_-$
using the reversal.

For **every** least period $n\le16$ and $t\in I$,
$$
         D_+(w)\le t\quad\Longleftrightarrow\quad P_+(w)\le t .
         \tag{1}
$$
It is enough to consider primitive ternary periods, since otherwise
the hypothesis on $D_+$ already fails for any period containing a
larger digit. The same equivalence holds on the left. In particular,
whenever $D_\pm(w)$ is in $I$ it equals $P_\pm(w)$. This is equality
of costs. A minimizing tail itself need not be eventually 2, as in
the [asymmetric example of period eight](../2026-12-28-odd-lock/README.md).
The proof tests **all real thresholds** in the range. It covers
periodic heights below 4.1 as well.

[Proof of (1)](departure.md). A useful consequence concerns
$C(w)=\max(D_+(w),D_-(w))$. If $C(w)\in I$ then it is the
**smallest Lagrange constant with unbounded finite maximal matches
of this period**, and $C(w)\in S$. An exact repeat forever does
not count. This also follows for $b\in I$ in the one-parity case,
with $C(w)=b$. [Proof and implications for nonprincipal
components](consequences.md).

## Replay

Use C++17 with signed `__int128` and Python 3.12.2 from the repository
root. The first program must be followed by the finer check on
**all** its deferred words.

```sh
set -eo pipefail
d=research/2026-12-28-departures
w=$(mktemp -d)
for name in check parity; do
  "$CXX" -std=c++17 -O3 -Wall -Wextra "$d/$name.cpp" -o "$w/$name"
done
"$w/check" > "$w/cases.txt"
diff -u "$d/cases.txt" "$w/cases.txt"
python3 -BS "$d/fine.py" < "$w/cases.txt" | diff -u "$d/fine.txt" -
"$w/parity" | diff -u "$d/parity.txt" -
```

The [first run](cases.txt) left 35 words for the
[second precision](fine.txt). All 35 passed. The
[other checker](parity.cpp) independently verifies the parity
classification and strict descent, without testing (1).
See [trial and verification details](experiments.md).
The uniform departure statement for unbounded periods and the
existence or absence of any gaps inside the target are unresolved.
