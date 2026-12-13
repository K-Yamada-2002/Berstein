# A comparison that needs exactly 8n + 13 digits

Let $q=21/5$, $\lambda=5+2\sqrt6$ and $\rho=\lambda^2$.
Write $X_t$ for the two-sided digit sequences on which every
Perron height is at most $t$. Let $m(\epsilon)$ be the least
maximum length of the words in a finite forbidden list defining
a shift $Y$ with

$$
 X_{q-\epsilon}\subseteq Y\subseteq X_{q+\epsilon}.
$$

We work on the alphabet $\{1,2,3\}$ throughout.
The [alphabet reduction](memory.md) also shows that it suffices
to test heights at occurrences of 3.

**Theorem.** For every integer $n\ge0$,

$$
 \frac{\rho^{-n}}{2000}\le\epsilon\le\frac{\rho^{-n}}{1400}
 \quad\Longrightarrow\quad m(\epsilon)=8n+13.
$$

For example, $n=20$ gives $m(10^{-43})=173$.
The constants leave slack. We do not locate the jumps between
the displayed ranges. The checker uses [length.py](length.py),
[its output](length.json) and the noncentral check in
[verify.py](verify.py).

## Upper bound from two overlapping tests

Let $I=[5/19,19/24]$. All ternary fractional tails belong to $I$.
For example the extrema solve $l=1/(3+h)$ and $h=1/(1+l)$
and lie inside these bounds. Each digit maps $I$ into itself.
For $m=8n+13$ use the following finite list. For each marked 3 with
outward prefixes $u,v$ and $1+|u|+|v|\le m$, forbid the whole
block if the **minimum** marked height over the two remaining tails in
$I^2$ is greater than $q-\epsilon$. This includes no factor of
$X_{q-\epsilon}$. We must rule out a marked height above $q+\epsilon$
in a word avoiding this list.

After prefixes $u,v$ write $(A,B),(C,D)$ for the bottom rows of
$F_u,F_v$. For remaining tails $x,y$, the displacement is

$$
 3+F_u(x)+F_v(y)-q
 = \frac{(cx+d)y-ax-b}{5(Ax+B)(Cy+D)}. \tag{1}
$$

Initially $T=(a,b,c,d)=(-5,6,0,5)$. Read the left arm when
$|c+2d|<10$, otherwise the right arm. Substitution of $1/(i+x)$ or
$1/(i+y)$ gives the following signed updates.

| Arm | New $T$ | Changed row |
|---|---|---|
| Left | $(b,a+ib,d,c+id)$ | $(B,A+iB)$ |
| Right | $(ia-c,ib-d,-a,-b)$ | $(D,C+iD)$ |

Keep $T$ only when the numerator straddles zero at the four
corners of $I^2$, including equality. A one-sided sign decides the
case. A strictly positive numerator forces a forbidden block and a
strictly negative one precludes a high value. More generally the
test for any threshold in (1) is exact at corners, as the denominator
is positive and clearing it gives a bilinear expression plus
affine terms.

### A closed table for the denominators

For each signed $T$ at depth $8n+4$ we maintain a list of positive
quadruples $r$. Every actual $(A,B,C,D)/\lambda^n$ dominates
at least one of these $r$ coordinate by coordinate. This is all
we need. A larger denominator makes both positive and negative
displacements smaller in magnitude, point by point. Digit updates
are nonnegative linear maps, and the test for retaining $T$ depends
only on $T$. Thus we can always discard a quadruple if a smaller
one is available at the same signed $T$.

