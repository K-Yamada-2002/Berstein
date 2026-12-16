# A sharp two-sided obstruction for every pair of ridge cylinders

2026-12-16. Use the [17 bans G](../2026-12-15-wide-step/ridge.json)
separately on two outward arms. For **every pair of legal prefixes**,
holes of the resulting sum set accumulate at **both** ends. At either
end their relative widths have limsup at least

$$
  c_* = 0.009474000527418\ldots .
$$

This is a strict lower bound for physical prefixes and their best
possible uniform bound, even among descendants of
`1221111 / 1113211`. We give the exact limsup as a function of one
real parameter. The proof combines a periodic change of coordinate,
nine explicit cuts and a finite rational check over a continuum of
parameters. [Checker](edges.py) · [Receipt](edges.json).

**Consequence for closure.** No positive-width interval touching
either hull endpoint can be adopted for that pair. This also applies
to a normalized chart row with arbitrary positive scales and either
orientation of each fractional linear map. In particular, **atoms
0 and 63 can be removed before any exact 64-atom search** in this
language. Refining the shapes or the ratio cannot rescue such a row.
The conclusion even holds for smaller positive-width atoms touching
the same endpoint. It imposes no width restriction on an entire
interior interval by itself.

For example, in the notation of
[#92](https://github.com/K-Yamada-2002/Berstein/tree/2e3713fd4ff5e3107fcd98a44f013bd1d8ecea3d/research/2026-12-16-menu-thresholds)
the common piece A still has the open closure problem on
[4.34350056, 4.3437003]. Its lower and upper hull endpoints are
about 4.34347080610 and 4.34370844033. The obstruction applies at
those endpoints. It does not rule out the assigned stretch, a
different branch filling a hole, or a larger interval of either
spectrum. There is no new interval record.

## Definition and selected values

For a compact sum set with endpoint $m$, measure inward distances
from $m$, writing $E$ for the translated or reflected set. Define

$$
 g(E)=\limsup_{0<a<b\to0,\ (a,b)\cap E=\varnothing}
                  \frac{b-a}{a}.
$$

Set it to zero if there are no such gaps arbitrarily close to zero.
For the marked height $3+[0;u]+[0;v]$ this gives the following
values, rounded down to twelve decimals.

| Outward prefixes | Lower end | Upper end |
|---|---:|---:|
| 12211 / 11132 | 0.147275089082 | 0.457981059575 |
| 1221111 / 1113211 (A) | 0.032332321152 | 0.448876371495 |
| 1221111 / 1113222 (B) | 1.077054736189 | 0.153321132637 |
| 1221111 / 1113221 (C) | 0.144632058244 | 0.124797815985 |

`entries` in the receipt includes both ends of all 81 two-digit
pairs. Each triple gives the reduced scale ratio, the zero-based
winning cut and $g$. In particular, shrinking the upper atom of A
while keeping its end fixed will always encounter holes. A relative
width larger than one is possible because the denominator is the
distance to the nearer edge of the hole.

## 1. One periodic model for both ends

Let $F_w$ be the product of $x\mapsto1/(d+x)$ in digit order.
The state of an arm remembers its longest suffix that is a proper
prefix of a ban. Every state admits a continuation. The one-digit
images of $[1/4,4/5]$ are disjoint inside that interval. Hence the
smallest fractional tail always takes the largest legal digit, then
the smallest and so on. Reverse the choices for the largest tail.
The checker follows both paths from **every** context to context
`31` with the smaller fractional tail required next. In the 125
chart side states (also recording parity and the last two digits),
this takes at most 15 steps.

From there the cycle is `3231` through contexts `31, 313, 132, 3`.
Let $K$ be the allowed fractional tails from `31`, and put

$$
 z=\min K=[0;\overline{3231}]=(\sqrt{10}-2)/4,\quad
 r=[0;\overline{1323}]=(2\sqrt{10}-4)/3,\quad
 R=(19+6\sqrt{10})^2.
$$

The matrix of $P=F_{3231}$ is $\left(\begin{smallmatrix}7&9\\24&31\end{smallmatrix}\right)$.
The coordinate
$$
 H(x)=(x-z)\frac{1+rz}{1+rx}
$$
satisfies $H'(z)=1$ and $H(P(x))=H(x)/R$, by substitution.
Write $D=H(K)$ and $T=\bigcup_{n\ge0}R^n D$. Since $P(K)\subset K$,
this is an increasing union, with $RT=T$. Every tail departing
before completion of the first period has $R H(x)>0.065$. To check
this, at each of the four positions take the second child in order
and its nearest endpoint. Thus $RD$ adds no point below 0.065
to $D$. The same argument after scaling proves local stabilization
on every bounded interval. In particular $T$ is closed.

At the chosen endpoint on each arm append the finite greedy stem
from the original context to the specified cycle phase. Denote the
resulting placement, including the original prefix, by $A_i$. Earlier
departures stay at positive distance by first difference. Write
$w_i=|A_i'(z)|>0$. For an ordinary prefix matrix with bottom row
$(c,d)$ this is $(cz+d)^{-2}$. Inward distances near the endpoint
are
$$
 |A_i(x)-A_i(z)|=w_i H(x)+O(H(x)^2).
$$
The same calculation works for any nonsingular fractional linear
placement without a pole on the tail interval. Each orientation selects
the appropriate greedy stem independently.

For clarity, put $Y=w_1T+w_2T$. On each fixed bounded interval, points
of $R^n E$ are within $O(R^{-n})$ of points of $Y$, and conversely.
Indeed, a bounded rescaled sum bounds each nonnegative summand.
For the forward direction both tails must be in their greedy stems
and $H(x)=O(R^{-n})$, so Taylor's error after scaling is $O(R^{-n})$.
For the converse use stabilization to write each bounded summand as
$w_i R^n H(x)$ and apply the same estimate. Allow the approximating
point to be just outside the test interval.

It follows that $1+g(E)$ equals the supremum of $b/a$ over positive
gaps of $Y$. Every fixed gap transfers after shaving arbitrarily small
margins. Conversely rescale a sequence of gaps to put its left ends
in $[1,R]$. The right ends are bounded since $Y$ has a point strictly
above $R$ approximated at every sufficiently large scale. Pass to a
convergent subsequence of both ends. Any point of $Y$ strictly inside
the limiting gap would give an interior point of a rescaled original
gap. This proves the claim, including the case of vanishing widths.

Overall scaling, exchange and $RT=T$ reduce the question to
$T+tT$ with $1\le t\le\sqrt R<38$. Take $w_2/w_1$ modulo powers
of $R$ into $[1,R)$ and, if necessary, replace it by $R/t$.
The common period makes the relative scale significant. See also
the [five-ban argument with unequal periods](../2026-12-15-bridge/corner.md).

## 2. Exact formula using nine cuts

For an allowed word $v$ following `31` let $b_v$ be the minimum
of its cylinder in $H$ coordinates, and $a_v$ the maximum point
of $D$ strictly before it. To obtain $a_v$, take the last position
of $v$ with a previous sibling in numerical order, choose that
sibling and continue to its maximum. These are attained extrema.
For all words used below $0<a_v<b_v<0.065$. Thus the cut
$(a_v,b_v)$ is empty in $T$ too.

Each row lists one or two pairs $(x_j,y_j)$ ordered by increasing
$x$ cut and decreasing $y$ cut.

| $i$ | First pair | Second pair |
|---:|---|---|
| 0 | 32312 / 32312 | |
| 1 | 32311 / 32312 | |
| 2 | 32312 / 323133 | |
| 3 | 32312 / 3231212 | 3232 / 32312 |
| 4 | 3232 / 32312 | |
| 5 | 32312 / 3231321 | |
| 6 | 32312 / 3231212 | 322 / 32312 |
| 7 | 32312 / 3231322 | |
| 8 | 322 / 32312 | |

For a row with $m$ pairs set
$$
 L_i(t)=\max_j(a_{x_j}+t a_{y_j}),\qquad
 U_i(t)=\min\left(\{t b_{y_1}, b_{x_m}\}\cup
       \{b_{x_j}+t b_{y_{j+1}}:j<m\}\right).
$$
In $T^2$ the union of the rectangles
$[0,a_{x_j}]\times[0,a_{y_j}]$ projects under $(u,v)\mapsto u+tv$
to values at most $L_i$. Outside this union a point lies above
the first rectangle, beyond the last, or beyond the first horizontal
cut and above the second vertical cut. Its projection is at least
$U_i$. Both bounds are attained. Hence whenever $U_i>L_i$ this gives
a genuine gap. The formula is
$$
 \boxed{1+g(E)=F(t):=\max_{0\le i\le8} U_i(t)/L_i(t).}
$$

## 3. Why no larger gap was missed

Here is the finite argument for the upper bound. On a rational
parameter interval $[u,v]$ let
$$
 f=\max_i\min\{U_i(u)/L_i(u),U_i(v)/L_i(v)\}.
$$
Each quotient is a minimum of ratios of nonnegative affine functions
with positive denominators. Each such ratio is monotone or constant,
so $F(t)\ge f$ on the whole interval.

Use $d=a_{32312}$ and build a finite chain of attained points
from $d$ to $Rd$ at $u$. It has two kinds of steps.

* Ordinary steps have next value at most $fu/v$ times the previous
  one. Each point $x+ty$ increases by at most the factor $v/u$
  over the parameter interval. So do maxima and minima of such
  points, including $L_i,U_i$. Hence the next-to-previous ratio
  is at most $f$ at every $t$.
* Between ordinary chains allow the step $L_i(t)\to U_i(t)$.
  Its ratio is at most $F(t)$ by definition.

Points need not stay ordered. For any open gap in $[d,Rd]$ the
first step reaching its far end starts at or below its near end.
This bounds the gap ratio by $F(t)$. Scaling by $R$ covers all
positive distances, since $R^n d$ is attained for every integer $n$.

The checker constructs such chains on **88 closed intervals**
covering $[1,38]$, using **56,532 intermediate points** in ordinary
chains. The array `cover` gives both ends, depth, intermediate count
and indices of the special steps. A depth of 2 through 6 supplies
the attained extrema of every cylinder of that length in $D$.
The point pool uses factors $R^j$ for $-4\le j\le1$ and includes zero.
Using only part of that pool suffices. The checks work in
$\mathbb Q(\sqrt{10})$ with outward bounds from integer square root.
In units of $10^{-32}$ a stored arm sample $p$ lies below its actual
value by at most $10^6$ units. The search deducts $2\cdot10^6$ units
before accepting a sum and rounds every permitted ratio down.
The final step uses an upper bound for the required endpoint.
A failed chain only prompts subdivision, with an explicit depth cap.

## 4. The optimal uniform constant

Index the rows from zero as above. Checking the two ends suffices to
show the indicated quotient is above 1.00948 on each piece. Rows
0 through 6 use these consecutive cuts, in order:

$$
 1,\ 2.9840625,\ 5.535,\ 6.9521875,\ 7.8025,\ 10.07,\ 18.2896875,\ 19.14.
$$

Row 7 works on $[19.16,38]$. In the intervening interval $[19.14,19.16]$
the active ratios for rows 6 and 7 are
$$
 f_6(t)=\frac{b_{32312}+t b_{32312}}{a_{32312}+t a_{3231212}},
 \qquad
 f_7(t)=\frac{t b_{3231322}}{a_{32312}+t a_{3231322}} .
$$
The checker verifies the active linear forms at both ends.
The first ratio is strictly decreasing, the second strictly increasing,
and they cross at the unique $t_*$ in this interval. Bisection with
rational endpoints gives
$$
 t_*=19.149199304856940\ldots,\qquad
 c_*=f_6(t_*)-1=0.009474000527418\ldots .
$$
Each displayed truncation is within one unit of its final place.
On the final bracket the other seven ratios are below one by
comparing upper numerators at the right with lower denominators
at the left. This gives the exact minimum by the formula.

No finite physical pair attains this minimum. Its folded parameter
belongs to $\mathbb Q(\sqrt{10})$ by the derivative formula. In
contrast, cross-multiplying $f_6=f_7$ gives a quadratic over that
field with nonsquare discriminant. For the polynomial
$U_6 L_7-U_7 L_6$ on these pieces the norm of the discriminant is
$$
 \frac{23142473072797895613852565175125}{818485218690358200429684040272}
 \equiv 7\pmod{11}.
$$
The denominator is invertible and 7 is a quadratic nonresidue.
The norm of a square would be a rational square. Thus $t_*$ is
outside the field and the inequality is strict.

The infimum over physical descendant pairs is the same. Fix the
right arm `1113211` and follow `1221111` with $2n$ twos.
The checker verifies that these arbitrarily long extensions are
legal and the terminal context stabilizes. At either chosen end the
subsequent greedy stem is then fixed. The matrix of the digit 2 has
eigenvalues $1+\sqrt2$ and $1-\sqrt2$. The left denominator at $z$
after appending the stem is asymptotic to $C(1+\sqrt2)^{2n}$ for
some $C>0$ by the positive growing eigenvector. Thus the logarithm of
the right-to-left weight ratio is
$4n\log(1+\sqrt2)+C'+o(1)$. Its step divided by $\log R$ is
irrational. A common positive power would lie in the intersection of
two distinct quadratic fields, hence be rational, but conjugation of
the even power gives its reciprocal. Density of irrational rotations,
folding and continuity of $F$ prove sharpness for these descendants.

## 5. What this removes from the search

A closed row family in the sense of the [adaptive verifier](../2026-12-12-adaptive-bins/verify.cpp)
would realize every point of each adopted atom. Indeed, recursively
choosing a covering successor increases the total length. The compact
positive range of derivative ratios forces growth on both sides,
so the nested cylinders shrink. Applying the theorem to any parameter
in a row rules out the first and last atoms, **independently of the
successor menu, the ratio bin and the depth of the proposed moves**.
Here the row must refer to the actual convex hull of the specified
tail sets. A new row anchored strictly inside that hull need not touch
either forbidden endpoint.

In the [#88 sweep-8 snapshot](../2026-12-15-wide-step/experiments.md#zero-error-pilots)
there are 148,490 lower and 247,703 upper endpoint bits. All
**396,193** are impossible for an exact table. In particular the
failure below at geometry 127 is unavoidable for that requested
child. Ancestors might route around the request.

### Replay and bounded trials

Berstein main `47a99548931e97a56a1080ac0fe3f8acc6139a6f`, read-only
upstream `3d149dc34f94e67fee0bd2a9a51642a9ba8fd537`. Only Python
3.10+ and the checked-in #88 ban list are needed for the theorem.

```sh
d=research/2026-12-16-periodic-edges
python3 -B "$d/edges.py" | diff -u "$d/edges.json" -
```

The following trials are diagnostic. They require the #88 files
from the link above, including `ridge.pre.tmp` with SHA-256
`fadc4bb15c977a8655d74ed63012c1edbe3d5436c3e03692f1ce7ce40b1fa5b2`.
The theorem does not depend on any mask, discovery order or floating
point result. To count the endpoint bits and reproduce the three
initial failures from geometry 308, bin −36, in that directory run

```sh
python3 - <<'PY'
import struct
from pathlib import Path
data = Path("ridge.pre.tmp").read_bytes()
for edge in (0, 63):
    print(sum((x >> edge) & 1 for x, in struct.iter_unpack("<Q", data)))
PY
for j in 18 26 42; do
  ./reachable ridge.dat ridge.cuts ridge.pre.tmp 308 -36 "$j" 30000 local.bin
done
```

| Start atom | First unverified geometry | Bin | Slice | Atom(s) | Processed |
|---:|---:|---:|---:|---|---:|
| 18 | 127 | −44 | 0 | 63 | 775 |
| 26 | 277 | −78 | 0 | 52 | 280 |
| 42 | 398 | −39 | 0 | 61, 62 | 119 |

A local continuation from the same mask used
`./compact ridge.dat stage 1.018 155 8 0 30 .720 ridge.pre.tmp`
under a 60 CPU-second limit. Five further sweeps logged 119,483,373
bits and 174,231 changed cells on the last sweep. A second bounded
trial indexed legal left extensions first and split the sorted move
list at 64, trying the remainder on demand. See the
[discovery-only generator](pilot.py). From the same directory use

```sh
python3 -B "$path_to_new_record/pilot.py" compact.cpp > quick.cpp
c++ -std=c++17 -O3 quick.cpp -o quick
(ulimit -t 105; ./quick ridge.dat improve 1.018 155 8 0 32 .735 ridge.pre.tmp)
```

The CPU limit stopped this after 13 sweeps with 118,694,541 bits
and 79,973 changed cells. The sweep-12 checkpoint had 118,778,501
bits, including three impossible upper bits. Both closure trials are
**UNKNOWN**. No higher-precision projection or interval inclusion
is claimed here. Removing both endpoint bits in each 64-bit word of the sweep-8
snapshot leaves 120,886,234 bits. With that input the first trial
avoids the impossible request and reaches geometry 251, bin −106,
slice 0, atoms 36 and 50 after 1,125 rows. The other two failures
are unchanged. To reproduce, substitute the following file for
`ridge.pre.tmp` in the traversal loop.

```sh
python3 - <<'PY'
import struct
from pathlib import Path
data = Path("ridge.pre.tmp").read_bytes()
with Path("inside").open("wb") as f:
    for x, in struct.iter_unpack("<Q", data):
        f.write(struct.pack("<Q", x & 0x7ffffffffffffffe))
PY
```

The next question is whether these **interior** requests remain
necessary after conditioning on the concrete prefix and target.
An obstruction at a hull endpoint no longer decides them.
