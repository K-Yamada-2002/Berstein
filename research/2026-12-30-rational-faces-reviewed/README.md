# Algebraic restrictions on contacts and affine gap endpoints

Independent rederivation of part of [owner PR #152 at 3f01b9a701ab1d70470953ab11d536ca030edd75](https://github.com/K-Yamada-2002/Berstein/tree/3f01b9a701ab1d70470953ab11d536ca030edd75/research/2026-12-30-rational-faces).
The languages cp35 and nine are the already audited 41- and 9-banned-word
languages, at their all-2 state. Let K denote the compact forward
tail set. The following are restrictions on this projection problem,
not on all M or L, and they do not prove H.

## Exact endpoint classification

On a finite cylinder the fractional-linear prefix is strictly
monotone. Thus the extrema are given by alternating greedy choices
of the least or greatest available digit. The independent
`endpoints.py` constructs the literal prefix-suffix automaton,
trims contexts without an infinite future, checks connectivity,
and follows both parities at every state. Its two eventual
periods, at the phase corresponding to a maximum, are

* A = 231113, H_A=(-8+2 sqrt(26))/5;
* B = 1333, H_B=(-33+sqrt(2805))/26.

All cylinder endpoints and all finite gap endpoints have the
form x=F_w(H_T), T=A or B. At a maximum the length of w is even
and at a minimum it is odd; remove complete final repetitions of
the corresponding even period. Write X for the conjugate and
D_x=x-X. The matrix inversion formula
`F_w(H)-F_w(H') = det(M_w)(H-H')/((cH+d)(cH'+d))`
gives the sign of the conjugate difference.

For a finite sufficient check, take the anchor states at which the
greedy maximum repeats exactly the chosen period, close their
preimages under the whole period, and enumerate all shorter
suffixes with a nonempty preimage. At length seven the script
checks from every possible initial state that the shortened
suffix s has c_s H'_T+d_s<0 and 0<F_s(H'_T)<1. Prepending a digit
then keeps both conjugates in (0,1) and reverses their difference
sign. Every longer shortened word inherits this comparison.
At lengths 0 through 6 check all eligible words from the hub.
This is an exhaustive argument, not a depth truncation of the
possible endpoints.

The 128/20 state graphs independently give the same lists of
20 far conjugates (|X|>1), and the same four exceptions to
D_x<0 at maxima. Every minimum has D_x>0. The four exceptions
are A with w empty or 1113 (D_x=4 sqrt(26)/5), and B with
w empty or 33 (D_x=sqrt(2805)/13). All exceptional maximum
conjugates are below -3.3. The largest positive D_x at a minimum
in field A is sqrt(26)/2, and in field B every minimum has
D_x<9/5. The largest -D_x at a nonexceptional maximum is
sqrt(2805)/15, attained at B with w=12; all remaining
nonexceptional maxima have -D_x<3. For |X|<1, |D_x|<9/5
since x lies in (1/4,4/5). The exact receipts include each far
conjugate's difference and the full state/suffix census,
using Fraction arithmetic in the individual quadratic fields.

## No rational gap endpoints in these affine slices

For two copies of either language (also the mixed case), let K1,K2 be
the root sets and lambda>0 rational. Every finite endpoint of a
complementary interval of K2-lambda*K1 is irrational when
5/8<lambda<8/5. Every such endpoint of K2+lambda*K1 is irrational
when 13/15<lambda<15/13; its lower endpoints with a left gap are
irrational for all positive rational lambda. These statements
include the outer extrema, and each irrational endpoint generates
one of Q(sqrt(26)), Q(sqrt(2805)), or their compositum.

Indeed an endpoint must have a representation y±lambda*x with
both coordinates endpoints: hold each coordinate fixed, and a
one-sided gap forces the respective extremum on a sufficiently
short cylinder. Orientations are opposite for subtraction, equal
for addition. A rational combination requires the same quadratic
field, and conjugating requires D_y±lambda*D_x=0. In subtraction,
after interchanging and inverting lambda if needed, x is a
maximum, y minimum; hence x is one of the four exceptions.
For A the ratio D_y/D_x≤5/8, and for B it is even smaller
because D_y<9/5 and D_x>4. In addition two minima cannot
cancel; for two maxima exactly one is exceptional, and their
opposite-sign difference ratio is bounded above by
(sqrt(2805)/15)/(sqrt(2805)/13)=13/15.
The exceptional B magnitude is less than A's, checked by
squaring the two positive numbers. Interchanging gives the
reciprocal bounds. Different fields never produce a rational
linear combination since their radical coefficients are nonzero.

