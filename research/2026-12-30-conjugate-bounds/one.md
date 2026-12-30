# An odd tie with no other group of marks

Keep $4<a<b$, $b\notin L$ and the actual gap $(a,b)$.
Suppose first that the [transition count](width.md) is $K=1$.
In particular no orbit of height $b$ can lead to a second such
orbit even by an unmarked path. Use the infinite and stopped
pairs $D_b(r),P(r)$ of [the scale estimate](scales.md).
Distances between fraction pairs use the maximum norm.

**Description.** There is a fixed finite list of centered pairs,
and possibly finitely many sequences of pairs converging to tied
ones in that list, with the following properties.

1. Every pair in $D_b(r)$ or $P(r)$ is within $O(r)$ of a listed
   pair or of a term of a sequence. The fixed list is in $D_b(0)$.
2. For rational $b$ the sequences also belong to $D_b(0)$.
   This gives a description of the entire exact fiber up to
   inclusion of finitely many initial terms in the fixed list.
   In particular the distance to $D_b(0)$ is $O(r)$.
3. For irrational $b$ the sequences are at distances
   $\asymp z_n$ from their respective limits, with
   $z_n=\lambda^{-2n}$, $\lambda>1$ fixed per sequence.
   Their maxima at the indicated center are $b+\Theta(z_n^2)$.
   Only terms with $z_n^2\ll r$ are needed for the approximation.
   Thus the distance to $D_b(0)$ is $O(\sqrt r)$. It is $O(r)$
   if there are no such sequences. Otherwise order $\sqrt r$
   is achieved for every sufficiently small $r$ as the maximum
   distance of a pair of $D_b(r)$ from $D_b(0)$.

The sequences in either case have explicit fractional-linear
coordinates in $z_n$. A possible sequence requires an odd tie.
This statement does not assert existence of either type.
The local calculation below works even without $K=1$ if all
marks stay in a prescribed bounded interval around the center.

## Reduction to a fixed center

