# Intersections, approximate marks and nearby translates

Use the [word and graph versions of (10)](weights.md).
Write $\mathcal L_n$ for either of those word families and
$\mathcal K$ for any set of infinite fractions all of whose
prefixes are in that family. The exponent in the word weights
is $s$. The second set $E_A$ can use the **entire** alphabet.
Let $N_h$ count intervals of radius $h$, or balls of that radius
in the maximum norm. Write $d(u,E)$ for distance to a set and
$\|a\|_{\mathbb Z}$ for distance to the integers.

## Any fixed projectivity

For every real projectivity $g$ which is not unimodular,
$$
 N_h\{x\in\mathcal K:d(g(x),E_A)\le h\}
                 \le C_g h^{-s+\eta}\qquad(0<h\le1).           \tag{11}
$$
The positive $\eta$ can be chosen using only the constants of
(10) and $A$, and in particular uniformly over **all** such $g$.
Take $\eta<s$ throughout. In the word version the same choice
works for every $t\in[A,A+1]$. The constant $C_g$ is bounded
on compact sets of projectivities disjoint from the unimodular group.

First note that the points under consideration belong to the
compact part of $[0,1]$ on which $|g(x)|\le 2$. This stays
away from a pole even with $g$ in a compact family, in the sense
that the denominator of its normalized lift is bounded away
from zero there. Pass to a bounded initial prefix $P$ as
in [the two tests](lattice.md), so that the bottom row $(c,d)$
of $G B_P$ satisfies $|d|\ge1,\ 0\le c/d\le1$. The lattice
$\Lambda_P$ differs from $o$. For a further prefix $V$, write
$d'$ for the bottom right entry of $G B_{PV}$. Then
$$
                |d| Q_V\le |d'|\le 2|d| Q_V.
$$
As long as $h|d'|^2\le\epsilon_0$, the initial sections of $V$
all satisfy the same inequality. By (1) and the forced previous
digit test, $V$ must survive from $\Lambda_P$. Empty prefixes
in this argument are allowed.

Here are useful details on passing to a finer scale. Put
$R=\ell_P$ and suppose $|d|^2\le C_0/R$. For small $h/R$,
all eligible fractions survive for at least
$$
                 n=\left\lfloor
      \frac{\log(\epsilon_0 R/(4C_0 h))}{2\log(A+1)}
                          \right\rfloor                          \tag{12}
