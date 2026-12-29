# A band missed at unboundedly many scales

Write $F_d(z)=1/(d+z)$, $F_U$ for composition in reading order,
and $P_z(u)=u/(1+zu)$. Use $D$ and the graph in the
[statement](README.md). Put $s_*= (2\sqrt{26}-7)/5$. All
estimates here concern the two individual tail sets, with no
condition on the other positions of a two-sided sequence.

## Two exact dilations

The matrix of $V=323111$ is
$$
   \begin{pmatrix}16&25\\55&86\end{pmatrix}.
$$
It has determinant 1, eigenvalue $\Lambda=51+10\sqrt{26}$,
right eigenvector $(m,1)^\mathsf T$ and left eigenvector
$(s_*,1)$. Hence
$$
 P_{s_*}(F_V y)-P_{s_*}(m)
       =\Lambda^{-2}(P_{s_*}(y)-P_{s_*}(m)).
$$
Similarly $\alpha=\sqrt{2}-1$ gives
$$
 P_\alpha(F_2 x)-P_\alpha(\alpha)
       =-\alpha^2(P_\alpha(x)-P_\alpha(\alpha)).
$$

The V-loop starts at $j=0$. Before one copy finishes, there
are nine possible first departures. In each such cylinder
$$
                P_{s_*}(y)-P_{s_*}(m)>0.0000437.                 \tag{1}
$$
Thus $m$ is attained (repeat the loop) and is the strict
minimum. In fact any different coding leaves the loop after
some number of full copies and the factor of each is positive.

## Finite verification

[The checker](obstacle.py) first verifies the edges and the
matrix. Start all tail enclosures with $[1/4,4/5]$, invariant
for the three digit maps. Replace each enclosure by the convex
hull of the images of all its successors under their digit maps
46 times. All bounds are rational and only inclusion is needed.
Use integer square roots after multiplication of each radicand
by $10^{46}$ to enclose the two radicals to width $10^{-23}$.
On each cylinder use the two endpoints, ordering them again
after the Möbius map. To enclose
$$
               P_r(u)-P_r(v)=\frac{u-v}{(1+ru)(1+rv)}
$$
use monotonicity in $u$ and $v$. With those two fixed the
extremes are at the endpoints of the $r$ interval for either
sign of the numerator. These tests prove (1) for all nine
departures without using the minimum in the enclosure.

For $|r-\alpha|\le10^{-6}$ and
$$
    225.9\le t\le226.1,\qquad
    0.00006095\le e\le0.00006105
$$
exclude the simultaneous equation
$$
 P_r(x)-P_r(\alpha)
              +t(P_{s_*}(y)-P_{s_*}(m))+e=0.                    \tag{2}
$$
At each split keep all legal children of one side. In the
second difference the lower bound can be raised to 0 by (1).
Each leaf gives a strict sign over the full parameter box.
The [result](obstacle.json) has 25 internal nodes and 45 leaves,
maximal combined length 20. The two search limits cause rejection
of a certificate if reached.

[A second verification](direct.py) works directly with the
41 forbidden strings, starting from `222` and `111`. These are the
states at the two loop cuts. It is also enough that they are suffixes
of the actual pasts, since forgetting older digits only enlarges
the sets in the exclusion test. To bound a cylinder, extend its
address greedily by 38 digits at each extreme. Take the digit at
the appropriate end of the allowed list, with parity counted from
the beginning of the tail. A finite greedy word suffices even
without a live continuation. Any path that differs earlier is
ordered by that digit since the three images of $[1/4,4/5]$ are
disjoint and each digit reverses order. Evaluate backwards by
floor and ceiling at denominator $10^{21}$, and find the three
positive roots by integer bisection. Bound the numerator and
the two positive denominator factors of each difference separately.
This verifies (1) and (2) with 45 terminal pairs.

## Freedom of shape on the second arm

Take any $s\in[0,1]$, $A=1+(s-s_*)P_{s_*}(m)$, and
$n\ge1$. For *all*
$$
             T = A^2\Lambda^{2n} u,\qquad 225.95\le u\le226.05,
$$
the same interval of $e$ has $-e\notin D(r,s,T)$ for all
$|r-\alpha|\le10^{-6}$.
Indeed, with $z=P_{s_*}(y)-P_{s_*}(m)\ge0$ the second term at
the new parameters is
$$
       T(P_s(y)-P_s(m))=\frac{u\Lambda^{2n} z}{1+(s-s_*)z/A}.       \tag{3}
$$
Here $A>1/2$, $z<1$ and the denominator is positive and below
3. If $y$ leaves in the first $n$ copies of $V$, then (1)
gives $\Lambda^{2n}z>101^2\cdot0.0000437$, so (3) exceeds 1.
This rules out cancellation. Otherwise write $y=F_{V^n} w$,
$w\in K_j$. Now $\Lambda^{2n}z=P_{s_*}(w)-P_{s_*}(m)$ and
$|(s-s_*)z/A|<2/101^2$. Thus the coefficient of the difference
at $w$ lies strictly between $225.9$ and $226.1$, since
$$
 \frac{225.95}{1+2/101^2}>225.9,\qquad
 \frac{226.05}{1-2/101^2}<226.1.
$$
Apply (2). When $s=s_*$ no loss in $u$ is necessary, and
$n=0$ is also included directly by (2).

In particular these exclusions persist, for any fixed second
shape, on a positive lower density of scales in the $\log T$
coordinate. For example the lower density is at least
$\log(226.05/225.95)/(2\log\Lambda)$.
They leave open smaller radii and do not test unrestricted
representations of a prescribed Markov height.
