# Two different thresholds at a period of length eight

28 December 2026 JST. Base `fc56adec37e9cfc4bdd098616e43efd81accc111`.
Upstream `3d149dc34f94e67fee0bd2a9a51642a9ba8fd537` fixed.
Use the full positive integer alphabet, the Perron height
$h_i=a_i+[0;a_{i-1},\ldots]+[0;a_{i+1},\ldots]$, and
$H=\sup_i h_i$. The following are minima under **specified digit
conditions**. They do not assert gaps in either classical spectrum.

Set $W=33132132$, with the **given direction** of reading. Its reversal
is not a rotation of $W$. The periodic word $W^\mathbb Z$ has maximum
$$
                H_0=\frac{65\sqrt{61}}{123}
                 =4.12736771491002061478\ldots
$$
at positions 3 and 6 modulo 8, numbering the first 3 as position 0.
The two maximizing positions have odd separation.

## Entry and departure

Require exact agreement with some phase of $W^\mathbb Z$ on an
infinite half-line, but not on the whole line.
Define $A=65\sqrt{61}/246$. Then the least possible $H$ for
**entry** (agreement forever to the right) is
$$
 E=\frac{55873}{28290}+A+\frac{2\sqrt{26}}{115}
  =4.12737129473629875335\ldots .
$$
For **departure** (agreement forever to the left) it is
$$
 R=\frac{10196}{6519}+A+\frac{\sqrt{2805}}{106}
  =4.12737129701765468154\ldots .
$$
Both minimizers are unique up to translation. In particular
$$
       0.00000000228135 < R-E < 0.00000000228136.
$$
There is one further possible entry phase below $4.12738$,
with minimum
$$
 D=\frac{6335275}{3069957}+A+\frac{\sqrt{26}}{99836}
  =4.12737132762154455465\ldots .
$$

In $X_t=\{H\le t\}$, for $E\le t<R$ it is possible to enter
this oriented period but impossible to depart from an infinite
periodic past. In fact any sufficiently long agreement with it
must then continue forever to the right. Even 16 matching digits
suffice when $t\le4.12737129691780$. See
[the directed proof](directed.md).

## Maximal finite matches

A match is a consecutive block agreeing with a phase of
$W^\mathbb Z$. It is maximal if agreement fails immediately on
each side. If $H\le4.12738$, every finite maximal match of
length at least 12 has one of the following forms, with $n\ge1$.

| Length | Block | Minimum of $H$ | Limit |
|---:|---|---|---|
| $8n+7$ | $(13233132)^n1323313$ | $C_n$, strictly increasing | $R$ |
| $8n+4$ | $(33132132)^n3313$ | $D_n$, strictly decreasing | $D$ |

Write $F_d(z)=1/(d+z)$ and compose in word order. Define
$$
 X=[0;\overline{113231}],\qquad Y=[0;\overline{3313}],\qquad
 X_* = F_{1132321322132223122312212312132}(X).
$$
The exact formulas are
$$
 \begin{aligned}
 C_n &= 3+F_1(F_{23133231}^{\,n}(X_*))+F_{23313}(Y),\\
 D_n &= 3+F_{123133}(X)+F_{23313}(F_{21323313}^{\,n-1}(Y)).
 \end{aligned}
$$
In both families the minimizing bilateral word is unique with
the occurrence fixed. The right exterior is always $Y$. The
left exterior, read outwards, is $X_*$ in the first family
and $X$ in the second. The left exterior that minimizes the
entry cost alone would give a suboptimal answer for $C_n$.
For example
$$
  C_1=4.12737127334601726577\ldots,\quad
  C_2=4.12737129701764447616\ldots,\quad
  D_1=4.12737490972917862141\ldots .
$$

The same minima hold for the Lagrange constant when the specified
maximal match is required infinitely often. With unbounded lengths
of finite maximal matches the minimum limsup is $R$. We obtain
$$
           C_n,\ D_n,\ R,\ D\ \in S\cap L_3\cap M_3 ,
$$
where $S$ is the [support of variation of arm dimension](../2026-12-28-components/README.md).
See [the proof for all lengths](finite.md). The entry value $E$
is in $M_3$, and [the entry analysis](entry.md) shows that
$E\in M'$ with a one-sided family of values of local dimension
$d(E)$. We do not conclude $E\in L$ or $E\notin L$ here.

For example, an alternative centered witness avoiding the
16-digit matches, as would be required for $E\in L$, cannot have
both arms eventually periodic with periods of length at most
2,000, regardless of the preperiods. A second
[arithmetic test](algebra.md) excludes nonzero rational translations
of the two known arms by opposite amounts of denominator at most
$10^8$.

## Checks

The scripts use Python 3.12.2 and [the rational order tests](../2026-12-28-crossings/cuts.py).
The [first check](locked.py) includes the three exact directed
minima. The [second](runs.py) handles finite matches with exceptional
short lengths and the uniform bounds. From the repository root run

```sh
set -eo pipefail
d=research/2026-12-28-odd-lock
python3 -BS "$d/locked.py" | diff -u "$d/results.txt" -
python3 -BS "$d/runs.py" | diff -u "$d/finite.txt" -
python3 -BS "$d/periods.py" | diff -u "$d/periods.txt" -
python3 -BS "$d/rational.py" | diff -u "$d/rational.txt" -
```

All four finished and agreed. [Discovery notes](experiments.md).
A remaining question for Berstein is whether the smaller entry
height has other witnesses that admit periodic approximation at
that very height.
