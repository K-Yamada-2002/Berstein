# Inserting constant digits on both arms

We use the [fixed-prefix recurrence](../2026-12-28-projective/cover.md)
with its original six walls. Here all pairs of initial words are fixed
in full before entering that recurrence.

## The common algebra

For $d=1$ or $3$ let $z$ be the positive fixed point of $F_d$,
$\rho=z^2$, $D(w)=(w-z)/(w+1/z)$. Then $D F_d=-\rho D$.
In particular with $r=(-\rho)^n$ the matrix
$$
 E(r)=\operatorname{adj}(D)\operatorname{diag}(r,1)D
$$
is a positive multiple of the matrix of $F_d^n$. Indeed this holds
at $n=0,1$ and products agree up to powers of $\det D>0$.
The center of an insertion has the form $T_0=3+F_a(z)+F_b(z)$,
with both $a,b$ odd in length. Use $n$ copies of $d$ on both sides,
then the two additional words $x,y$ in the template.
The first field `B` interchanges the heads, before using $x,y$ in
the listed order. A dash means the empty word. The remaining
columns give the row and band limits.

The target is $T_0-rs$ with $s>0$ for all insertions of 3s and on
the left for 1s. Use $T_0+rs$ on the right for 1s. Only even $n$
are used for 1s. In the six walls of the old entry check replace
the two prefix matrices by
$$
 F_a E(r)F_x,\qquad F_b E(r)F_y.
$$
The sign factor of the first arm is taken as $(-1)^{|a|+|x|}$.
The actual additional sign is $(-1)^n$, so each resulting expression
must have the sign of $r$. The combined parity of the two arms is
independent of $n$. The final labels are read from $d^4x,d^4y$.

Each wall is a polynomial of degree at most three in $r$, affine
in $s$, since it is bilinear in the two matrices and affine in
the target. It vanishes at $r=0$. [thirds.py](thirds.py) checks
this and recovers the coefficients from $0,1,-1,2$ in the exact
quadratic field. After division by $r$ the remaining expression is
$p(s)+rq(s)+r^2 h(s)$. For $n\ge N$, use the four corners for
$r\in[-\rho^N,\rho^N]$ and $r^2\in[0,\rho^{2N}]$ independently.
When $d=1$, use $r\in[0,\rho^N]$ instead. The 24 strict affine
tests give an open interval for $s$. In each file the intervals
overlap in decreasing order of their lower ends. If the resulting
range contains $(l,h)$ with $\rho^2 h>l>0$, successive scales
of the same parity overlap. This proves coverage down to the center,
where the two constant tails themselves suffice.

## Three centers with 3s

The table lists $a,b$ read outwards, $N=4$, and two different
bounds. The first suffices to **include a neighborhood** of the
center. Under the second the **center itself** has a unique
representation up to reflection. The interval endpoints checked
on both sides are in the [coverage table](README.md#coverage).

| Index | $a$ | $b$ | Inclusion | Uniqueness |
|---|---|---|---:|---:|
| 0 | `121322112` | `131113213` | 4.42789 | 4.427946 |
| 1 | `1213221132133` | `131113212221311` | 4.4279434 | 4.427943522 |
| 2 | `12132211321212133` | `13111321222122223` | 4.42794351681 | 4.42794351755 |

For every 3 in the heads, [guard](thirds.py) takes full tail
hulls after $a3^4,b3^4$. Every inserted 3 has a neighbor 3 and
height at most $3+4/13+4/5$. For the extra template words and
the first two free letters, enumerate six permitted free letters
and use $J=[1/4,4/5]$ at both ends of the resulting window starting
with four 3s. For all subsequent free 3s their centered five digits
are legal. Maximizing over those legal windows gives $1165/266<4.38$.
Every position with digit below 3 has height below 4. The constant
tails at the center satisfy the same bounds. [upper.py](upper.py)
checks all these inequalities, and the inequalities for both reaches
$T_0-\rho^4 h$ and $T_0+\rho^5 h$.

### Exclusion of other representations

[lower.py](lower.py) appends one digit to each arm, retaining a
lexicographically ordered pair by reflection. For a word $w$ take
the interval $F_w(J)$. For a central or any other height use the sum
of the two such intervals on the known sides, plus the current digit.
Discard a pair only if the target is outside the central interval or
a noncentral 3 has lower endpoint above the specified uniqueness
bound. There is no restriction on ternary words in this search.
The reduction to three digits is [proved separately](README.md#reduction-to-three-digits).
At depths $15,23,27$ respectively, $1,3,5$ surviving pairs all
start with $a3^4,b3^4$.

The exact displacement after $m$ constant digits and then a tail $w$
is, for any odd head $a$ with bottom row $(u,v)$,
$$
 F_a F_d^m(w)-F_a(z)
 =-c_a\,\frac{(-\rho)^m D(w)}{1+\omega_a(-\rho)^mD(w)},\quad
 c_a=\frac{z+1/z}{(uz+v)^2},\quad
 \omega_a=\frac{u/z-v}{uz+v}. \tag{1}
$$
This follows by solving for $D^{-1}$ and using $\det F_a=-1$.

For a first departure from 3 after $m\ge4$, enumerate the first
four tail digits with initial digit 1 or 2. Prepend four 3s and
use the lower test for every 3 in the resulting word at the largest
of the three uniqueness bounds. There are 52 survivors. Taking
the extremes of $D(F_w(J))$ over them gives $0<L\le D\le U<1$.
For each head put
$$
 l_a=\frac{c_a L}{1+|\omega_a|\rho^4 U},\qquad
 h_a=\frac{c_a U}{1-|\omega_a|\rho^4 U}.
$$
The absolute displacement is between $l_a\rho^m$ and $h_a\rho^m$.
The exact comparisons give
$\rho\max(h_a,h_b)<\min(l_a,l_b)$ for each pair. Cancellation of
two nonzero displacements would require opposite parities, hence
different indices, impossible by these comparisons. One nonzero
displacement cannot cancel zero. This proves uniqueness at each
center.

In particular the minimum $m(T_0)$ at each of the three centers is
the exact value $3+F_{13a}(z)+F_{b'}(z)$, where $b=13b'$.
The checker compares every 3 in the two heads and uses the simple
neighbor bound on the two constant tails. The values are about
$4.42788906859483$, $4.42794337788527$, $4.42794351680608$ in
index order. The rational parts and coefficients of $\sqrt{13}$
are in [entries.json](entries.json).

## The center with 1s

Take the two heads $A,B$ of the [theorem](README.md#theorem), $d=1$
and $N=6$. The left has one template and the right has nine.
The same interval calculation with even $n$ gives $\rho^2 h>l$
on both sides and strict reach across the two specified joins.
For every head position other than the mark and $+2$, use full
hulls after $A1^6,B1^6$. Each of the additional words is legal
after `1111`. Thus every 3 beyond the runs has a legal five-letter
window, including the first such 3. All bounds just described are
below $4.38$. The [remaining position](peak.md) is the crucial one.
