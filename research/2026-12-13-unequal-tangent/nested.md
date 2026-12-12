# Any finite number of forced scales near the golden ratio

Use the [golden-ratio notation and sign test](../2026-12-13-golden-tangent/README.md).
In particular $q_*=2+\sqrt5$, $s=\sqrt5$, $r=(3-s)/2$,
$\alpha=(s-1)/2$, $\varphi=1+\alpha$ and
$T(z)=s(\alpha-z)/(\varphi+z)$. Let $K$ consist of the fractional
tails which, left-padded by ones, have an even or infinite minimum
of the two adjacent runs of ones at every 3. Set
$C=T(K)+T(K)$, $S=L_3\cap M_3$ and

$$
 D_0=[0.025,0.172],\quad E_0=[0.024,0.173],\quad
 I=[0.10121,0.10127].
$$

The [previous two-scale result](../2026-12-13-golden-tangent/inner.md)
allows two independent exponents. We retain that freedom and
allow any finite number of further scales. Set

$$
 a=5/2-s,\qquad d_*=(1-r)a,\qquad
 g=\frac{5r}{(1+\varphi(2+\alpha))^2}.
$$

Fix any integer $\ell\ge1$ and integers $n_0,\ldots,n_\ell\ge16$.
Write $m_j=\min(n_0,\ldots,n_j)$ and require
$m_j\ge2n_{j+1}+3$ only for $1\le j<\ell$.
For $p_j=(-r)^{n_j}$ and $P_p(t)=t/(1+pt/s)$ put
$d_\ell=d$ and define backwards

$$
 d_j=d_*+g p_{j+1}d_{j+1}\quad(1\le j<\ell),\qquad
 d_0=P_{p_0}(-ra)+P_{p_0}(a)+g p_1d_1 .
$$
$$
 Q(d)=q_*-p_0 d_0,\qquad
 N=\sum_{j=0}^{\ell} n_j,\qquad \sigma=g^\ell r^N.
$$

The slope of $Q$ has magnitude $\sigma$.

1. Every marked Markov maximum in $Q(E_0)$ forces prefixes
   $1^{n_0}W_1 1^{n_1}W_2\cdots W_\ell 1^{n_\ell}$ on the two
   arms. At each step the two words $W_j$ are `12` and `21` in
   some order.
2. For $d\in D_0$ and $X=S,L_3,M_3,L,M$,
   $$
    \left|\operatorname{dist}(Q(d),X)-
        \sigma\operatorname{dist}(d,C)\right|
      \le4\sigma r^{m_\ell}. \tag{4}
   $$
   The constant is uniform in the depth. A hole of $C$ in $D_0$
   would thus also produce gaps after arbitrarily many forced pairs.
3. Every marked maximum in $Q(I)$ requires another `131` at
   distance $N+2\ell+2$, $N+2\ell+3$ or $N+2\ell+5$.
   For any prescribed orientations of the pairs, each distance
   occurs alone for uncountably many values in $Q(I)\cap S$.
   Different choices need not give the same value.

[Bounds](nested.py) · [Checked constants and witnesses](nested.json).
The first and third assertions use no approximate cover.

## Recovering the words

