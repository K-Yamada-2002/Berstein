# A restriction on alternate representations of the entry value

Consider any realization with $h_0=H=E$, using the
[notation of the directed proof](directed.md). The marked digit
is 3, since the whole word is ternary and the smaller digits
cannot reach 4. Up to reflection, the two fractional arms of
the known realization are
$$
 x_0=\frac{-419+65\sqrt{61}}{246},\qquad
 y_0=\frac{78+2\sqrt{26}}{115}.
$$
We prove two restrictions.

* If both arms are eventually periodic, each with a period of at
  most 2,000 digits, the realization is unique up to reflection.
  The preperiods have **no bound**.
* If the arms have the form $x=x_0+r,\ y=y_0-r$ for a rational
  $r$ of denominator at most $10^8$, then $r=0$.

In fact the form in the second restriction, up to reflection,
is necessary for **any** eventually periodic pair, with the
denominator then unrestricted. The restrictions leave open both
large denominators and realizations with a nonquadratic arm.

## Quadratic fields and integral matrices

For a quadratic irrational arm, write it as a rational number
plus a rational multiple of a square root of a squarefree positive
integer. The radicals of distinct squarefree integers, including
1, are linearly independent over the rationals. For instance
adjoin the square roots of the distinct primes involved, one at
a time. In the multiquadratic field generated so far, an element
with nonzero rational square is an eigenvector for each sign flip.
The simultaneous eigenspaces are spanned by the distinct monomials
in the adjoined roots. Hence no square root of a new prime has
yet been adjoined, by parity of prime valuations. This proves the
basis assertion inductively. Applying it to $x+y=E-3$ proves the
necessary form, since eventually periodic infinite fractions are
quadratic.

For an eventually periodic arm $z$ of period length $\ell$ take
the matrix of the period (using $F_d$ as in the directed proof)
and conjugate it by the matrix of the preperiod. The result
$\left(\begin{smallmatrix}a&b\\ c&d\end{smallmatrix}\right)$
is integral of determinant $\pm1$ and fixes $z$. Its eigenvalue
$\lambda=cz+d$ at $(z,1)$ is the positive expanding eigenvalue
of the period. In particular $\lambda>1$ is a quadratic algebraic
integer unit. Its conjugate $\lambda'$ is the other eigenvalue.
By the Euclidean operator norm of the symmetric digit matrices,
$$
               \lambda\le((3+\sqrt{13})/2)^\ell < (10/3)^\ell .
$$

The least units greater than 1 in the respective fields are
$u=(39+5\sqrt{61})/2$ and $v=5+\sqrt{26}$, both of norm $-1$.
Here is a short verification. For $\mathbb Q(\sqrt{61})$ the
trace and norm conditions give $(a+b\sqrt{61})/2$ with integers
of the same parity and $a^2-61b^2=\pm4$. Indeed the squared
difference from the conjugate is integral, and 61 is squarefree.
A unit in $(1,u]$ has $a>0$ and
$0<b\sqrt{61}\le u+1/u=5\sqrt{61}$.
Testing $1\le b\le5$ gives just $a=39,b=5$.
For 26, the same parity calculation modulo 4 forces both
numerators even, so use $a+b\sqrt{26}$ and $a^2-26b^2=\pm1$.
Then $0<2b\sqrt{26}\le v+1/v$ gives $b=1,a=5$.
Division by powers of the least unit proves that each expanding
eigenvalue is a positive integral power of it.

Write $r=p/q$ in lowest terms, $q>0$. For the two eigenvalues
$u^i,v^j$ define $S_i,T_j$ by
$$
 S_0=T_0=0,\quad S_1=T_1=1,\qquad
 S_{i+2}=39S_{i+1}+S_i,\quad T_{j+2}=10T_{j+1}+T_j .
$$
Then $c=(\lambda-\lambda')/(z-z')$ is respectively
$123S_i/13$ and $115T_j/2$. Thus $G=S_i/13$ and $K=T_j/2$
are integers. The fixed point equation is
$c z^2+(d-a)z-b=0$, so $b=-c\,zz'$. Substituting the two arms
gives, respectively,
$$
  167G+G\,p(419q-123p)/q^2,\qquad
  -52K+K\,p(156q-115p)/q^2.
$$
Integrality and coprimality imply
$$
          q^2\mid\gcd(123^2G,115^2K).
$$
For example $\gcd(q,419q-123p)$ divides 123, so the gcd
with $q^2$ divides $123^2$. The other factor is analogous.

## Period bounds

For periods of length at most 2,000 we may take $i\le700,j\le1100$.
Indeed $u>39,v>10$ and [periods.py](periods.py) checks the two
integer power inequalities with base $10/3$. It computes the
192,500 remaining pairs of powers and 2,890 distinct gcds.
For every gcd remove the square of each prime repeatedly, then
any last single factor. Trial division through 10,000 suffices,
with an assertion that any remaining factor is smaller than the
square of the next trial divisor. Thus the largest $s$ with
$s^2$ dividing that gcd is known exactly. Taking all divisors
of all these $s$ gives [49 denominators](periods.txt).

Check every reduced $p/q$ with $-q<p<q,\ p\ne0$ for those
denominators. For each an arm fails to lie in $(0,1)$ or a
digit outside $\{1,2,3\}$ occurs by the twelfth position on at
least one side. These checks use exact reciprocal and integer
part operations on $(a+b\sqrt D)/c$, normalizing $c>0$.
When $b<0$ the floor of the irrational radical term $b\sqrt D$
is $-\lfloor\sqrt{b^2D}\rfloor-1$. This proves the first restriction.

## Direct denominator bound

[rational.py](rational.py) uses the [necessary interval recursion](../2026-12-28-bands/check.md#first-improvement-and-the-periodic-part)
at $T=4.12738$ on each arm separately. It keeps an interval
for the past fraction and one for the remaining tail. Both
initially use $J=[.263,.792]$. On appending a digit, intersect
the possible new tails with its height bound using the minimum
incoming past. All intervals are rounded outwards on a grid
of mesh $10^{-64}$. The prefix matrix applied to the new tail
interval bounds the whole arm.

For full arm intervals $I_x,I_y$ the possible translation lies
in $(I_x-x_0)\cap(y_0-I_y)$, again rounded outwards. Discard
empty intersections. Otherwise refine the wider arm in all
possible ways until the intersection has length strictly less
than $N^{-2}$ with $N=10^8$. At most one rational with
denominator at most $N$ belongs to such an interval.

The program brackets its midpoint by reduced fractions $a/b,c/d$
of denominator at most $N$ with $|ad-bc|=1,\ b+d>N$, or
finds the exact midpoint of denominator at most $N$.
All these conditions are checked directly. In the bracket case
any fraction strictly between the endpoints has denominator
at least $b+d$, by the unimodular change of basis. Thus testing
the endpoints suffices. In the exact case the midpoint itself
is the only candidate.

This gives [23,575 nonzero translations](rational.txt) after
169,218 midpoint tests. The same quadratic digit check rejects
each by position 38 at latest. Both programs fail on any
indeterminate rejection, including one where no bad digit is
seen in 100 places on either arm. A nonzero translation qualifying
as a representation has not been found.
