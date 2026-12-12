# Which exact witnesses can fill length by recombination?

**Results for review, 2026-12-13.** Write $\mathcal Q$ for all 1,278
rationals in $[4.1,4.52]$ of reduced denominator at most 100. In a
two-sided word let the height at each position be its digit plus
the outward fractional continued fractions on both sides. Write
$D_q$ for the set of left fractional values in **all** words with
height $q$ at the origin and height at most $q$ everywhere. Allow
all positive digits. Use $\overline{\dim}_B$ for upper box dimension.

| Center | Conclusion |
|---|---|
| $q\in\mathcal Q$, $q\ne31/7$ | $\overline{\dim}_B D_q<0.499$ |
| $q=21/5$ | $\overline{\dim}_B D_q<0.456$ |
| $q=31/7$ | $\dim_H D_q>1/2$ and $q+(D_q-D_q)$ has Lebesgue density one at $q$ |

In particular the set of **central heights** obtained by mixing a
left tail of one exact witness and a right tail of another, keeping
the second witness's central digit, is precisely $q+(D_q-D_q)$.
For 1,277 centers it has length zero, even if all dominance tests on
the mixed words are omitted. At 4.2 its upper box dimension is less
than 0.912. Allowing another central digit gives at most finitely many
translates. This obstruction concerns this construction alone.

At $31/7$ we find a compact $D\subset D_q$ for which the mixed heights
near $q$ belong to $S=L_3\cap M_3$ and for some $\eta>0$

$$
 |[q-r,q+r]\setminus(q+D-D)|=O(r^{1+\eta}).
$$

**Free tails change the conclusion.** For every $q\in\mathcal Q$ and
some uniform $\eta>0$, all but $O(r^{1+\eta})$ of the length of
$[q-r,q+r]$ consists of heights $t\in S$ with $\dim_H D_t>0.28$.
We can require a strict central maximum in a ternary word.
In particular, the **total** length missing from either classical
spectrum in that interval is $O(r^{1+\eta})$. A gap with nearer
endpoint at distance $d$ has width $O(d^{1+\eta})$ as $d\downarrow0$.
See the [analytic proof and its external input](density.md).
No exponent or radius is made numerical here. These density results
allow very short gaps and do not yield an interval around 4.2.

## Reproduce the finite parts

From the root with Python 3.10+, Node.js 18+ and C++17 with 128-bit
integers, use

```sh
here=research/2026-12-13-fiber-density
python3 -B "$here/verify.py"
```

[Upper checker](upper.cpp) · [Denominator counts](upper.txt) ·
[Sevenths, 4.2 and free tails](pressure.py) · [Output](pressure.json) ·
[Experiments](experiments.md). This also checks the
[previous paired words](../2026-12-13-rational-returns/README.md).
The pressure bounds and infinite arguments below suffice for the
dimension classification without the analytic density input.
There is no Lean formalization.

## Encoding every centered witness for the upper bound

No digit exceeds 4. Use $I=[1/5,5/6]$ for fractional values. It is
invariant and contains all tails on digits 1 to 4. Digits 1 and 2
cannot give the center. Any 4 gives a height at least
$4+2/(4+5/6)>4.4$. Next to 1 or 2 it gives at least
$4+1/(2+5/6)+1/5>4.52$, and `343` gives $4+2/(3+5/6)>4.52$
as a lower bound. Thus we always forbid `14,24,41,42`, and with
two or more digits of memory we also forbid `343` on each arm.
For $q\le4.4$ the ternary interval $J=[5/19,19/24]$ suffices.
At $29/7$ and $21/5$ one can also forbid
`1312,2131,1313,3131`, since at their 3 between two 1s the lower
bound $3+\min F_1(J)+\min F_{1j}(J)$ exceeds $21/5$ for $j=2,3$.
Here $F_w$ composes $f_j(x)=1/(j+x)$ in outward reading order.

Take $q=p/n$ reduced, central digit $h$ and write
$R(x)=q-h-x$. After prefixes $u,v$ the remaining tails $x,y$ must
satisfy $y=T(x)$, with integral matrix

$$
 T=F_v^{-1} R F_u,\qquad
 R\sim\begin{pmatrix} n&hn-p\\0&-n\end{pmatrix}.
