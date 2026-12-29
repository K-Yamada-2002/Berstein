# Exact translations at a marked height

## Scope of the count

Fix $q=4+p/10$, $p=1$ or $3$. For a bilateral word on
$1,2,3$ let the height at each digit be that digit plus
the two outward continued fractions, and $H$ their supremum.
Write $\Gamma_q$ for the pairs $(x,y)$ at a 3 where $3+x+y=q=H$,
with either orientation, and write $\delta=\dim_H\Gamma_q$.
We use the [Ahlfors regularity and proximity facts](../2026-12-29-tangencies/pasts.md)
at these two points. In particular if $H=3+x+y=r$ and
$|r-q|\asymp R$ then $(x,y)$ is within $O(R)$ of $\Gamma_q$.

Use $F_a(z)=1/(a+z)$, and $[w]$ for the product of the digit
matrices in reading order, with map $F_w$. Write $w^*$ for
the reversed word, $c_w,d_w$ for the bottom row and
$\ell_w=d_w^{-2}$. Then $[w^*]=[w]^{\mathsf T}$,
$F_{w^*}(0)=c_w/d_w$ and $d_vd_w\le d_{vw}\le2d_vd_w$.
We use [the usual distortion estimates](../2026-12-29-diagonal/operator.md#graphs-and-measures).

For $r=4+\Delta$ count ordered pairs of nonempty ternary words
$U,V$ such that

1. $F_U(z)-F_V(z-\Delta)=\Delta$ identically, and
2. there is an actual mark $3+x+y=r=H$ with $x$ starting
   with $U$ and $1-y$ starting with $V$.

Here $x$ starting with $U$ refers to its infinite continued
fraction. We call this a return, of cost $D=c_U$. It only
specifies a pair of words. The mark is not counted with its
possible multiplicities. A proof of a return by itself would
give no permission to join arbitrary extensions. The reverse
question studied here gives **necessary** conditions on all
these returns, including those of
[the earlier construction](../2026-12-29-heights/windows.md#farey-neighbors-at-41-and-43).
Those use $U=P s,V=P^* s$ with $s$ a free digit and with
independent height checks.

## Forced equalities

Write $T_a=\left(\begin{smallmatrix}1&a\\0&1\end{smallmatrix}\right)$.
The projective equation gives
$$
                   [V]=T_{-\Delta}[U]T_\Delta .
$$
The two determinants agree by sign and have modulus one,
and the bottom left entries are positive. In particular $c_V=D$
and $D\Delta\in\mathbb Z$. Write $\Delta=k/N$ in lowest terms
so $N=\operatorname{den}(r)$, $g=D/N$ is integral and
$$
         m=10N(r-q)=10k-pN\in\mathbb Z\setminus\{0\}.
$$
In the whole argument $R$ is sufficiently small. Thus
$D\ge N\gg R^{-1}$ and both lengths grow. Write $U=P s,V=Q t$,
$[P]=\left(\begin{smallmatrix}a&b\\c&D\end{smallmatrix}\right)$.
One has $d_Q=D$ and $c_Q=c+D(\Delta+s-t)$. Both $c/D,c_Q/D$
are in $[.24,.81]$ for sufficiently long words by contraction
and the invariant interval $[.25,.8]$. As $0<\Delta<.31$ this
forces $s=t$. It follows that
$$
 [Q]=
 \begin{pmatrix}a+\Delta(b-c-D\Delta)&b-D\Delta\\c+D\Delta&D\end{pmatrix}.
$$
Therefore $b-c-D\Delta=lN$ for some integer $l$. Put
$\xi=l/g$ and $f=p/10+\xi$. We have
$$
 \begin{aligned}
   [Q]&=T_\xi[P]^{\mathsf T}T_{-\xi},\\
   F_P(0)-F_{P^*}(0)&=\Delta+\xi,\\
   F_{Q^*}(0)-F_{P^*}(0)&=\Delta .                          \tag{1}
 \end{aligned}
$$
In particular $\xi$ is bounded and its reduced denominator
$h$ divides $g$. If $P,\xi$ are fixed there are at most three
returns. Indeed the second line determines $r$, then $[Q]$
is determined, and matrices determine words by disjointness
of the one-digit intervals and strict contraction.

## The bounded case

Suppose $D\le C/R$ with fixed $C$. There are only boundedly
many choices of $m,g,l$. Split $P=X Y^*$ at the shortest
initial word with $d_X\ge R^{-1/2}$. Then
$d_X\asymp d_Y\asymp R^{-1/2}$. Define
$$
               Z=[Y]^{-1}T_{-f}[X].
$$
This ranges over a finite set. The entries have denominator
dividing $10g$. The second columns of $[Y]$ and $T_{-f}[X]$
have slopes (top divided by bottom) differing by $O(R)$ by
(1) and the prefix bounds. The first column on each side
differs in slope from its second by $O(R)$ by unimodularity
and comparability of the bottom entries. Every cross
determinant is therefore $O(1)$.

Write $\operatorname{skew}(Z)=Z_{12}-Z_{21}$. The identity
$T_{-f}[P]=[Y]Z[Y]^{\mathsf T}$ and the bottom rows give
$$
 \begin{aligned}
   \det[Y]\,\operatorname{skew}(Z)&=D(r-q)=mg/10,\\
   D&=(c_X,d_X)Z^{-1}(c_X,d_X)^{\mathsf T}
      =d_X^2 L_Z(c_X/d_X),                                    \tag{2}\\
   L_Z(u)&=(u,1)Z^{-1}(u,1)^{\mathsf T}.
 \end{aligned}
$$
For the quadratic expression use
$(c_Y,d_Y)=(c_X,d_X)Z^{-1}$. Given $X,Z,f$ the matrix
$[Y]$ is determined.

## Multiplicity at one height

Fix $r$ and the bounded discrete choices, in particular $g$,
so $D=gN$ is fixed. The discriminant of the binary form in
(2) is $(mg/10)^2-4\det[P]$. If nonzero, the
[primitive quadratic-form bound](../2026-12-29-heights/separation.md)
after clearing denominators gives $O_\varepsilon(D^\varepsilon)$
possible coprime pairs $(c_X,d_X)$, for every $\varepsilon>0$.
The finite reversed fraction allows at most two $X$ for each.

If $|mg|=20$ and $\det[P]=1$ the form is $\lambda (u z+v w)^2$
on $(z,w)$ for a positive rational $\lambda$ and fixed coprime
integers $u,v$, since it takes a positive value. Thus
$|c_X u+d_X v|=M\asymp\sqrt D$ is fixed. The projective
images $[X] (u,v)^{\mathsf T}$ give fractions with this common
denominator within $O(1/D)$ of $F_X(0)$, by taking determinants.
They are within $O(1/D)$ of the first projection of $\Gamma_q$.
The spacing $1/M$ and regularity give $O(D^{\delta/2})$ distinct
values. Each allows only boundedly many $X$ by separation of
comparable cylinders. Here and below, for a fixed size band,
stop first at its largest scale. Such intervals are disjoint
and uniformly comparable. Exponential contraction allows only
boundedly many further digits. This proves the rank-one upper
bound. In particular there are $O(\sqrt{1/R})$ **a priori**
possible denominator levels of this type, but the count of
all returns below gives a stronger bound for the actual ones.
