# A single integer matrix of determinant $7^k$ at each step

Use $K=K_o$ in a regular, symmetric language as in
[the relative test](balance.md#one-test-for-a-symmetric-language).
Write $J(x)=-1/x$, and use the trace chart and $A,B$ of
[the distance calculation](planes.md), in particular
$B=J A J^{-1}$ near the identity. We give a reduction using
only two loops and a quadratic fixed point. There is no
equidistribution theorem for large sets of matrices in this proof.
The stronger **dimension** of the opposite contact in the
[earlier simultaneous approximation](https://github.com/K-Yamada-2002/Berstein/blob/7e71e208e583f62939ff9da9588a8bcbe26754d9/research/2026-12-29-rational-contacts/jets.md)
is not needed.

## The sequence

Let $\rho=\sqrt2-1,\ \rho'=-1-\sqrt2$, and set
$$
        M=\begin{pmatrix}0&1\\1&2\end{pmatrix},\qquad
        P=2I+M,\qquad
        L=\frac1{\rho-\rho'}=\frac1{2\sqrt2}.
$$
Use words $U,V$ readable from $o$, both ending in digit 1 and
of the same parity of length, which can each be followed by
infinite twos. List the **ordered** pairs by total length and
then lexicographically by the strings, starting at index 1.
There are infinitely many pairs, already on binary digits.
Let
$$
  a=v_2(k),\qquad i(k)=2^a+
       \left(\frac{k/2^a-1}{2}\bmod 2^a\right),\qquad k\ge1 .
$$
Each index occurs on a full arithmetic progression. Use the
pair at index $i(k)$. Take the unique integer $j_k$ for which
$$
    \lambda_k=\left(\frac{3-\sqrt2}{3+\sqrt2}\right)^k
                       (1+\sqrt2)^{4j_k}
        \in ((1+\sqrt2)^{-2},(1+\sqrt2)^2).
$$
Define the single test matrix
$$
          G_k=J [V]P^k M^{-2j_k}[U]^{-1}J^{-1},
       \qquad J=\begin{pmatrix}0&-1\\1&0\end{pmatrix}.         \tag{14}
$$
Here brackets denote the digit matrix in reading order. The
matrix is integral, of determinant $7^k$ and primitive. Indeed
$P^2=6P-7I$, so $P^k$ is nonzero modulo 7, and all other factors
are integral unimodular. A common prime divisor would divide
the determinant. Both $M$ and $P$ fix $\rho,\rho'$. In particular
$$
              G_k(J F_U(\rho))=J F_V(\rho).
$$
Thus $G_k$ has an exact opposite contact, even with eventually
constant tails.

The ratio of $\log((3+\sqrt2)/(3-\sqrt2))$ and
$4\log(1+\sqrt2)$ is irrational. Indeed
$(3+\sqrt2)/(3-\sqrt2)=(11+6\sqrt2)/7$ has nonintegral trace
and is not an algebraic integer. If some positive power were
an algebraic integer then the number would be one too, by
substitution into a monic integer polynomial. This proves both
absence of ties in the definition of $j_k$ and irrationality.
On every index progression, $\lambda_k$ visits each nonempty
open subinterval of its range with **bounded gaps in $k$**.
Indeed the fractional logarithm is an irrational circle rotation
along the progression. Inverse images of an open arc under
nonnegative iterates cover the circle by density, and finitely
many suffice by compactness.

## Approximating opposite contacts

We prove that **every** open neighborhood of an
orientation-preserving projectivity in $B$ is visited by (14)
with bounded gaps, including when the neighborhood is very
small. No uniform bound on those gaps is asserted.

Conjugate by $J$ so the target projectivity $g$ has
$g(x)=y$ at $x,y\in K$. Write its expression near $x$ as
$$
                g(x+z)=y+D\,p_h(z),\qquad D>0 .
$$
For words $U,V$ in the list put
$$
 \begin{aligned}
      x_0&=F_U(\rho), & u&=F_U'(\rho),&
        l&=c_U/(q_U+c_U\rho),\\
      y_0&=F_V(\rho), & v&=F_V'(\rho),&
        r&=c_V/(q_V+c_V\rho).
 \end{aligned}
$$
We may choose a sequence of pairs in the list such that
$$
  x_0\to x,\quad y_0\to y,\quad u,v\to0,\quad v/u\to D,\quad
  l,r\to L_0\ne L .                                             \tag{15}
$$
First fix growing prefixes of $x,y$, then connectors to $o$ and,
if necessary, an extra 2 to make the parities equal. For each
stage take a large fixed $b$ tending to infinity with the stage.
Append $2^{2m}1^b$ on the first arm and $1^{2n+b}$ on the other.
Both can continue with infinite twos. The last $b$ ones force the
two pasts $c_W/q_W$ to approach the positive fixed point $\omega$
of $F_1$. Thus $L_0=\omega/(1+\omega\rho)$ differs from
$\rho/(1+\rho^2)=L$, since $\omega\ne\rho$. For this fixed stage
the ratio $v/u$ is asymptotic to
$C(1+\sqrt2)^{4m}\varphi^{-4n}$, $C>0$,
$\varphi=(1+\sqrt5)/2$. Use (4) and the positive leading term
calculation in [the two-loop argument](balance.md#transport-on-actual-paths)
with final column corresponding to $\rho$. Irrational rotation
chooses arbitrarily large $m,n$ so the ratio tends to $D$ as
the stages increase. Uniform contraction proves the rest of (15).

For $\lambda>0$ let $H_\lambda$ be the map fixing
$\rho,\rho'$ with derivative $\lambda$ at $\rho$. Equivalently
$$
     H_\lambda(\rho+z)=\rho+\lambda p_{(1-\lambda)L}(z).
$$
Since $P$ and $M$ have eigenvalues $3\pm\sqrt2$ and $1\pm\sqrt2$
respectively on the two eigenlines,
$P^k M^{-2j_k}$ acts as $H_{\lambda_k}$. Direct substitution gives
$$
 F_VH_\lambda F_U^{-1}(x_0+z)
       =y_0+\frac{v\lambda}{u}\,
           p_{(L-l+\lambda(r-L))/u}(z).
$$
For the approximating pair take
$$
                         \lambda=\frac{u h+l-L}{r-L}.
$$
The denominator stays bounded away from zero and $\lambda\to1$.
This fits the last coefficient **exactly** while the derivative
tends to $D$. Thus the real projectivities converge to $g$,
since the centered formulas depend continuously on all four
entries when the derivative has a nonzero limit. Fix one pair
close enough. A nonempty open interval of $\lambda$ in the
allowed range then works for the given neighborhood. Apply
the bounded-gap assertion on this fixed index progression and
conjugate back.

The distinct limiting past in (15) matters. Simply using long
trailing runs of 2s on both sides would make both $r-L$ and
$l-L$ small and the quotient argument invalid.

## The finite test and its infinite quantifiers

Fix $0<R<1/2$. For a matrix $(a,b;c,d)$ put
$$
       N(G)^2=\frac{2(a-d)^2+4b^2+4c^2}{(a+d)^2},
$$
and $N=\infty$ when the trace vanishes. This is the squared norm
after rescaling to trace two. Use **any** integers $n_k\to\infty$.
For each $k$:

1. If $N(G_k)\ge R$, do not reject.
2. Otherwise take all admissible paths of length $n_k$ from $o$
   and write $K[n_k]$ for the union of their images of $[1/4,4/5]$.
   Reject precisely when $G_k K[n_k]$ misses $K[n_k]$.

The denominator of the trace-normalized map stays positive on
$[1/4,4/5]$ in this range by Cauchy–Schwarz. Indeed
$1-t+vx\ge1-R\sqrt{1/2+x^2}>0$. All interval comparisons can be
performed by rational arithmetic when $R$ is rational. Instead
of computing $j_k$ by logarithms one can compare in
$\mathbb Q(\sqrt2)$, or normalize after each multiplication
by $P$ as described in [the replay](experiments.md).
The sets $K[n]$ are nested compact neighborhoods in the sense of
outer approximation and have intersection $K$ by uniform contraction.

For each such $R$ exactly one of the following holds.

* Every real projectivity in this open ball has a contact with $K$.
  There is **no** rejection at any step.
* There is a real displacement in the open ball.
  There are rejections with **bounded gaps** in $k$.

In the second case, (1) of [the duality proof](balance.md)
and conjugation by $J$ give a point of $B\setminus A$ inside
the ball. Indeed if $B\subset A$ there, then also $A\subset B$,
and the open-ball conclusion of [the chart proof](planes.md)
rules out the displacement. The chosen point misses the
forward set even with some **fixed finite** number $n$ of
prefix digits. Otherwise the nested compact outer tests give
a contact. This strict miss and the radius inequality persist
in an open neighborhood. That neighborhood is visited with
bounded gaps by (14), and eventually $n_k\ge n$. This proves
the alternative. The first case follows by inclusion.

Consequently the following are equivalent.

* (H).
* For some rational $R\in(0,1/2)$ no test rejects.
* For some such $R$ there are arbitrarily long runs without a
  rejection, counting steps outside the ball as nonrejections.
* For some such $R$ the lower density of rejected indices is zero.

Indeed (H) gives a neighborhood of contacts by
[the earlier identity criterion](https://github.com/K-Yamada-2002/Berstein/blob/7e71e208e583f62939ff9da9588a8bcbe26754d9/research/2026-12-28-boundary-fibers/criterion.md)
or directly by (3) with genuine real neighborhoods in the
[identity argument](balance.md#a-contact-in-the-opposite-variable-forces-one-in-this-variable).
Conversely a real ball of contacts gives (H) using the
coordinates (3) near identical shapes. A set with bounded gaps
has positive lower density.

The infimum of radii at which the second case holds, capped
at $1/2$, therefore equals the running infimum of $N(G_k)$
over the rejected indices in the $1/2$-ball, with the same cap,
also after deleting any finite initial segment. Nothing here
computes a bound for the first rejected index in terms of $R$
alone. The sequence is chosen for the proof of equivalence.
It can visit a particular neighborhood extremely rarely.

## Two parameter intervals with infinitely many rejections

For odd $k$ the index is 1 and $U=V=$ `1`. Write
$W=M-I$ so $W^2=2I$, and $P^k M^{-2j_k}=aI+bW$.
Then $t=b/a$ satisfies $|t|<1/2$ by normalization. Indeed the
derivative at $\rho$ is
$(1-\sqrt2t)/(1+\sqrt2t)$. Conjugating as in (14), using
$[1]^{-1}W[1]=(0,2;1,0)$ in row order, gives
$$
          G_k(x)=\frac{x-2t}{1-tx},\qquad N(G_k)=\sqrt5\,|t|.
$$
Consequently a contact requires $t=(x-y)/(2-xy)$ for some
$x,y\in K$. This condition fails for **every** $|t|$ in either
of the two closed intervals
$$
              [.215485,.216939],\qquad [.145002,.145010] ,
$$
for both cp35 and the nine-word graph. [The rational check](https://github.com/K-Yamada-2002/Berstein/blob/7e71e208e583f62939ff9da9588a8bcbe26754d9/research/2026-12-30-duality/pencil.py)
uses outer hulls stopped at denominator 4 or 50, followed by 32
hull iterations. For positive $l\le t\le h$ and $y$ in a hull
$[y_0,y_1]$, the required $x$ is confined to
$$
       [(2l+y_0)/(1+l y_0),\ (2h+y_1)/(1+h y_1)]
$$
by monotonicity. No other hull or the same hull meets that interval.
Interchanging the arms proves the negative case.

For the test at radius $1/2$ each band therefore gives infinitely
many rejections with bounded gaps, also at radius $.325$ for the
second band. Indeed the fixed finite outer approximation works
uniformly by nestedness and compactness. Equivalently take
$n_k$ beyond the largest stopped length plus 32. For a single
band $[l,h]$ the odd $k$ it detects by this argument have
asymptotic density among **all** positive integers
$$
 \frac{\log\!\left(\frac{(1+\sqrt2h)(1-\sqrt2l)}
                         {(1-\sqrt2h)(1+\sqrt2l)}\right)}
            {4\log(1+\sqrt2)}
$$
by uniform distribution of the irrational rotation on that
progression. The two signs cancel the factor $1/2$ for odd
indices. This is a lower bound on total rejection density in
the sense of a lower limit, with contributions from disjoint
bands adding up. This result concerns specific **large** radii
and does not rule out (H).
