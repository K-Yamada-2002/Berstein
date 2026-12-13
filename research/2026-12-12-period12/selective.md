# Sharp background bound for the selective table in #67

For the [eleven bans](../2026-12-12-adaptive-selective10/verify.py)
and the three roots of the selective certificate,

$$
 [b_*,4.35373]\subseteq L_3\cap M_3,\qquad
 b_*=\frac{38626-1885\sqrt{10}}{7508}
     =4.35070679416390582834\ldots .
$$

The lower endpoint is the exact maximum in this **unmarked
background language**. The improvement over 4.3507067942 is about
$3.61\cdot10^{-11}$. The true endpoint of the spectral component
is unknown.

Reproduce from the repository root with Python 3.10+, Node.js and a
C++17 compiler supporting 128-bit integers.

```sh
python3 -B research/2026-12-12-period12/selective.py
```

[Replay wrapper](selective.py) · [Finite checks](selective.json) ·
[Shared window enumeration](sharp.py).
This reruns the entire [selective certificate](../2026-12-12-adaptive-selective10/README.md)
unchanged and checks equality with its recorded output. The new part
consists of a lower entrance check and an exact noncentral argument.

## Checking the connection

The selective certificate covers three consecutive ranges using
71,670,397 stored rows. Its upper endpoint 4.35373 exceeds
4.3537268101, the start of the [10-letter cut](../2026-12-12-adaptive-period10/README.md).
The latter reaches 4.35712, strictly above
$6\sqrt{646}/35$ of the [seven-ban construction](../2026-12-12-adaptive-bins/README.md).
The intermediate [12-letter cut](../2026-12-12-adaptive-period12/README.md)
and our [independent period-12 proof](https://github.com/K-Yamada-2002/Berstein/blob/efb51a929c03c71fae419a16aa1c85601997d61c/research/2026-12-12-period12/README.md) are unnecessary for
this chain.

The last [physical entry](../2026-12-12-adaptive-selective10/chain.json)
is `12112 / 11122`, geometry 1472, bin $-9$, atoms 3 through 56.
Write $L,H$ for the lower and upper heights of its two-cylinder hull
sum, including the marked 3. For each arm `13` followed by only 2s
is an admissible continuation. Checking ten 2s suffices since no
ban is all 2s and the longest has length ten. Therefore the sum of
the two upper cylinder bounds after appending `13` gives an upper
bound on $L$. For $H$ retain the original two prefixes with
unrestricted tails in $[1/4,4/5]$. These give

$$
 L\le\frac{737472}{169519},\qquad H\le\frac{28883}{6636},\qquad
 L+\frac{3}{64}(H-L)\le\frac{244507703}{56202496}
   <4.350706794163905828<b_*.
$$

The atom is already adopted and its upper coverage is checked by
the original entrance audit. Thus the same descent holds down to
$b_*$ with no additional row, including the small part below the
old rational guard.

## Two different preperiods with a common periodic tail

Put $P=2313$ and let the two outward tails at an unmarked 3 be

$$
 U=111312\,\overline{2313},\qquad V=12\,\overline{2313}.
$$

They are legal together. Six repetitions suffice to check every
length-ten window including the two preperiods, the center and all
phases of the pure period. If $t=[0;\overline{2313}]$ then
$9t^2+30t-15=0$ with $t=(-5+2\sqrt{10})/3$. Substitution in the
two fractional maps gives

$$
 [0;U]=\frac{1210-2\sqrt{10}}{1877},\qquad
 [0;V]=\frac32-\frac{\sqrt{10}}4,\qquad 3+[0;U]+[0;V]=b_* .
$$

For an upper bound the exact window enumeration discards a pair
of prefixes when the height upper bound from the two unrestricted
cylinders is strictly below 4.350706794163905828. Digits 1 and 2
are bounded by 3.6. At radius 12 just two unmarked pairs remain,
`111312231323 / 122313231323` and its swap. Near the exceptional
mark, all 72 noncentral cases (three roots, distances 1 through 12
on either side) are strictly below the cutoff. Here legality is
imposed separately on the parts of a window on each side of the
mark.

After 12 matching digits we check at each index $i$ starting at 12
that the next digit is the best legal one in alternating order. For
a preperiod of length $m$, it suffices to check up to, but excluding,
$\max(12,m+9)+4$. From $m+9$ onward the last nine digits are in
the repeating part and four steps preserve parity. This explicitly
includes the transition from a preperiod to a periodic context.
Thus the first change within a legal arm can only lower the tail.

Inward comparisons might eventually reach the mark. For each fixed
arm its reversal, occurring immediately before the mark in that
direction, is absent from both extremal sequences. The finite sample
of six periods after each stem contains every subword of length at
most twelve. The first difference therefore occurs before the mark.
This proves the bound at every other position and proves sharpness
on the unmarked language by the displayed legal pair.

Finally the same 2,401 joins of the selective proof give a Lagrange
realization. The marks in successively longer blocks have limiting
height equal to the selected target. All shifted marked limits and
all unmarked limits have height at most that target by the new bound.
This establishes both spectral inclusions at the exact endpoint.
There is no Lean claim.
