# All shifts by two finite chains and seven rescaled bands

This is the upper half of the [statement](README.md). Use the notation
and maps of the [lower estimate](lower.md), and $J=[1/4,4/5]$.

## Entry rule

The [projective recurrence](../2026-12-28-projective/cover.md) gives
the following fact. Use the ten suffix states, charts $C_i$ and
cell addresses of [ordinary.json](../2026-12-28-projective/ordinary.json).
For an equation
$$
 pU+qV+gUV=z,\qquad U=C_i(\xi),\quad V=\sigma C_j(\eta),
$$
in a certified cell there are infinite graph continuations from
$i,j$ with values $\xi,\eta\in J$ solving the equation.
This uses the full closed cover of every cell in
[ordinary.txt](../2026-12-28-projective/ordinary.txt). The pullbacks
have zeros on the two new cylinders at every step. Both prefix
lengths tend to infinity by the derivative ratio bound in that
proof, so there is a genuine limiting zero. The recurrence only
needs the two starting states. We make **no** assumption that
the words before them were legal graph paths.

Choose any two initial words $w,v$ from our lists. Start each graph
at the longest state label that is a suffix, and write
$\sigma=(-1)^{|w|+|v|}$. For the sum of two fractional linear maps
$A(\xi)+B(\eta)=t$, multiply their matrices on the right by
$\operatorname{adj}(C_i)$ and
$\operatorname{adj}(C_j)\operatorname{diag}(\sigma,1)$, respectively.
Here the maps have the orientations of $F_w,F_v$.
With rows $(a,b),(c,d)$ and $(e,f),(k,l)$ of the resulting matrices
take the coefficients
$$
 (p,q,g,z)=(-1)^{|w|}
 (al+cf-tcl,\ bk+de-tdk,\ ak+ce-tck,\ tdl-bl-df).
$$
This is substitution with denominators cleared. The inverse chart
denominators are positive throughout the physical chart images
because the original charts have positive determinant and positive
denominator on $J$. The maps we use also have positive denominator
on $J$. To enter a given row and band, require $p+q>0$ and impose
the six face inequalities of the cell. All seven tests are linear
in $(p,q,g,z)$. The row number fixes both states, sign and cut.
No exchange of arms inside the entry test is needed.

## From the entries to the vertical heights

For an irrational $x=[0;a_1,a_2,\ldots]$ the height at the convergent
$p_{n-1}/q_{n-1}$ is
$$
 (q_{n-1}|q_{n-1}x-p_{n-1}|)^{-1}
 =a_n+[0;a_{n-1},\ldots,a_1]+[0;a_{n+1},\ldots].
$$
For $n=1$ the past is 0. To bound $V(x)$ by a cap above 2 it suffices
to check these heights. A violation reduces to one at a coprime
fraction of at least the same height. Legendre's criterion
$|x-p/q|<1/(2q^2)$ makes it a convergent.

In each finite word the last two digits are ternary. At all positions
**after** it the vertical heights are at most $9/2$. Digits 1 and 2
give at most 4. For a 3 with at least one neighbor different from 1
the two fractions sum to at most $1+1/2$. When both are 1, both
next neighbors at distance two are at most 2. A 4 is excluded by the
last two digits, and a 3 would complete `3131` or `1313` across or
after the boundary. Indeed the starting state remembers the last
digit and remembers `31` whenever the word ends with it. The legal
continuation after that label avoids those factors. Each fractional
part is then at most $3/4$. These bounds include a finite past.

For the finite words themselves, [prove.py](prove.py) uses the
actual reversed past and both ends of $J$ for the unknown continuation.
Monotonicity makes these two tests sufficient. For the rescaled
families we detail the additional checks below.

## Ordinary chains

By reflection it suffices to take $0\le b\le1/2$. Read each line
`w v mode row start stop` of [left.txt](left.txt) or
[right.txt](right.txt) as an entry with $A=F_w,B=F_v$.
The target $t$ is $1+b$ for mode 1 and $2-b$ for mode $-1$.
In the second case negate both arms on the circle. With the row
and the two specified band indices the face tests are affine in $b$,
so intersect the closed half intervals and check $p+q>0$ at both ends.

The 352 and 99 entries overlap successively on each side, with zero
overlap length allowed. Their common cap is $192554941/42346972<C$.
The left chain starts at 0 and ends strictly between $b_*-30\cdot10^{-18}$
and $b_*$. The right chain starts strictly between $b_*$ and
$b_*+32\cdot10^{-18}$ and ends at $1/2$.
[Exact ends](result.json) are compared in $\mathbb Q(s)$.

## The missing scales

