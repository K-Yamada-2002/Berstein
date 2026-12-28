# Exact equation, approximate guards

Throughout the proof constants can depend on $q$ and the finite
alphabet. They never depend on a pair of scales $R,r$. Take
$A\ge1$ bounding all digits and fix the central letter $a_0$.
There are only finitely many choices. We work on one branch
$q-a_0$ at a time. All logarithms are natural.

## 1. From a putative failure of the local bound to paths

For $F_w$ the composition of $f_a(u)=1/(a+u)$ in written order,
let $Q(w)$ be the bottom right matrix entry and set $Q(\emptyset)=1$.
On $[0,1]$ the absolute derivative is between
$1/(4Q(w)^2)$ and $1/Q(w)^2$, and
$$
           Q(u)Q(v)\le Q(uv)\le2Q(u)Q(v).
$$
Use the [balanced graph](../2026-12-25-general-rational-fiber/README.md#1-remaining-equation-and-exactly-balanced-policy)
with the full languages on the two arms, target $q-a_0$ and
$J=[1/(A+1),(A+1)/(A+2)]$. Digits of distinct values give
disjoint closed subintervals of $J$ with positive gaps.
At each step the state chooses the arm before a digit is read.
A digit determines the edge at that state. Infinite paths from
the root give precisely the pairs satisfying $h_0=q$, without
the other inequalities. For $A=1$ all the dimension claims are
immediate, so we can take $A\ge2$.

After $j$ edges write $u_j,v_j$ for the left and right words and
$$
            z_j=\log(Q(u_j)Q(v_j)),\qquad z_0=0 .
$$
The denominator ratio stays between $1/(2(A+1))$ and $2(A+1)$.
Both cylinder diameters are therefore comparable to $e^{-z_j}$.
For some $c,B>0$ we have, uniformly for $i\le j$,
$$
      c(j-i)-B\le z_j-z_i\le B(j-i),\qquad z_j\ge z_i.          \tag{3}
$$
Indeed a digit multiplies its denominator by at most $A+1$ and
any two additional digits on an arm multiply it by at least 2.
The two denominator multipliers between cuts $i,j$ are comparable
to each other and to $e^{(z_j-z_i)/2}$. Thus short words at the
end of a very long path do not gain a larger distortion constant.

Suppose there are scales $r\le R\le1$, $L=\log(R/r)\to\infty$,
at which the left side of (2) is at least $\exp(sL)$ with $s>0$.
We shall construct strict families of dimensions arbitrarily
close to $s$ from below. Passing to one central letter costs
a bounded factor after choosing a subsequence. Bounded $R/r$
cannot violate (2) up to a constant, since $x+y$ is within $r$
of a fixed sum.

The [proximity part of the graph proof](../2026-12-25-general-rational-fiber/README.md)
moves each pair by at most $C_0r$ to an exact-sum pair on those
two full alphabets. In the empty case there is positive separation,
so that case drops out. Write $b_i$ for the height at the digit
read at edge $i$ of the **projected** path, $i=1,2,\ldots$. It
is a noncentral site. For
$$
                        z_i\le\log(1/r)-\sqrt L
$$
we have
$$
                 D_i:=q-b_i+C_1 r e^{z_i}\ \ge0 .                \tag{4}
$$
Here and below $D_i$ is a scalar slack, distinguished by its index
from the sets $D_q(e)$. To check (4), a change before or at an
arm prefix of length $|u_i|$ or $|v_i|$ would require separation
at least $c_1e^{-z_i}$ by the first different digit and the
derivative bound. Thus the two pairs have these prefixes in common
for large $L$. The outward fractional remainder at that digit
changes by $O(re^{z_i})$ by inversion of the prefix. The inward
one uses unchanged digits and an opposite full arm differing by
$O(r)$. The original height is at most $q+r$. Choose $C_1$
once to cover all those errors.

Stop first at $z_j\ge\log(1/R)$, allowing $j=0$, and then just
before the first crossing above $\log(1/r)-\sqrt L$. The
offsets at the two stops from the indicated levels are bounded
by (3). At the first stop there are only boundedly many possible
prefixes. Distinct ones separate in at least one coordinate by
$\gg R$ at the first different edge, and both coordinates are
confined to intervals of size $O(R)$. This uses the exact sum
after projection. At the second stop one cylinder pair, with the
$C_0r$ error put back, costs at most $O(e^{2\sqrt L})$ balls of
radius $r$. Representatives may first be chosen from a maximal
$r$-separated sample, with the same bound on multiplicities by
area. There are $O(L)$ choices of the number of intervening edges.

We obtain a **common initial path to a cut $a$** and $M$ different
words of a common length $n$ following that path, one projected
infinite representative per word. With $b=a+n$ this gives
$$
  n\asymp L,\qquad \log M\ge sL-o(L),\qquad
  z_b-z_a=L-o(L),\qquad r e^{z_b}\le e^{-\sqrt L}.             \tag{5}
$$
Here $a$ can be arbitrarily large relative to $n$. The last estimate
applies to every representative. The notation $L$ for a logarithmic
length is local to these proof files.

## 2. Earlier constraints almost at equality

At a cut $0\le j\le b$ put
$$
       U_j=\min\big(\{1\}\cup\{D_i e^{z_j-z_i}:1\le i\le j\}\big).
                                                                    \tag{6}
$$
All the sites before $a$ are included, except the central one.
Fix any prefix of length $j$ and use the finite representative
sample through that prefix. If $U_j<e^{-K}$, the next
$m=\lfloor\alpha K\rfloor$ edges have at most **four** possibilities
among such samples for a fixed sufficiently small $\alpha>0$
and large $K$. We require $j+m\le b$.

Indeed take an edge $i\le j$ on one arm. Let $w$ be its arm prefix
through that edge, $v$ the same prefix without the last digit,
$d$ the digit just read, and $X$ the fractional tail after it.
With $v^*$ the reversal, the height is
$$
 b_i=d+X+F_{v^*a_0}(q-a_0-F_w(X)).
$$
On the interval between any two possible arguments, the inner
opposite-arm value remains in $J$. Both maps in the derivative
product have nonempty words, so the derivative is at least
$1-(1+\min J)^{-4}>0$. From the outer remainder after cut $j$
on this same arm to $X$ the absolute derivative is comparable
to $e^{z_i-z_j}$ by (3) and the continuant inequalities. Hence
$b_i$ is monotone in this remainder, with changes at least
$c_2 e^{z_i-z_j}$ times the change in the remainder.

The right side $q+C_1r e^{z_i}$ of the constraint is common to
the fixed prefix. Every sample satisfies the constraint. Thus
a sample making the corresponding term of (6) smaller than
$e^{-K}$ lies within $O(e^{-K})$ of the **largest or smallest**
remaining value on that arm among the full prefix sample.
There are two ends and two arms altogether, irrespective of
how many sites may give nearly sharp constraints. Within each
such group the other remainder is also confined to length
$O(e^{-K})$, by $x+y=q-a_0$ and the bounded denominator ratio.
By digit separation a first difference within the next $m$ digits
of either arm would give remainder separation at least
$c_3(A+1)^{-2m}$. Choose $2\alpha\log(A+1)<1$.
The fixed graph state then determines the next $m$ edges in
each group. This proves the assertion.