Put $b=1/s-\varphi/(1+\varphi(2+\alpha))$.
The [prefix identities](../2026-12-13-golden-tangent/inner.md#the-first-two-letters)
in $T$ coordinates are
$$
 A(t)=-ra+\frac{gt}{1+bt},\qquad
 B(t)=a+\frac{gt}{1-rbt}
$$
for `12` and `21` respectively, with $0<b<0.139$ and
$0.069<g<0.070$. Their equal derivative at zero permits the
same decoding regardless of orientation.

Take a marked maximum in $Q(E_0)$. Each $d_j$ lies in $E_0$,
and $0.16311896<d_*<0.16311897$. The outer sign test forces
a ternary word with central 3 and at least $n_0$ ones on each
side. Let $z_j$ be the sum of the two $T$ coordinates after
removing the indicated prefixes through the $n_j$ ones.
The two outer denominators $1+p_0 T/s$ give
$|z_0-d_0|<0.17r^{n_0}$.

For $1\le j\le\ell$ we will prove
$|z_j-d_j|<0.38r^{m_j}$. At every step $0\le j<\ell$ the
available bound puts $z_j$ in $(0.163118,0.163120)$. At $j=0$
both the correction in $d_0$ and the cost of removing the
outer denominators are at most $0.17r^{n_0}$ each.
Enclose each two-digit cylinder
by mapping $[5/19,19/24]$ and applying $T$. Of 45 unordered
pairs only `12 / 21` can meet this interval. Put $m=n_{j+1}$.
After these two words denote the two tail coordinates by $t_1,t_2$
in the order of $A,B$. For $j\ge1$ put

$$
 Z=\frac{z_j-d_*}{g}
  =\frac{t_1}{1+b t_1}+\frac{t_2}{1-rb t_2},\qquad
 |Z/p_{j+1}-d_{j+1}|\le 0.38r^{m_j-m}/g .
$$

At $j=0$ we instead know $Z=p_1d_1$ exactly. To see its
dependence on the tails, put $U_i=A,B$, $b_i=b,-rb$ in that
order. Subtracting the exact reference values gives

$$
 Z=\sum_i\frac{P_{p_0}(U_i(t_i))-P_{p_0}(U_i(0))}{g}
  =\sum_i\frac{t_i}
 {(1+b_i t_i)(1+p_0 U_i(t_i)/s)(1+p_0 U_i(0)/s)}.
$$

In particular $0.02399<Z/p_{j+1}<0.174$. Let $k$ be the lesser
of the initial counts of ones after the two words. It is finite.
Each $t_i$ lies between $-0.422r$ and $0.422$. The leading
term dominates an opposing term by at least the following amount,
where $e=0.422r^{16}/s$ bounds either extra perturbation.

$$
 r^k\left(\frac{0.191}{(1+0.139\cdot0.422)(1+e)^2}-
           \frac{0.422r}{(1-0.139\cdot0.422r)(1-e)^2}\right)>0.014r^k .
$$

This forces parity $m$ and excludes $k<4$.
For $k\ge4$ the nonzero terms with their own powers of $-r$
removed lie in $(0.19,0.425)$. Since
$0.19-0.425r>0.174r^2$ we get $k\ge m$. Remove $m$ ones on
both arms. At the first step let $u=r^{m_1}$. After division
by $p_1$ the error from all three factors is at most

$$
 2\cdot0.422\left(
 \frac{1}{(1-0.139\cdot0.422u)(1-0.422u/s)^2}-1
 \right)<0.37u.
$$

After division by $u$ the geometric series has nonnegative
coefficients, so checking the upper bound at $u=r^{16}$ suffices.
This proves the first step including the case $n_0<n_1$.
For $j\ge1$ we have $m_{j+1}=m$ and

$$
 |z_{j+1}-d_{j+1}|
 \le 0.38r^{m_j-m}/g+
 \frac{2\cdot0.139\cdot0.422^2r^m}{1-0.139\cdot0.422r^m}
 <(0.38r^3/g+0.05)r^m<0.38r^m .
$$

This proves the induction. The same error propagation holds
when constructing a word with these prefixes. Decode its actual
marked height $H$ by $d'_0=(q_*-H)/p_0$ and
$d'_1=(d'_0-P_{p_0}(-ra)-P_{p_0}(a))/(g p_1)$, then
$d'_{j+1}=(d'_j-d_*)/(g p_{j+1})$ for $j\ge1$. With the prefixes prescribed,
the estimate for $|z_{j+1}-d'_{j+1}|$ only needs the preceding
error bound and $|t_i|\le0.422r^m$. There is no dependence on
the proposed target or on $H$ being a maximum.

## Comparing distances

Cap runs of ones in the final two tails after their first non-1
at the largest even integer $c<m_\ell$. Keep the initial run.
Replace a terminal infinite run after a non-1 by $c$ ones
followed by twos forever. The [truncation estimate](../2026-12-13-golden-tangent/README.md#truncating-long-runs-with-controlled-error)
changes the sum by less than $3.6r^{m_\ell}$. All pairs are binary.
Before the first non-1 in a terminal tail the original incoming
run has at least $n_\ell$ ones. Making it infinite for the test
in $K$ preserves any minimum below $c$.

At a maximum in $Q(E_0)$ an odd minimum below $c$ at any other
3 would give height above $q_*+0.174r^{n_0}$ by the outer sign
bounds, since a minimum below $c$ is at most $n_0-2$. Thus the
two capped tails lie in $K$, and the total error in the terminal
coordinate is less than $4r^{m_\ell}$. Conversely start with a pair giving $d\in C\cap E_0$,
cap it and attach the prescribed prefixes. The reverse decoding
bound gives $|H-Q(d)|<4\sigma r^{m_\ell}$. Every other 3 now
has even minimum at most $c$, hence height below $q_*$. If $n_0$
is odd the mark is above $q_*$. If $n_0$ is even, $c\le n_0-2$
and the other heights are below $q_*-0.174r^{n_0}$, while the
mark is above this threshold. Cuts at
arbitrarily distant non-1 digits changed to twos preserve the
stops at retained 3s. On a final all-ones tail append twos after
increasingly many ones. Joining the increasing blocks by twos
gives the same limsup.

The [projection at zero](../2026-12-13-golden-tangent/projection.md)
places $D_0$ within $1/(64\cdot10^9)$ of $C$, so a closest point
is in $E_0$. On the other hand, points outside $Q(E_0)$ are at
least $0.001\sigma$ from $Q(d)$ for $d\in D_0$. Applying the two
directions and $S\subseteq X\subseteq M$ gives (4).

## The last departure

For $d\in I$, $|z_\ell-d|<0.38r^{m_\ell}<0.000002$.
The initial counts in the terminal tails are either $(0,1)$
up to exchange or $(2,2)$. Indeed the lesser count is even by
the sign bound. Counts at least 4 give a sum below the window.
For minimum 0 use $0.19-0.425r^2>0.10127+r^{16}$, and for
minimum 2 use $0.425r^2(1+r)<0.10121-r^{16}$.

There are at least twelve preceding ones and every 3 is below
4.23607. The [671-node classification](../2026-12-13-shared-shapes/departures.md#the-finite-list)
applies to the two remaining linear forms and gives offsets
2, 3 and 5. Add the common prefix length $N+2\ell$.
The three witnesses there have linear sums in
$(0.101212,0.101268)$ and their other 3s are below 4.23606.
The reverse decoding estimate puts them inside $Q(I)$ with
any orientation at each step. Their binary continuations
introduce no further 3. Varying one continuation yields
uncountably many distinct values by injectivity, and the
centered blocks joined by twos give the same limsup.