$$

We retain the four entries $(a,b,c,d)$ up to common sign and the
two suffixes of length at most $m$. Every matrix has determinant
of absolute value $n^2$. Append a left digit if $|c+2d|<2n$ and a
right digit otherwise. The two updates multiply on the right by
the digit matrix or on the left by its inverse. Test every allowed
digit and keep every child for which $(cx+d)y-(ax+b)$ has minimum
at most zero and maximum at least zero at the four corners of the
tail square. This is necessary by separate affinity. The choice of
which side to read loses no pair. The checker exhausts the reachable
states, with no truncation in an accepted run.

The C++ graph pools numerators of one denominator, using the full
interval $I$ even on ternary subgraphs. It allows 4 on the arms
whenever **any** such numerator exceeds $4.4n$ and starts a separate
center-4 root at each eligible height. Every extra path is harmless
for an upper bound. It uses 2,712,031 states in 98 separate graphs.
The Python checker treats denominator seven separately, uses $J$ and
also recomputes the two cases of denominator five.

## Turning a finite contraction into an upper box bound

On each side start with $(r_0,1)=(1/2,1)$. Multiplying this row by
each digit matrix and normalizing the second coordinate to 1 updates
$r$ to $1/(j+r)$ and contributes the factor $z=j+r$. The product
$E_w$ of these factors on word $w$ is $r_0 B+D$ for
$F_w=\left(\begin{smallmatrix}A&B\\C&D\end{smallmatrix}\right)$.
Thus $D\le E_w\le2D$. Every legal continuation lies in an interval
of length at most $4 E_w^{-2}$. On the exact fiber the left value is
also a reflection of the right value. Its diameter on a path is at
most

$$
 4\min(E_u^{-2},E_v^{-2})\le4/(E_u E_v).
$$

At each edge enclose $r$ by applying the reversed stored suffix to
the invariant interval. For the upper test take the minimum possible
$z$ and bound $z^{-s}$ upwards. In C++ $s=499/1000$ and
$z^{-s}\le1.0017/\sqrt z$ since $z<5<1.0017^{1000}$.
Use integer squaring and round up to millionths. In Python use exact
integer powers at $s=499/1000$ or $57/125$ and round up to billionths.

Let $A_s$ be the nonnegative edge matrix with the exact weights of
these minimum factors raised to $-s$, adding parallel edges. Starting
from the all-ones vector, iterate with upward rounding. All upper
runs certify $A_s^k\mathbf1<\mathbf1$ at a recorded finite $k$.
The integer scale for the vectors is $2^{42}$ in C++ and $10^{18}$ in
Python. For denominator five the pooled test takes 3,400 steps.
The extra test for 4.2 with four necessary bans takes 1,540.

