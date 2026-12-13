# Narrower gap bounds and a three-parameter Schecker test at 4.2

Put $q=21/5$ and $S=L_3\cap M_3$. For **both signs** we obtain

$$
 |e|\le R_B\quad\Longrightarrow\quad
 \operatorname{dist}(q+e,S)\le\frac{|e|}{2B+1}.
 \tag{1}
$$

| $B$ | Radius $R_B$ | Maximum width of a disjoint interval |
|---:|---:|---:|
| $10^9$ [previously](../2026-12-13-moving-bands/README.md) | $10^{-3}$ | $d/10^9$ |
| $10^{11}$ | $9\cdot 10^{-33}$ | $d/10^{11}$ |
| $10^{14}$ | $10^{-112}$ | $d/10^{14}$ |

Here the open interval must be contained in the corresponding neighborhood,
and $d$ is its distance from $q$. Indeed $q\in S$, and for width $g$
the midpoint gives $(2B+1)g/2\le d+g/2$. The conclusions hold also
for either classical spectrum. The two improvements apply only very
close to $q$. The [asymptotic density bounds](https://github.com/K-Yamada-2002/Berstein/blob/4e8c3c8670bff0059f8535a73fd733d95318125e/research/2026-12-13-fiber-density/README.md)
have no specified constants.

* The proof below lets the two prefixes grow **before** asking for
  coverage. It also works for [perturbations in all three
  coordinates](#varying-all-three-coordinates).
* [An exact obstruction](grid.md) rules out a closed family of whole
  cells for one explicit grid and all steps of total length at most five.
* [A thinner sufficient condition](limit.md) only requires exact intervals
  along sequences of rational parameters converging to one point.
  We have no proof of those exact intervals.

**4.2 as an interior point and Berstein's conjecture remain open.**
No interval or gap is registered here.

## Reproduction

From the repository root use Python 3.10+ with assertions, Node.js 18+,
`patch` and a C++17 compiler with signed 128-bit integers, on a
little-endian machine.

```sh
here=research/2026-12-13-projective-search
python3 -B "$here/scale.py"
python3 -B "$here/verify.py" | diff -u "$here/verification.json" -
```

The first command checks only the rational return cover. The second
includes it, regenerates the table in a temporary directory and rechecks
its actual entries, geometry, projections and noncentral bounds. An
optional `--levels path` accepts the [previous table](../2026-12-13-moving-bands/verification.json)
by SHA-256 and still rechecks it. Choices made during generation can differ
across machines. [Driver](verify.py) · [Output](verification.json) ·
[Search parameters and limits](experiments.md) · [Separate deletion test](grid.md).

## The equation after two prefixes

Use a marked 3, digits $1,2,3$ and bans `131,32313,31323` separately
on the two outward arms. Let $F_w$ denote the product in reading order
of the matrices $\left(\begin{smallmatrix}0&1\\1&j\end{smallmatrix}\right)$,
also acting as fractional linear maps. For a matrix $H$, write
$H[x,y]=(x,1)H(y,1)^\mathsf T$. After `11 / 11` the marked height minus
$q$ is $J[x,y]/(5(x+2)(y+2))$, where

$$
 J=\begin{pmatrix}4&3\\3&-4\end{pmatrix}.
$$

The [three projective coordinates](../2026-12-13-reachable-covers/atlas.md)
can be chosen locally as the entries of a trace-free matrix $X$.
Rescale $H$ near $J$ so that $\operatorname{tr}(J^{-1}H)=2$ and put

$$
 H=J(I+X),\qquad X=\begin{pmatrix}a&b\\c&-a\end{pmatrix}.
$$

For the target $q+e$ take
$X=e\left(\begin{smallmatrix}-2&-4\\1&2\end{smallmatrix}\right)$,
since $JX=-5e(1,2)^\mathsf T(1,2)$.

Append two words with matrices $U,V$ satisfying $U^\mathsf T J V=J$.
The new matrix is exactly $J(I+V^{-1}XV)$. For $b\ne0$ put
$r=a/b,\ \delta=\det X/b^2$, so $c=-b(r^2+\delta)$.
For $V=\left(\begin{smallmatrix}p&v\\l&s\end{smallmatrix}\right)$
of determinant one, the update is

$$
 M=(s+vr)^2+v^2\delta,\qquad b'=bM,\quad \delta'=\delta/M^2,\qquad
 r'=\frac{l+pr}{s+vr}+\frac{v\delta}{(s+vr)M}.
 \tag{2}
$$

This follows by multiplication. The physical target starts with
$b=-4e,r=1/2,\delta=0$ for $e\ne0$. Use the matched pair `2111 / 1112`
with right matrix $A=\left(\begin{smallmatrix}2&5\\3&8\end{smallmatrix}\right)$.
After one step $b=-441e$ and $r=8/21$. On

$$
 r\in C=[0.379,0.381],\qquad |\delta|\le10^{-7}
$$

the same pair preserves these conditions and $97<M<99$.
Every chosen pair ends in `2111 / 1112`. The longest suffix that is
a proper ban prefix is then `1` on the left and empty on the right.
Thus checking each new pair after `11 / 12` suffices. The initial pair
is checked after `11 / 11`. The simple pair is legal after either.


## Reaching a thin region at every small scale

Set $D=2^{48}$ and define

$$
 P=[109107459634931,109107459634936]/D,\qquad
 R=\{(1-t)/(2-t): t\in P\}.
$$

The terminal conditions are $r\in R$, $|\delta|\le10^{-30}$ and
$|b|(1-r)^2\in[L,H]/D$.

| $B$ | $L$ | $H$ | Numbers of pairs in successive layers, read backwards |
|---:|---:|---:|---|
| $10^{11}$ | 233624230669 | 267401227876 | 38 |
| $10^{14}$ | 236438980436 | 236441800436 | 4, 6, 15, 52, 61 |

[scale.py](scale.py) checks the [words](routes.txt), including both joins
and the exact matrix identity. Here is the full covering test.
Start with the common interval for $|b|$,

$$
 T=\left[\frac L{D(1-\max R)^2},\frac H{D(1-\min R)^2}\right].
$$

In a layer the input angle interval $I$ and bound $\epsilon$ on
$|\delta|$ are given by the code in `stage`. Code 0 means $C,10^{-7}$.
For $n>0$ take the image of $[0,1]$ by $(A^n)^\mathsf T$, enlarged
at each end by $10^{-24}$, and $\epsilon=10^{-30}$. For a candidate
pair set

$$
 m=(s+v\min I)^2-v^2\epsilon,\qquad
 h=(s+v\max I)^2+v^2\epsilon .
$$

Check $1<m\le M\le h$, $\epsilon/m^2\le10^{-30}$, and that the
required output angle interval contains
$[l/s,(p+l)/(s+v)]$ enlarged by $\epsilon/m$ at both ends.
These tests suffice by (2), $0<v<s$ and monotonicity of the first
term. Hence **every** input amplitude in
$[\min T/m,\max T/h]$ works for this pair. Check that the union is
connected by sorting rational endpoints. Use the union as the new
$T$ and $I$ as the required output angle for the next layer backwards.

The final interval $[a_0,b_0]$ satisfies $99a_0<b_0$ and
$441R_B\le b_0$ in both cases. The measured ratios $b_0/a_0$
are over 101 and 100 respectively. From the first simple pair, repeat
that pair while $|b|<a_0$. Growth by a factor in $(97,99)$ terminates
inside this interval. Traverse the layers in forward order to reach
the terminal region. No closure claim about infinite paths of
nonzero displacements is needed.

## Projection and return to physical height

For legal tails $x,y$ after `11 / 11` set $Y=F_{11}(y)$,
$Z=6/5-F_{11}(x)$ and $t=(1-2r)/(1-r)$. Define

$$
 D_t(x,y)=\frac Y{1-tY}-\frac Z{1-tZ},\qquad
 W_r(x,y)=((4-3r)x+3+4r)(ry+1).
$$

Clearing the two denominators gives, on the whole tail square,

$$
 D_t(x,y)=\frac{J[x,y]}{(2-t)^2W_r(x,y)},\qquad
 (JX)[x,y]=b\{W_r(x,y)-\delta(3x-4)y\}.
 \tag{3}
$$

In particular when $\delta=0$ the desired target is
$u=-b/(2-t)^2=-b(1-r)^2$.

For every $t\in P$ the [moving-band proof](../2026-12-13-moving-bands/README.md)
with the [narrowed projection](project.patch) gives, simultaneously for
**all targets** with $D|u|\in[L,H]$, a legal pair depending on $t,u$
such that

$$
 |D_t(x,y)-u|\le |u|/(2B+1).
 \tag{4}
$$

The projection uses the `11 / 11` entry with arms exchanged. A right
tail legal after `11` is also legal after `1112`, whose context is empty.
The left context is unchanged. As in that proof the error at level
$k$ in a run is at most $\sqrt{w_iw_j 2^{-k}}$ divided by the product
of the two positive anchor denominators. Each run starts at the
current frontier, rounds the advancing endpoint inward and pays for
the error even at the starting distance. The patch restricts to this
entry, one angle box and the stated integer windows. It increases
the allowed $B$. The upwards-rounded numerator in units of $1/D$ is
less than $2^{50}$, $2B+1<2^{48}$ and the frontier tested is below
$2^{38}$. Each integer denominator factor is below $2^{28}$.
Both products fit signed 128 bits. The verifier rechecks the fixed
table before either projection.

| $B$ | Positive runs | Negative runs | Levels used |
|---:|---:|---:|---:|
| $10^{11}$ | 1,220,732 | 1,236,159 | 14–51 |
| $10^{14}$ | 258,318 | 251,693 | 31–50 |

Write $U,V$ for the full appended matrices and $d_x,d_y$ for the
two bottom rows of $F_{11}U,F_{11}V$ evaluated at $x,y$.
The actual height $h$ satisfies
$h-q=J[x,y]/(5d_xd_y)$. The original perturbation after appending
the words is exactly $-5e d_xd_y=bW_r(x,y)$ in (3). Consequently

$$
 \frac{h-q}{e}=\frac{D_t(x,y)}{u}.
$$

Thus (4) transfers without loss. For $e=0$ use the simple pair
forever. Its prefixes keep $J$ fixed and the two denominators tend
to infinity.

The [two noncentral checks](../2026-12-04-finite-guard/README.md)
at radius 12 give $4.19761$ at every other position, strictly below
these marked heights. This proves membership in $M_3$. For $L_3$
take increasingly long centered blocks separated by runs of at least
five 2s. The bans are closed under reversal, none begins or ends with
2 and none can span a separator. Local limits far from marks therefore
obey the unmarked bound. At bounded offsets the original heights
are recovered by continued fraction contraction, including the
central height at the marks. The limsup equals $h$, proving (1).


## Varying all three coordinates

There is also a uniform assertion about the *equations*.
For either new row, take **any** nonzero trace-free $X_0$ of maximum
entry norm $N\le R_B/10^5$. There are tails $x_0,y_0$ legal after
`11 / 11` and a real number $\tau$ with

$$
 [J(I+\tau X_0)][x_0,y_0]=0,\qquad
 |\tau-1|\le 1/(2B).
 \tag{5}
$$

To enter the cone even when the initial $b$ vanishes, append one
of the [six pairs](../2026-12-13-reachable-covers/atlas.md#a-test-at-the-actual-42-equation)
followed by the simple pair. For these combined words
$b'=2vsa+s^2b-v^2c$. In `first_steps` the first three coefficient
rows have an explicit inverse of maximum absolute row sum $<1/66$.
Some choice gives $66N<|b'|\le65025N$. Since
$a'-(l/s)b'=a-(v/s)c$, we have $0.35<r'<0.41$ and
$|\delta'|\le2N^2/|b'|^2<1/2000$. One further simple pair has
$90<M<110$ there, giving $r\in C$, $|\delta|\le10^{-7}$ and
$0<|b|\le10^7N\le b_0$. The same covering argument applies.

At the terminal point use (4) with $u=-b(1-r)^2$ even for
$\delta\ne0$. Put $\xi=\delta(3x-4)y/W_r(x,y)$, so
$|\xi|\le 2\cdot10^{-30}$ by $0\le x,y\le1$ and $W_r\ge3$.
By (3) the exact solution of the equation with the perturbation
multiplied by $\tau$ is obtained at
$\tau=(D_t/u)/(1-\xi)$. Thus

$$
 |\tau-1|\le
 \frac{1/(2B+1)+2\cdot10^{-30}}{1-2\cdot10^{-30}}
 \le\frac1{2B}.
$$

Conjugation commutes with multiplying $X$ by $\tau$.
Undoing the substitutions gives (5) with $x_0=U(x),y_0=V(y)$.
Only the specific physical line above represents height displacement
by $e$. In general (5) concerns a bilinear equation on the legal tails.
The remaining error cannot be iterated away by simply changing $\tau$
again, since the chosen tails can also change.