Let $A_0=P1^8$, $B_0=Q1^8$ and append to these two words $2m$
ones each, $m\ge0$, followed by the indicated words $u,v$.
Use the target $1+b$, where $b=b_*+10^{-20}r^m t$.

| $u$ | $v$ | Row | Band | $t$ |
|---|---|---|---|---|
| `2` | `112` | 809 | 7 to 33 | $[-3000,-1700]$ |
| `21` | `113` | 991 | 1 to 34 | $[-1800,-1390]$ |
| `2` | `112` | 809 | 1 to 6 | $[-1400,-1176]$ |
| `231` | `11213` | 2055 | 5 to 33 | $[-1179,-1135]$ |
| `2` | `113` | 756 | 1 to 16 | $[-1150,-355]$ |
| `11` | `112` | 78 | 1 to 35 | $[400,2270]$ |
| `3` | `23` | 414 | 1 to 35 | $[2260,3200]$ |

The row labels are independent of $m$ since they have length at
most 4. For $W=A_0$ or $B_0$, use $L=L_W,N=N_W$ from the lower
estimate and $D=(-1)^{|W|}\sqrt5$. With $h=r^m$ one has
$$
 \frac{F_W F_1^{2m}(z)-F_W(s)}h
   =\frac{D(z-s)}{L((L-Nh)z+L(1+s)+Nhs)} .
$$
This follows by substituting $D_0(F_1^{2m}(z))=h D_0(z)$ with
$D_0(z)=(s-z)/(z+1+s)$. The denominators are positive on $J$
for $0\le h\le1$. Compose these two centered maps with $F_u,F_v$
and take their sum equal to $10^{-20}t$. This is precisely the
desired sum after recentering at $X+Y$ and dividing by $h$.

For each endpoint of the $t$ interval every face is a polynomial
$f(h)$ of degree at most 2. The check requires
$f(0), f(1), 4f(1/2)-f(0)-f(1)>0$. These are the coefficients
in the basis $(1-h)^2,h(1-h),h^2$. Affinity in $t$ proves all
seven tests on the full rectangle. This proves membership for
every $m$, with strict inequalities.

Up to the ends of $A_0,B_0$ the $J$ bound gives at most $9/2$
apart from the single 4. Appended ones cost at most 3. In $u,v$
the incoming past lies between $1/2$ and $2/3$ after the last
two ones. The same endpoint calculation for these suffixes gives
less than $4.54$. The only 4 is in `134` at position three of
the second arm. Its convergent is $3/4$. The first digit of $v$
different from 1 is 2 or 3 after an even number of ones. The odd
length of $Q$ therefore gives $y>Y$, and the height
$1/(4(4y-3))$ is strictly less than $C$.

The two ranges of $t$ overlap with their own $r$-multiples since
$3000r>355$ and $3200r>400$. These families cover both punctured
sides up to the ordinary chains. Exactly at $b_*$ take $(X,Y)$.
All checks at $A_0,B_0$ still apply and the 4 now gives $C$.
[The lower argument](lower.md) proves optimality and uniqueness.

There is a uniform positive constant $a$ with
$C-c(b)\ge a|b-b_*|$ on the half circle. Indeed the exceptional
height on a rescaled band has deficit
$16C(y-Y)/(4(4y-3))$. The quantity $(y-Y)/h$ has a positive
minimum on the seven compact parameter boxes by the centered
formula, including $h=0$. Each $F_v(J)$ is strictly below $s$.
Since $|b-b_*|\le32\cdot10^{-18}h$, the exceptional deficit is
bounded below by a positive multiple of that distance. All other
bounds and the ordinary caps have a fixed strict gap. Reflect for
the remaining shifts.

## Cross-check by finite words

[audit.py](audit.py) uses the older table routines and direct
convergent errors for the ordinary chains. For the seven families
it forms the literal uncentered words with $m=0,1,2$ and interpolates
the seven face values as quadratics in $h$. To see why this works
with exactly the same scale, the raw denominator of
$F_W F_1^{2m}$ is
$$
 h^{-1/2}\frac{L(z+1+s)+Nh(s-z)}{\sqrt5}.
$$
This follows by diagonalizing the digit 1 matrix at $s,-1-s$.
The product of the two raw denominators contributes $h^{-1}$,
cancelled by the factor $h$ in the residual of the sum. The
uncentered polynomial is thus the centered one divided by
$5L_{A_0}L_{B_0}$. Using 200 ones to enclose $s$, the audit gives
positive rational lower bounds on all 294 Bernstein coefficients.
The audit shares the seven proposals. It only samples the added
digits for the height tests. The uniform proof is the one above.