$$
new digits. Use zero digits if this expression is negative.
For estimates further below we take $C_0\ge1$. Stop descendants
at the first $V$ with $\ell_V\le h/R$. This gives
$\ell_{PV}\asymp_A h$ and every such $V$ has at least $n$
digits. Sum (10) over the first $n$ digits. For each of these
prefixes $U$, the residual words $W$ in $V=UW$ have
$\ell_W\asymp_A h/(R\ell_U)$, by the product formula. Their
total $s$-weight is bounded by the
[comparable-scale bound (1)](../2026-12-28-absolutely/words.md#2-uniform-pressure-for-the-larger-family)
or, in the finite graph case, (9) at all prefixes and bounded
overlap across lengths. Indeed scales drop by at least a factor
two every two steps. Thus the covering number in $P$ is at most
$$
            C(C_0)d_0(\Lambda_P)^{-\alpha}(R/h)^{s-\eta},
                       \qquad 0<h\le R,                        \tag{13}
$$
where we may take $\eta\le b/(2\log(A+1))$. For comparable scales
the elementary length bound suffices. This proves (11), using
finitely many initial words and compactness for their lattice
distances. If $C_0$ depends on $g$ this affects only the constant.
For exact intersections one may also cover the graph of the pairs
$(x,g(x))$ at the same rate by local Lipschitz continuity.

If $g$ has a primitive integral matrix of absolute determinant
$m>1$, every $\Lambda_P$ is contained in $m^{-1/2}\mathbb Z^2$.
The integral left action preserves this condition. Either by
finiteness, or by comparing entries of a lattice basis with $I$,
$d_0(\Lambda_P)\gg1/m$. For the latter, a nonzero off-diagonal
entry has modulus $\ge1/\sqrt m$. If both vanish, use
$|a-\sqrt m|=|a^2-m|/(a+\sqrt m)$ for an integral diagonal
numerator $a$ close to $\sqrt m$, unless the lift is $I$, which
is impossible. Hence (13), summed over the boundedly many
prefixes of scale comparable to $R$ in a ball of radius $R$,
gives the same dimension loss for **Assouad dimension** for
each fixed rational $g$. To pass to small initial $R$, use
$\ell_P\asymp R$ by stopping at $R$, and the same $C_0(g)$
since the original denominator is bounded on $[0,1]$.
The interval images $F_P([0,1])$ at first stop have disjoint
interiors and comparable lengths. Initial bounded depths may
be handled by (11). For a general real $g$, this proof of the
Assouad conclusion would require further control near $o$.

## A uniform estimate down to the exceptional integer

Take $g(x)=a-x$ or $g(x)=a+x$, put $\delta=\|a\|_{\mathbb Z}$.
Here $d=Q_P$ and the initial lattice is
$\left(\begin{smallmatrix}1&\theta\\0&1\end{smallmatrix}\right)\mathbb Z^2$
with $|\theta|=\delta$. Uniformly in $a$ and $0<h\le1$,
$$
 \begin{split}
 N_h\{x\in\mathcal K:d(g(x),E_A)\le h\}
      &\ll h^{-s}\left(\frac h{\delta+h}\right)^\eta ,\\
 \sum_{\substack{U\in\mathcal L_M\\
       \exists x\in F_U(E_A),\ d(g(x),E_A)\le h}} \ell_U^s
      &\ll \left(\frac h{\delta+h}\right)^\eta
               \quad\left(M\ge\left\lceil\log_2(4/h)\right\rceil\right).
 \end{split}                                                     \tag{14}
$$
The notation $F_U(E_A)$ permits arbitrary bounded exterior digits.
For $\delta\le h$ these follow from the comparable-scale and
length bounds. For $\delta>h$, fix a sufficiently small $\kappa>0$
depending only on $A$. Use the empty prefix when $\delta\ge\kappa$.
In that case the initial lattices form a compact family avoiding
$o$. Otherwise stop at the first $P$ with $Q_P^2\ge\kappa/\delta$.
Conjugating the initial shear by $B_P$ gives a lift differing from
$I$ by a matrix of norm
$$
        \delta\big((B_P)_{21}^2+Q_P^2\big)
                   \in[\kappa,2(A+1)^2\kappa].
$$
Indeed multiply on the right by $B_P$, which preserves
$\mathbb Z^2$. For small enough $\kappa$ the lift near $I$ is
unique, so $d_0(\Lambda_P)$ is bounded away from zero. Here
$R=\ell_P\asymp\delta$. The weights of all these stopping
prefixes sum to $O(1)$ by the same comparable-scale estimate.

Summing (13) proves the first bound. For the second, $|P|\le
1+\log_2(1/R)$ by the continuant inequality, so $M$ includes
the next $n$ digits in (12) with $C_0=1$. Use (10) on these
digits and bound the remaining fixed-length sum by a constant.
The bounded exterior after $U$ suffices to apply both tests.
This proves (14), including the case where $h/R$ is bounded
below.

If $a=p/q$ in lowest terms with $q\ge2$, each $\Lambda_P$ is
contained in $q^{-1}\mathbb Z^2$, hence $d_0(\Lambda_P)\ge1/q$.
Thus the first bound localized to an interval of radius $R$ is
also at most
$$
                         C q^\alpha (R/h)^{s-\eta}
                        \quad(0<h\le R\le1).                    \tag{15}
$$
The estimate for (15) uses any first stop of scale $R$, independently
of the initial shear stopping rule.

## Marked heights

Let $D_u(e)$ consist of the two arms $(x,y)$ in a bilateral sequence
with maximum at most $u+e$ (supremum is sufficient) and
$|a_0+x+y-u|\le e$. For $u$ in the Berstein interval, $0\le e\le h$
and $h$ small, each arm is in the one-sided projection of $X_{u+e}$
by reversal. In (14) take $a=u-a_0$ and sum over the boundedly many
central digits. A radius-$h$ interval on one arm uses only a bounded
number of radius-$h$ balls for the pairs in the strip. Since
$\|u\|_{\mathbb Z}\ge1/10$,
$$
 N_h(D_u(e))\ll h^{-d(u)+\eta},\qquad
 N_h\big(D_{p/q}(e)\cap(I\times\mathbb R)\big)
            \ll q^\alpha (R/h)^{d(p/q)-\eta}                    \tag{16}
$$
for an interval $I$ of length $2R$ and a reduced $p/q$ in that
range. Replacing $d(u+e)$ by $d(u)$ costs a bounded factor by
[the earlier one-arm estimate (4)](../2026-12-28-absolutely/words.md#4-cost-of-increasing-the-parameter).
The same conclusions apply on each compact subinterval of
$(A,A+1)$. In particular no nonintegral level in this range can
carry a marked fiber of full one-arm dimension. This conclusion
does not require a gap on either side.