With $K=1$ the [grouping lemma](width.md#compactness-at-widely-separated-marks)
puts all marks of $D_b(r)$ within a fixed distance $M$ of zero.
For stopped pairs discard the terminal collars used there.
On each arm, inside the long unmarked part up to the collar, follow
a repeated vertex into an unmarked infinite continuation, retaining
all but a bounded number of digits before the original stop.
This costs $O(r)$ at each fixed position and for the two fractions
by the continuant estimates. All remaining windows far out are
unmarked. We obtain a pair of $D_b(Cr)$, which suffices.

Take any limit of approximate centered words. It has $h_0=b$
and one or two maxima. If only one, near this fixed word every
other height has uniform slack, since only a fixed set of positions
can be marked. Independent substitutions of the two arms between
the limit and any of the approximants preserve the central windows
and all distant windows are copied. Neither fraction at 0 can
decrease strictly, since that alone would put the maximum in the
gap. This gives $O(r)$ distance to the limit. If a second maximum
is at even distance, decreasing either fraction alone strictly
lowers **both** heights, again impossible. This proves the same
bound and isolates each such word among the exact words with
these bounded marks.

There are only finitely many tied limits by
[the arithmetic test](arithmetic.md#two-peaks). Reflect so that
the centers of an odd tie are $0,j$, $j>0$. In a sufficiently
small neighborhood all other sites have uniform slack and the
intervening digits are fixed. In the notation of that test write
$U$ for the common exterior quantity and $U-p,U-q$ for its two
perturbations on the left and right respectively. We temporarily
use $p,q$ for **decreases**, not matrix entries. Put
$\beta=1/(s^2 U^2)\in(0,1)$. Then
$$
     h_0-b=-p+f(q),\qquad h_j-b=-q+f(p),\qquad
     f(v)=\frac{\beta v}{1-v/U}.                                \tag{11}
$$
We have $|h_0-b|\le r$ and $h_j-b\le r$.
Either $|p|+|q|\ll r$, or both decreases are positive, $p/q$
lies in a small fixed neighborhood of $\beta$ and $h_j-b\le-cq$
for some $c>0$. Indeed $p=f(q)+O(r)$ and
$-q+f(f(q))=-(1-\beta^2)q+O(q^2)$. Take the original neighborhood
small, then the comparison threshold for $|q|/r$ large.

## Two independent extreme choices

In the second case, record the first differing digit in each
exterior arm and retain a fixed number $B$ of further digits there.
Allow all unmarked continuations from the resulting states.
Agreement through the first differing digit and $B$ more makes
each decrease vary by at most $C\,2^{-B}$ times itself. Indeed
the digit separation for bounded tails gives a fixed lower
bound at the first difference and the derivative through the
common prefix is between one quarter and one times the inverse
continuant square. Increase $B$ so that $h_j<b$ still holds for
**all** such continuations, using (11). Take first deviations
sufficiently far from zero that the other old heights with slack
remain below $b$ as well. Distant windows already had to be
unmarked, and the choices on the two sides are independent.

Take the largest possible $p_*$ and the smallest possible $q_*$
in these two families. This uses alternating lexicographic
extrema in the finite unmarked graph. At these choices $h_0$
must still be at least $b$ by the gap. Hence
$$
          0\le -p_*+f(q_*)\le r,\qquad
             0\le p_*-p\ll r,\quad 0\le q-q_*\ll r .              \tag{12}
$$
The latter bounds use $f'$ bounded below near 0. This replaces
the two arbitrary continuations by two discrete choices of
periodic ends with only $O(r)$ cost.

## A common multiplier and the order of the error

Both original exterior fractions are rational translates of $U$.
Their periodic ends therefore belong to the same real quadratic
field as $U$. Use even powers of the period matrices so that
each is positive with determinant 1. The eigenvalue exceeding
one is a totally positive quadratic unit of norm 1 in that field,
as follows by acting on the fixed irrational direction.
Two such units have positive powers in common. Indeed the logs
of all totally positive units of norm 1 form an additive subgroup
discrete on bounded intervals, since the trace $v+1/v$ is an
integer and is bounded there. A nontrivial discrete subgroup of
the line is cyclic. Use common powers with eigenvalue $\lambda>1$.

Write the first differing position on each side by the number
of whole blocks of this kind after a fixed head and a position
within the next block. The two counts differ by a bounded amount:
a first deviation after $n$ such blocks costs $\asymp\lambda^{-2n}$
by digit separation, while $p,q$ are comparable. Absorb the
bounded excess in the respective terminal pieces and use the
smaller common count $n$. There are only finitely many remaining
choices of phase, differing digit, $B$ further digits and extreme
tail. Indeed the graph remembers only $2k$ digits, and the
parity does not depend on $n$. Every such pattern which occurs
arbitrarily far out can use all sufficiently large $n$. The
repeated part belongs to the unmarked period and the end
states and first differences are unchanged.

Conjugate the repeated projectivity on each side by its fixed
head and the rational addition in $U$. Its two fixed points
are $U,U'$ and its multiplier at $U$ is $\lambda^{-2}$.
Taking the coordinate $(w-U)/(w-U')$ gives multiplication
by this scalar. Thus, with $D=U-U'$, $z=\lambda^{-2n}$, there
are nonzero constants $P,Q_0$ per pattern with
$$
          p_*=\frac{DPz}{1+Pz},\qquad
          q_*=\frac{DQ_0z}{1+Q_0z}.
$$
The repelling fixed point cannot be the starting value, by
convergence to $U$, and the attracting fixed point would give no
difference. With $\alpha=U'/U$,
$$
  -p_*+f(q_*)=
 \frac{Dz\{\beta Q_0-P+(\beta-\alpha)P Q_0z\}}
             {(1+Pz)(1+\alpha Q_0z)} .                           \tag{13}
$$

A nonzero leading term of degree one in (13) costs $z\ll r$,
so the original tied point suffices. For a vanishing linear term
we have $P=\beta Q_0$ and $h_j-b$ is strictly negative of order
$z$ for large $n$. The quadratic coefficient has the sign of
$D(\beta-\alpha)$. A negative sign is impossible by the gap.
A positive sign gives $h_0-b\asymp z^2$ with $h_0$ the maximum.
Finally $\alpha=\beta$ holds exactly for rational $b$, since
then $U'=1/(s^2 U)$ from the quadratic equation and conversely
$U+U'=b$ in that case. Here the expression vanishes identically
and the extreme choices give exact singly peaked words.

Using (12) proves the asserted approximation. To make the finite
cover argument precise, work first in a small fixed neighborhood
of each tie as above. Outside slightly smaller neighborhoods the
remaining exact words are a compact set of isolated points and
therefore finite. A finite subcover by the neighborhoods just
analyzed covers all approximate words for sufficiently small $r$,
by compactness. In the rational case one may also take $r=0$ in
the local calculation for exact words other than the limiting tie.
In the irrational case the exact fiber is finite. If a positive
quadratic pattern occurs arbitrarily far out, its extreme choices
work for every large $n$ as explained above. Taking $z_n$ a
sufficiently small constant times $\sqrt r$ up to the fixed
geometric ratio gives the matching lower bound on the maximum
distance.

## Another necessary condition for a quadratic pattern

If $b$ is irrational, a pattern with $\beta Q_0=P$ requires both
extreme terminal tails to lie in the quadratic field of $U$.
They are quadratic by finite greedy choice. If one belongs to
the field of $U$ then so must the other, by the equality and
the invertible transformations giving $P,Q_0$. Suppose neither
does. Write $P=-(W-U)/(W-U')$ for $W$ a rational
projective image of the first extreme terminal tail, and use
$V$ for the analogous second image giving $Q_0$. A rational
pole cannot occur at an irrational terminal tail. The equation
$$
               \frac{W-U}{W-U'}=
                  \beta\frac{V-U}{V-U'}
$$
is a fractional-linear equation taking $V$ to $W$. Its representing
matrix over the field of $U$ fixes $U,U'$ and has multiplier
$\beta$. If $V$ lies outside that field, conjugating $U$ while
fixing $V$ sends the two ratios to their reciprocals **when
$W$ is fixed as well**. This forces $\beta\beta'=1$, impossible
since $\lambda_0=s^2 U U'\ne\pm1$ by (2)–(3), and
$\beta\beta'=1/\lambda_0^2$. When $W$ is sent to its conjugate
instead, the same calculation gives
$$
 \frac{W'-U}{W'-U'}=
        \frac{1}{\beta\beta'}\frac{W-U}{W-U'} .
$$
Conjugate this identity by the automorphism fixing $U$ and
interchanging $W,W'$. This exists for distinct quadratic fields.
It gives $(\beta\beta')^2=1$, again impossible. All ratios here
are finite and nonzero in the outside-field case. This proves
the condition.