By continuity the strict test persists at some $s'<s$. Hence the
sum of path weights over **all** depths is finite. Stop each path
at the first time $E_u E_v\ge1/\delta$. Since $1+1/5\le z<5$,
this occurs at finite depth and the product is less than $5/\delta$.
Each stopped path contributes at least $(\delta/5)^{s'}$ to that
finite sum. The diameter bound gives a cover by $O(\delta^{-s'})$
intervals of length $4\delta$. This proves the upper box assertions.
Covering both copies of $D_q$ and taking pairwise differences gives
the claimed bounds for recombinations.


## The exceptional fiber at 31/7

Start both arms with `12`. Use only digits 1 to 3. Avoid
`1313,3131,21312` on each arm, store the last four digits, and
use the same reflection updates on $J$. The graph has 1,840
vertices. One reachable vertex $v$ has

$$
 T=\begin{pmatrix}7&0\\1&7\end{pmatrix},\qquad
 (\text{left suffix},\text{right suffix})=(1121,1211).
$$

Fix one path to it. Take all loops of exactly 3,680 edges at $v$.
No nontrivial loop can emit on one side only. Otherwise return of
the invertible matrix would make a nonempty digit product projectively
the identity. Every infinite concatenation therefore grows both
arms. At each depth the corner test provides an exact real solution
in the remaining tail square, since the bilinear expression is continuous.
The denominator cannot vanish at a solution by invertibility. Pulling
back to the root and taking shrinking cylinders gives the exact sum
for every infinite path.

The left loop words form a prefix-free code with no duplicates.
Indeed, if one left word were a prefix of another, the second right
word would be no longer than the first, since total lengths agree.
Continue the second loop infinitely by loops at $v$. Its left value
lies in the first left cylinder. To see why the right digits must
also agree, use $T(J)\subset(0,1)$ and the identity
$T F_L=F_R T$ for the first loop $(L,R)$. Thus the right value has
prefix $R$ by uniqueness of infinite continued fractions. These two
prefixes force the entire first path by the deterministic rule for
choosing sides. The paths have equal length and hence coincide.

For a lower estimate use the maximum possible $z$ in each suffix
box, round $z^{-1/2}$ down to billionths, and iterate downwards
from the indicator of $v$. At step 3,680 its value at $v$ exceeds 8.
This is a lower bound for the sum over these loops of
$(E_L E_R)^{-1/2}$, initializing both ratios from the stored histories
(applied in reverse to $1/2$). They lie in $J$. The same comparison
$D\le E\le2D$ holds with either initial ratio.

The matrices of $L,R$ have the same spectral radius by conjugacy up
to sign. For a word with bottom row $(C,D)$ this radius lies between
$D$ and $2D$ by the fixed point formula. Thus $D_L\le2D_R$. With
$m_L=\inf_J |F_L'|$ we have

$$
 m_L^{1/2}\ge(2D_L)^{-1}
 \ge (2\sqrt{2})^{-1}(E_L E_R)^{-1/2}.
$$

In particular $\sum_L m_L^{1/2}>1$. The measure argument below
gives dimension strictly above $1/2$. Apply the fixed prefix leading
to $v$ to obtain the compact set $D$ of actual left values.

**Height check.** A rival 3 is at least three digits from the
marked position. Its two neighbors on either side belong entirely
to the same arm. The calculated upper bound is $26693/6097<31/7-0.01$.
Digits 1 and 2 have heights below 3.6. These bounds apply to arbitrary
mixed pairs. At any cut append 1 if the outward suffix is `2131`,
otherwise append nothing. All 121 joins across five 2s pass, and
longer separators also work. Concatenate growing centered blocks
with these pads and separators. Bounded offsets from a mark have
limits in the original mixed word. Every limit far from the marks
is legal everywhere. The heights at the marks converge to the
mixed central value by cylinder contraction, so every such value
within 0.01 of $31/7$ belongs to $L_3\cap M_3$.

## A large independent family of free tails

In the five-ban language `131,2132,2312,2313,3132` take all length
1,230 loops from `2222` to itself in the four-digit suffix graph.
There are 71 reachable states. The same downward calculation with
the one-arm weight $z^{-32/25}$ gives a sum exceeding 8. Since
$m_w\ge(2D_w)^{-2}$, this gives

$$
 \sum_w m_w^{16/25}\ \ge\
 2^{-32/25}\sum_w E_w^{-32/25}>1 .
$$

All words here have equal length. They can follow the pad and a run
of at least four 2s from the earlier F, S or X construction. The F
bans include the S ban. In X the initial exceptions stay fixed.
Consequently the [earlier strict bounds and concatenation proof](../2026-12-13-rational-returns/README.md#every-other-position-and-the-lagrange-limsup)
apply when the resulting height differs from the relevant $q$ by
less than $1/1000$.

## Measure used for either loop family

Both loop families are finite, though we count their weights by
matrix powers. In either case choose $s$ strictly greater than the
tested exponent with $\sum m_w^s>1$ and independent probabilities
$p_w=m_w^s/\sum m_v^s$. The maps have disjoint images of $J$ by
prefix freeness and digit separation. A cylinder with composite
map $f$ has mass at most $(\inf_J |f'|)^s$. The ratio of maximum
to minimum derivative is at most four by the continued fraction
formula. Stop each code at its first cylinder of maximum derivative
at most $h$. The derivatives are comparable to $h$, since all
one-step minima in this finite system are positive. Only boundedly
many disjoint stopped intervals can meet any interval of length $h$.
Thus the resulting probability gives mass $O(h^s)$ to every such
interval. This proves dimension at least $s$ by summing over covers.
All fixed prefix maps are bi-Lipschitz on $J$.
