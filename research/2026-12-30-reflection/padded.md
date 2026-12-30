# Terminating a low-parity ray

Let
$$
 4.1<b\le4.312,\qquad \epsilon=10^{-4},\qquad
 h_j=d_j+[0;d_{j-1},d_{j-2},\ldots]+[0;d_{j+1},d_{j+2},\ldots],
 \qquad H=\sup_j h_j .
$$
All words are bilateral on positive integer digits unless stated
otherwise. $H<b$ forces digits from 1 to 3, since it first excludes
digits above 4, then every 4 by $4+2/5$.

**Termination lemma.** Suppose $H<b$ and on the right ray
$\limsup_{n\to\infty} h_{2n+e}\le b-\epsilon$ for **one**
$e\in\{0,1\}$. Then we can keep the entire past up to any prescribed
position and end the word with all 2s, still with $H<b$.
The only possible failures are the two **globally periodic** orbits
of `113` and `11113113`. The reflected statement holds on the left.
There is no bound on how long the extra connecting word must be.

## Alternatives from the earlier table

Call the positions of parity $e$ color A, the others B.
The [334-period reduction](../2026-12-28-parity/table.md)
uses an upper bound $b$ at B, $b-\epsilon$ at A and only needs
the corresponding one-sided limsups. In this direction either

1. arbitrarily far out we can change an A digit upwards or a B
   digit downwards, add a suitable word of at most three
   digits and end with all 3s, with the strict bounds of the test, or
2. the ray is eventually a repetition from the
   [table](../2026-12-28-parity/periods.txt), starting at A, and
   $Db$ belongs to the corresponding integer-ended closed interval
   $[l,h]$, $D=2^{60}$.

In the first case the new positions and the affected earlier A
positions far out have strict upper bound less than $b$, and the
earlier B heights decrease. To recall the margin argument, the
table uses $E=\lfloor D\epsilon\rfloor$ and strict comparisons
of diameters and changes to $E$, or direct upper bounds strictly
less than $Db$. The finite list of local tests gives uniform slack
even using a limsup. All positions before a fixed initial part of
the ray have the original strict uniform margin $b-H$, and their
changes tend uniformly to zero as the cut moves out. Hence
$H_{\rm new}<b$. A long enough run of 3s can then switch directly
to all 2s. At the late 3s the past starts with many 3s and the right
fraction starts with a 2 or 3, giving height below 4. The earlier
positions converge uniformly to the unmodified all-3 ending.

## Direct cuts in both directions at 331 periods

In the second case let $p$ be the table period, indexed from zero
at A, and $m$ its periodic maximum. The [period check](../2026-12-28-parity/cycles_parity.py)
gives $m=\sqrt{\Delta}/f$, with $\Delta=(\operatorname{tr}M_p)^2-4$
and $f$ the minimum upper-right entry of the matrices of rotations
beginning at A. The minimum on A is no larger than on B. Hence
**all** periodic heights are at most $b-\epsilon$.
In particular
$$
       L=\max\big(l,\lfloor D\sqrt{\Delta}/f\rfloor+E\big)\le Db .
$$

For every row except the three with equal parity maxima the
[check](checks.py) finds a phase at which one can change directly
to infinite 2s, with **each** height strictly below $m$, even if
one uses $m$ itself as ceiling. The same holds for the reverse
period. This includes 59 rows of length greater than 16.
The supremum of the resulting one-sided change is still $m$,
by convergence on the unchanged periodic side.

Here is the verification of [the 331 pairs of phases](ends.txt).

* Use $p$ first. The phase $i$ is indexed from zero with the
  first digit of $p$ at A. Change the digit $p_i$ to 2 in the
  direction lowering all earlier A heights. Take $w$ to be
  three full periods followed by the first $i$ digits of the
  next period. Set $z=w2^{32}$, with the exponent here denoting
  repetition. Use the old outward enclosure
  $I(r)\supset D F_r([5/19,19/24])$, where $F_d(x)=1/(d+x)$.
  For each 3 at a position $j$ of the last $|p|$ digits of $w$
  check
  $$
       3D+\max I((z_{<j})^{\rm rev})+\max I(z_{>j})
                       <\lfloor D\sqrt{\Delta}/f\rfloor .
  $$
  Digits 1 and 2 have heights less than 4 and $4D$ also passes.