The thresholds are sharp for endpoint *pairs* only:
F_31113(H_A)-(5/8)H_A=0 and F_12(H_B)+(13/15)H_B=7/5,
checked exactly. No assertion that these are actual gaps.

Corollary: a rational point in either stipulated compact
sum/difference cannot be isolated or be the endpoint of a positive
gap. If it is a boundary point, infinitely many distinct
complementary intervals must accumulate there; otherwise a
finite list of gaps would include one whose endpoint is that point.
It need not be an interior point.

## Projective incidences: the part independent of vertex splitting

Use the trace chart g_z(x)=((1+t)x+u)/(1-t+vx),
||z||²=2t²+u²+v²<1/4. For an opposed endpoint pair g_z(x)=y,
if x is outside any real coefficient field F containing t,u,v,
then y is outside too, and the quadratic extension F(x)=F(y)
forces g_z(X)=Y by conjugation. Reverse the map if necessary
so x is a maximum and y a minimum.

If |X|<1, order is preserved at x,X and gives the wrong sign of
the difference. If |Y|<1, order of the inverse implies x is an
exceptional maximum; then |X|>3.3 and the equation for X,Y yields
|Y-X|≤||z|| sqrt((X+Y)²/2+1+X²Y²). For a=|X|>3.3 the left
side is at least a-1, the square root at most
sqrt((a+1)²/2+1+a²). The inequality is impossible at norm <1/2
since 5a²-18a+5>0. Equality of |X| or |Y| with 1 is impossible.

Thus one need only check the sixteen far maxima against the four
far minima. The two linear equations Nz=b have rows
(x+y,1,-xy) and (X+Y,1,-XY), RHS y-x,Y-X and metric W=diag(2,1,1).
The closest solution is W^-1 N^T (N W^-1 N^T)^-1 b. The independent
directed-rational interval calculation `incidences.py` checks
all 64 pairs, excludes the 48 nonexceptional pairs at norm <1/2,
and obtains 16 lines, plus their inverses. It proves all 496
pairs of the 32 lines disjoint in the open chart: 442 by
nonzero determinant, 44 by exclusion of |v|<1/2 and 10 by the
norm at the only possible common point. In particular at most
one opposed contact is outside the map's coefficient field.
The first two norm floors at 20 decimals are
.15766029897310656815 and .20579830217101060485; all others
exceed .3. For rational maps the mixed-field pair attaining
the first minimum is unavailable, so no opposed rational map
can have norm below the second minimum.

A displacement component itself is an intersection of strict
affine halfspaces in this chart: at one disjoint map compact
separation gives a finite product cylinder partition of pairs
with constant sign; throughout a connected component this
sign cannot change. Conversely the corresponding endpoint
inequalities make every pair disjoint and define a convex
set in the chart. At a boundary of this component contacts
must be opposed endpoints, being the extrema of their cylinder
pair's weak sign inequality. Hence a point on such a boundary
with two or more contacts has one pair in its coefficient field.
A vertex determined by three independent contact planes has
coefficients in the compositum and contains either quadratic
field, so the coefficient field is one of the three above.
No rational map at norm <.20579830217101060485 lies on the
boundary of a single displacement component. This need not
hold for limits of different components. The owner's stronger
vertex-density and attainment statements use additional splitting
arguments and are not certified in this package.

## Reproduce

Run from this directory:
```sh
python3 -BS endpoints.py ../2026-12-29-rational-contact-audit/cp35-bans.json | cmp - endpoints.json
python3 -BS incidences.py endpoints.json | cmp - incidences.json
```
The independent endpoint test used 3.689s CPU (4.267s wall), and
all directed incidence comparisons used under two seconds. No paid
compute, new spectral interval, gap, or Lean formalization.
