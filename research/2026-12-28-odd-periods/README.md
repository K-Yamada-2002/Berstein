# Sharp isolation scales for two infinite families of periods

28 December 2026 UTC. Base `40bb604eae8413dd22000acd289b07516386ddad`,
pinned upstream `3d149dc34f94e67fee0bd2a9a51642a9ba8fd537` unchanged.
Use the [departure and match conventions](../2026-12-28-departures/README.md)
on positive integer digits. These are results with **prescribed
words**. None of the intervals between the different costs below
are claimed to be gaps of $L$ or $M$.

For a bilateral word write $H$ for its supremum of Perron heights,
$X_t=\{H\le t\}$. For a primitive periodic word of length $n$ and
maximum $b$ let $E$ be the minimum of $H$ for entering that orbit
(agreement forever on the right and a mismatch on the left),
$R$ the minimum for leaving it (agreement forever on the left).
Let $T$ be the trace of the shortest **even** period product,
using the matrices $\left(\begin{smallmatrix}a&1\\1&0\end{smallmatrix}\right)$.
The [general lower bound](../2026-12-28-departures/isolation.md)
for both costs above $b$ is $9/(2000 T^2)$ when both parities
attain $b\in[4.1,4.312]$.

**Both powers are sharp.** For unbounded odd and even periods
in this range we obtain
$$
            E-b\asymp R-b\asymp T^{-2}.
$$
In terms of the primitive trace $\tau$ this is order $\tau^{-4}$
for odd periods and $\tau^{-2}$ for even periods. Also the
coefficients 3 and 2 of the period length in the corresponding
sufficient lengths for isolation cannot be decreased.

## Odd periods

Let $w=31\,2^r$, where $r\ge3$ is odd, and $n=r+2$. Superscripts
on a string indicate repetition. Denote its maximum and costs by
$b_r,E_r,R_r$. Then
$$
  4.1193<b_r<E_r<R_r<b_{r+2}<c,\qquad
  b_r\uparrow c=2+3/\sqrt2=4.1213203435596425732\ldots
$$
Both excesses are of order $(c-b_r)^2$. The [exact formulas](odd.md)
give different limits after division by this square. The first
examples, truncated, are

|$r$|$b_r$|$E_r$|$R_r$|
|---:|---:|---:|---:|
|3|4.119327388238022684|4.119327733552215585|4.119327735022650808|
|5|4.121261635670071662|4.121261635969737009|4.121261635971058471|

For a **finite maximal match** require the two immediately adjacent
digits to differ from the specified phase. At height cap $b_r$
its greatest possible length is **exactly $3n-4$**. More generally,
let $M_m$ be the least $H$ among words with such a match containing
exactly $m$ occurrences of 3. For every $m\ge3$ we give its unique
minimizer with the match aligned. The two subsequences satisfy
$$
 M_4<M_6<\cdots\uparrow R_r,\qquad
 M_3>M_5>\cdots\downarrow R_r .
$$
All $M_m$ here exceed $b_r$. For $b_r\le t<R_r$ the longest
finite maximal match in $X_t$ has length
$$
 (m_*+1)n-4,\qquad
 m_*=\max\big(\{2\}\cup\{m\ge4:m\text{ even},\ M_m\le t\}\big).
$$
One exterior of the minimizer changes with the parity of $m$.
A gap between possible continued-fraction tails decides the
even case. See the [finite match proof](finite.md).

## Even periods

Let $w=31\,2^r13\,2^s$, for any **even** $r,s\ge2$. Here
$n=r+s+4$, $4.1<b<4.1255$ and $E=R$. The
[even period proof](even.md) gives the exact common threshold.
The longest finite maximal match in $X_b$ has length
$$
                       n+\max(s,r-2).
$$
Taking $r=2$ gives $2n-6$. In both families the stated
departures and entries minimize uniquely up to translation.

## Which values are obtained in the spectra

Write $S$ for the support of variation of arm dimension, as in the
[component argument](../2026-12-28-components/refinement.md).
In both families $R$ is the minimum Lagrange constant with unbounded
lengths of finite maximal matches, and belongs to $S\cap L_3\cap M_3$.
For the odd family the same statement holds for $M_m$ with infinitely
many marked finite maximal matches containing $m$ threes for fixed
$m\ge3$. Thus each $R_r$ has this explicit sequence of values of
$S$ on **each** side. Also $c\in S$, and every $b$ above belongs
to the two ternary spectra by periodicity. We obtain $E_r\in M_3$
and leave open its membership in $L$ by an alternative realization.

Indeed the optimal exterior tails in the proofs can be padded
after arbitrarily many copies of their terminal periods. These
paddings have all new sites below 4.082. On the common middle
the changes in height tend uniformly to zero by contraction.
Thus the finite-match minima are limits of maxima with 2 exteriors.
For $R$ one can instead join the optimal left and right departures
after long agreement with the phase. This uses $E\le R$ and
the proof of [the return criterion](../2026-12-28-departures/consequences.md#long-finite-matches),
whose concatenation argument needs only the two padded
approximations. For fixed $m$ use the same construction with the
minimizing matches and their two mismatches kept intact. The lower
bound follows by centering a bilateral limit at such occurrences.
For $c$ one can also use a single `31` with all other digits 2.

## Numerical checks

[constants.py](constants.py) uses rational arithmetic, integer square
roots and the [earlier separator tests](../2026-12-28-crossings/cuts.py).
The [output](constants.txt) also includes seven sample rows. The
proofs for unbounded $r,s,m$ use the formulas and uniform inequalities,
not extrapolation of the rows.

```sh
set -eo pipefail
d=research/2026-12-28-odd-periods
python3 -BS "$d/constants.py" | diff -u "$d/constants.txt" -
```

[Trials and replay](experiments.md). This sharpens the word-specific
[period-eight example](../2026-12-28-odd-lock/README.md) in a different
direction by varying the period as well as the match length. The
full conjecture and the general relation between the two directed
minima and unrestricted spectral gaps remain open.