* At each older position the modified right arm is obtained from
  the most recent arm at its phase by iterating an increasing
  full-period map with the old positive fixed point. The new
  value is strictly between the old fixed point and the most
  recent value. This follows from even length and strict
  contraction on the invariant interval. Equality to the fixed
  point is impossible by uniqueness of the digits. The left arm
  is unchanged. Thus the strict bound holds at every older site.
* Repeat with the period read backwards, starting at the same
  color. In the output the period is followed by a phase and
  upper bound in each of these two directions, then the common
  lower bound on $Dm$. For the reverse phase use the least even
  rotation of $p_0p_{|p|-1}\ldots p_1$. The least integer
  difference between the lower and either upper bound is 23,
  for `112231321131123132211131131131`.

A separate [integer check](radicals.py) uses complete quotient
matrices $\left(\begin{smallmatrix}d&1\\1&0\end{smallmatrix}\right)$.
For a rotation beginning at the site under test write
$\left(\begin{smallmatrix}A&B\\ C&D_0\end{smallmatrix}\right)$
for the product. Its positive fixed point is the old complete
quotient, so the past fraction is
$(D_0-A+\sqrt{\Delta})/(2C)$ and $m=\sqrt{\Delta}/\min C$.
For the digits strictly between this position and the first
replacement take the corresponding product
$\left(\begin{smallmatrix}a&b_0\\c&d\end{smallmatrix}\right)$.
The new future fraction is $(cr+d)/(ar+b_0)$ with
$r=1+\sqrt2$. Clearing positive denominators reduces the comparison
to the sign of $U+V\sqrt2$ with $U,V\in\mathbb Q(\sqrt\Delta)$.
If the signs differ use $U^2-2V^2$ and the sign of $U$.
This verifies all 8,704 positions in the last complete periods,
including digits 1 and 2, independently of the interval estimates.

To use this in an eventually periodic ray, move the cut out along
the chosen phase. Split the unchanged stretch of period approximately
halfway. On the earlier side all heights are uniformly close to
the given word, on the later side uniformly close to the modified
periodic word. Both have strict margins below $b$.

Using the two cuts at the ends of a long periodic middle also gives
finite words padded by 2s with maxima **strictly below** $m$ tending
to $m$. At the old maxima both changes are decreases. At nonmaximal
phases each one-sided test leaves a uniform margin by convergence
to the old periodic values. The more distant cut changes those
heights by a uniformly vanishing amount. This is the
[two-sided descent argument](../2026-12-28-departures/descent.md).
For the rows with $m>4.082$ this gives accumulation in $S$ from
below by the [padded characterization](../2026-12-28-components/refinement.md).

## The three ties

The table rows `113113`, `11113113`, `11131131` represent the two
orbits in the lemma. Each is a rotation of its reverse. If a word
is eventually one of them on the right but is not globally that
periodic word, reading back from the right gives a departure from
the same periodic orbit with cost at most $H$. Choose
$\max(4.1,H)\le t<b$. By [equality of padded and unrestricted
departure thresholds](../2026-12-28-departures/README.md#departure-costs-also-above-the-periodic-height)
for periods of length at most 16, a departure to an all-2 ending
exists with height strictly below $b$. Use it at the matching phase
arbitrarily far out, with the same two-margin argument. This proves
the lemma. Even for the globally periodic word, a departure below
$b$ in either direction implies termination in both.

If both outward rays have the limsup property, a nonperiodic
word can be terminated on both sides. Terminate one side and
then the other, since changing one side does not change the opposite
limsup. The exceptional periodic words cannot be created at the
intermediate step because the first side already ends in all 2s.
