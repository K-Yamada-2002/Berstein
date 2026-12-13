# Two return words and the distance to the spectra

Use any row of the [matched insertion table](README.md#matched-insertions).
Let $C$ consist of infinite continued fractions on 1 and 2 with integer
part zero. For either sign $\tau$, and every sufficiently small $d>0$,

$$
 \operatorname{dist}(q+\tau d,3+C+C)
 \ \le\ C_0 d\exp\big(-c\sqrt{\log(1/d)}\big)
 \tag{1}
$$

for some $c,C_0>0$. This argument is elementary and does not use the
computed meshes. We have $3+C+C\subset L_3\cap M_3$ since the mark
has height at least $3+2/3$, all other heights are at most 3.6 and
the same centered-block concatenation works. In particular (1) also
bounds the ratio of a possible gap length to its near-edge distance
$d$ by $O(\exp(-c'\sqrt{\log(1/d)}))$. For small $d$, applying (1)
at distance $3d/2$ first rules out length at least $d$. Then apply
(1) at the midpoint.

## Inputs and exact displacement

Set $J=[1/3,3/4]$, $I=U(J)=[4/7,7/11]$. Take $X=F_{u_0}(t)$ and
$Y=F_{v_0}(r)$ with the following prefixes.

| Sign | $u_0$ | $v_0$ for $21/5$ | $v_0$ for $17/4$ | $v_0$ for $30/7$ |
|---|---|---|---|---|
| $-$ | 11212222 | 112222 | 11122222 | 1222222 |
| $+$ | 11122222 | 112222 | 11122222 | 1222222 |

For all $t,r\in[0,1]$, $X,Z=s-Y$ lie inside $I$ and
$\tau(X-Z)>1/2000$. Substitution of the endpoints verifies this
([exact checks](verify.py), `two_returns`). For (1) take both
tails to be the infinite constant 2 sequence. Write
$x=U^{-1}(X)$, $z=U^{-1}(Z)$, $e_t=(t,1)^{\mathsf T}$ and
$\ell=(1,2)$, the bottom row of $U$.

Take $A=F_{P_1}^2$, $B=F_{P_2}^2$ as positive integral matrices of
determinant 1. For any product $W$ of $A,B$, make the corresponding
paired insertions, using the matching doubled $Q_i$ blocks on the
right. The new displacement from $q$ is exactly

$$
 UW(x)-UW(z)=\frac{x-z}{(\ell W e_x)(\ell W e_z)} .
 \tag{2}
$$

This follows from the matched identities and $\det(UW)=1$.
The same calculation holds for any continuations in the indicated
cylinders.

## Tuning the size by moving single copies of A

Let $\alpha>1$ be the larger eigenvalue of $A$, set
$\rho=\alpha^{-2}$ and denote its leading spectral projection by $P$.
It has positive entries, for example from
$P=(A-\alpha^{-1}\mathrm{Id})/(\alpha-\alpha^{-1})$.
Write $Q=\mathrm{Id}-P$. Then

$$
 A^i=\alpha^i(P+\rho^i Q),\qquad
 PBP=bP,\qquad PBQBP=\gamma b^2 P
$$

with $b>0$ and $\gamma\ne0$. Indeed in the eigenbasis of $A$ the
last scalar is the product of the off-diagonal entries of $B$. Both
are nonzero because the three values of $\det(AB-BA)$ are respectively
$-562500,9437184,-5336100$ by integer multiplication. Consequently

$$
 PBA^iBP=\alpha^i b^2(1+\gamma\rho^i)P.
$$

The positive factors on the right allow us to put
$h_i=2|\log(1+\gamma\rho^i)-\log(1+\gamma\rho^{i+1})|$.
As $i$ tends to infinity, $h_i\sim 2|\gamma|(1-\rho)\rho^i$.
Choose $i_0$ so that $\rho/2<h_{i+1}/h_i<1$ for all $i\ge i_0$.
Choose one fixed integer $M$ with $M h_{i_0}>2\log\alpha$ and
$M\rho/2>1$.

Use $M$ copies of each $i=i_0,\ldots,i_0+K-1$ in a list
$i_1,\ldots,i_m$, $m=MK$. Put $L=2K$. For $N\ge0$ and independently
chosen $\sigma_j\in\{0,1\}$ take

$$
 W=A^N\left(\prod_{j=1}^m A^{L+1-\sigma_j} B A^{i_j+\sigma_j} B\right)A^L .
$$

Combine $A^N$ with the first power. Replace only the separating
powers $A^{L+1-\sigma_j}$ (including the extra $N$ at the front)
and the last $A^L$ by their leading terms. Each replacement changes
each entry by relative error $O(\rho^L)$, uniformly in $N$.
Entrywise inequalities between nonnegative matrices are preserved
by multiplication by nonnegative matrices. Hence the entire product
has entrywise relative error $O(K\rho^L)$ from

$$
 RP,\qquad R=\alpha^{N+L+\sum_j(L+1+i_j)}b^{2m}
                  \prod_j(1+\gamma\rho^{i_j+\sigma_j}).
 \tag{3}
$$

The constants may depend on the chosen return words and $M$.
It follows that the negative log of the absolute value in (2) is

$$
 2\log R+\log\frac{(\ell Pe_x)(\ell Pe_z)}{|x-z|}
     +O(K\rho^{2K}).
$$

For $N=0$ the minimum of the displayed main term over the choices
is $m_K=O(K^2)$. Increasing $N$ adds $2N\log\alpha$. At each level
$i$ one can add any of $0,h_i,\ldots,Mh_i$ to the minimum,
independently of the other levels. This uses the exchange of one
copy of $A$ between the two powers in the same factor.

Given $T=\log(1/d)$ take $K=\lfloor c_0\sqrt T\rfloor$ for a sufficiently
small fixed $c_0>0$, so $m_K<T$. Taking
$N=\lfloor(T-m_K)/(2\log\alpha)\rfloor$ leaves a remainder less than
$2\log\alpha$. Greedily subtract multiples of $h_i$ in increasing
order of $i$. At each step the available $M$ copies suffice because
$Mh_{i+1}>h_i$. The final error is $O(\rho^K)$ including the earlier
matrix error. Exponentiation gives (1). The same argument tunes
$2\log R$ itself to any target $T+O(1)$ with error tending to zero.

## One band would suffice

Here is a **conditional** test. Use the bans `131,32313,31323` to
conclude interior at all three points, or `131` alone for the last
two points. For finite words $u,v$ such that $22u,22v$ are legal,
let $K_u,K_v$ consist of the fractional tails that can legally follow
these prefixes, with the prefixes omitted from the values. Define
$R_u=F_{\mathrm{rev}(22u)}([0,1])$, similarly $R_v$, and
$P_a(t)=t/(1+at)$.

Suppose there are fixed signs $\epsilon_1,\epsilon_2$, a nonempty open
interval $O\subset(0,\infty)$ and a compact interval $E$ of positive
length with

$$
 E\subseteq \epsilon_1 P_a(K_u)+\lambda\epsilon_2 P_b(K_v)
 \quad\text{for all } a\in R_u,\ b\in R_v,\ \lambda\in O .
 \tag{4}
$$

Then each applicable $q$ is interior to $L_3\cap M_3$. No prior
location for $E$ is required. This is related to the
[earlier 4.1 test](https://github.com/K-Yamada-2002/Berstein/blob/b52b46361234d844a249608472da77a87c3586a5/research/2026-12-12-density-41/interval-criterion.md).

**Proof.** Fix the desired sign of displacement. After $u_0,v_0$ append
$1^i22u,2^j22v$, respectively. The double 2 separates the bans, and
the earlier matched insertions preserve legality. Choose the parities
of $i,j$ for the signs in (4). All subsequent paired insertions have
even length. Evaluate these prefixes before insertions at continuation
zero to get $X_0,Y_0$, set $Z_0=s-Y_0$ and use $x_0,z_0$ as in (2).
Let $l,r$ be the absolute derivatives of these two prefixes at zero.

After insertion the common map on $X$ and $Z$ is $h=UWU^{-1}$.
The new absolute derivatives at zero are $l_W=l h'(X_0)$,
$r_W=r h'(Z_0)$. By (3), uniformly in the choices of the product,

$$
 R^2 h'(U(t))=R^2\left(\frac{\ell e_t}{\ell W e_t}\right)^2
 \longrightarrow D_0(t)^2,\qquad
 D_0(t)=\frac{\ell e_t}{\ell P e_t}>0 \quad(t\in J).
$$

As $i,j\to\infty$ in the chosen parities, the limiting ratio
$(r/l)(D_0(z_0)/D_0(x_0))^2$ is asymptotic to a fixed positive constant
times $\varphi^{2i}/(1+\sqrt{2})^{2j}$, $\varphi=(1+\sqrt{5})/2$.
Indeed the two constant digit matrices have respective leading
eigenvalues $\varphi$ and $1+\sqrt2$, with positive projections.
The fixed surrounding prefixes and suffixes give positive leading
coefficients in the bottom right entries. The arguments $x_0,z_0$
converge as well. The logarithms have irrational ratio, since an
equality of positive powers would belong to both distinct quadratic
fields and hence be a rational algebraic unit larger than 1.
Irrational rotation therefore permits arbitrarily large $i,j$ of
the given parities with the limiting ratio in a compact subinterval
of $O$. Fix such $i,j$, with $l,r$ as small as necessary below.
Then $r_W/l_W\in O$ for all sufficiently large $K$.

For any prefix $w$ with bottom row $(c,d')$,
$F_w(t)=F_w(0)+(-1)^{|w|}|F_w'(0)|P_{c/d'}(t)$.
The shape $c/d'$ is the reversed continued fraction and lies in the
required $R_u$ or $R_v$ by the fixed suffix. Thus the displacements
multiplied by $R^2$ contain the interval

$$
 R^2(h(X_0)-h(Z_0))+R^2 l_W E
 \longrightarrow
 \frac{x_0-z_0}{(\ell Pe_{x_0})(\ell Pe_{z_0})}+lD_0(x_0)^2 E .
$$

The first term of the limit stays uniformly away from zero by seed
separation. Choose $l$ small enough that the limiting interval is on
the required side. All sufficiently large $K$ now give a common
closed subinterval of positive length there. If its midpoint is $m_*$
tune $2\log R$ to $\log(1/d)+\log|m_*|$ by (3). Then
$\tau R^2 d$ belongs to that common subinterval for every sufficiently
small $d$. The actual marked heights are near $q$, so the noncentral
and concatenation bounds apply. This proves the implication.

A fixed table giving continuous positive-width bands in the normalized
chart can supply (4) if an accessible box of parameters fits inside
it, after shrinking the box to obtain a common interval. At anchor
tails $\xi_1,\xi_2$ the derivative ratio is
$\lambda(1+a\xi_1)^2/(1+b\xi_2)^2$. The distinction matters when
searching. The [period-12 table](https://github.com/K-Yamada-2002/Berstein/blob/4e8c3c8670bff0059f8535a73fd733d95318125e/research/2026-12-12-period12/README.md) uses a different
language. Its unmarked maximum exceeds all three $q$, so it does
not supply (4).

## Relation to the analytic density argument

This last observation depends on the analytic inputs of the separate
[4.1 draft, sections 2–3](https://github.com/K-Yamada-2002/Berstein/blob/b52b46361234d844a249608472da77a87c3586a5/research/2026-12-12-density-41/README.md).
It is unnecessary for (1), (4), or the explicit gap bounds.

The hypotheses of the matched-map check there hold here as well.
Use the four maps $H_i^2 H_j^2$ in lexicographic order on $I$.
`renewal_checks` in [verify.py](verify.py) verifies disjoint interior
images, maximum derivative $\rho_*<10^{-7}$ and, for pairs of indices
$(0,1),(2,3)$, lower bounds on the absolute derivative of the
difference of log derivatives exceeding $4B_*\rho_*+0.29$, where
$B_*$ bounds the individual absolute log derivative gradients.
The binary system is unchanged. Use the signed seeds above with
independent binary continuations, separated by $1/2000$ throughout
$J^2$. All these seed maps are smooth with derivatives bounded away
from zero. Thus **assuming the renewal and uniform smoothing estimates
of that draft**, its annulus argument yields
$\lvert [q-r,q+r]\setminus(3+C+C)\rvert=O(r^{1+\eta})$ for some
$\eta>0$ at each of the three centers. The exact tests here verify
the new finite hypotheses only. No positive radius of interior follows
from this measure estimate.