[The table](length.py) has 53 rows at 33 forms. The function
`certificate` proposes rows by starting at depth four, adding
eight pairs of eigenvectors of the slow returns and iterating.
For a matrix with trace 10, determinant 1, and second column
$(b',d')$, the extra row is a positive multiple of
$((\lambda-d')/b',1)$. These proposals need not arise from an
actual word. The function `check` verifies the induction separately.

- Cover the five undominated rows at depth four starting from
  $(0,1,0,1)$.
- From the **whole** table take eight further digits in all possible
  ways, retaining every ambiguous child up to dominance. Divide
  each of the 52 surviving rows by $\lambda$. Check that each
  dominates a row in the original table at its own $T$.
- In every table row both constant entries $B,D$ are at least $5/4$.

The reciprocal of $\lambda$ is $5-2\sqrt6$. All entries are stored
in $\mathbb Z[\sqrt6]$ after multiplication by 6000. Signs are
checked by integer comparisons after squaring opposite-sign terms.
This proves the bound simultaneously at every $n$.

### The last digit can be on either side

From the table advance seven more digits, with the same rule.
There are 36 surviving rows after dominance, now at total prefix
length $8n+11$. Test each of the nine possibilities $i,j$ for the
two next digits. Put $I_i=F_i(I)$ and $I_j=F_j(I)$. If a high word
avoids the list, **all three** conditions below have to hold for
the same quadruple from the table. Write $P_r$ for the right side
of (1) using that lower quadruple.

$$
 \min_{I_i\times I}P_r\le-1/2000,\qquad
 \min_{I\times I_j}P_r\le-1/2000,\qquad
 \max_{I_i\times I_j}P_r\ge1/2000.
$$

Indeed (1) using the actual normalized rows equals the actual
displacement multiplied by $\rho^n$. Its two minima are at most
$-\epsilon\rho^n$ because each of the two blocks of length $m$
is allowed. The actual value exceeds $\epsilon\rho^n$. Replacing
the rows by lower bounds preserves these necessary inequalities.
The 324 corner tests rule out their conjunction. The larger
rectangle of digits of length $m+1$ is used only to locate the
high value. Neither forbidden block needs both extra digits.

## Lower bound from three allowed words

Mark a 3 with outward prefixes

$$
 11(2111)^n\quad/\quad11(1112)^n .
$$

Append one of these pairs of suffixes, each continued by 2 forever.

| Word | Left | Right |
|---|---|---|
| High | `1112111` | `2112313` |
| Low A | `1111323` | `2112313` |
| Low B | `11123132` | `2111323` |
| Low C | `1112111` | `213231` |

The high word exceeds $q+\rho^{-n}/1400$ at the mark.
All three low words belong to $X_{q-\rho^{-n}/1400}$.
Here is the exact check of these statements.

All arms avoid `131,32313,31323`. For the repeated part only
$n=0,1,2$ need be checked because bans have length at most five
and the repeated four digits are binary. The [noncentral
bound](README.md#realization-in-both-spectra) is $4.19761$.
For the mark let $x,y$ vary in the two suffix intervals obtained
by applying the displayed suffixes to $I$. The matched identity
gives numerator $4xy+3x+3y-4$ and denominator
$5D_n(2111,x)D_n(1112,y)$ where

$$
 D_n(w,z)=(1,2) F_w^n (z,1)^\mathsf T.
$$

For each $w,z$, $\lambda^{-n}D_n(w,z)$ is between $z+2$ and

$$
 \frac{D_1(w,z)-\lambda^{-1}(z+2)}{4\sqrt6}.
$$

Indeed its two spectral terms are a constant and a constant times
$\rho^{-n}$. Bound both factors above at each corner using these
two values. The 16 comparisons show that 1400 times the numerator
with the desired sign exceeds five times the product of the bounds.
For each fixed $n$ the cleared inequality is affine in each variable,
so it holds throughout each suffix rectangle.

Finally consider every block of length $8n+12$ in the high word.
Blocks not containing the mark occur in A or C by the identical
whole arm. For a block containing the mark, subtract $4n+2$
from the number of digits seen on each arm. The resulting two
integers add to seven, and either may be negative. If the left
number is at most three the block occurs in A. If it equals four
the right number is three and the block occurs in B. If it is at
least five the block occurs in C. Hence any list of maximum length
$8n+12$ allowing all three low words allows the high word too.
This proves the lower bound.
