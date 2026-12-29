# At two rationals the sharp scale is the inverse trace squared

Write $q=41/10$ or $43/10$ and $\delta=\dim_H\Gamma_q$ for
the dimension of the pairs of arms realizing $q$ at their
central maximum. Use the
[regularity, proximity, finite paired presentations and deterministic reading](../2026-12-29-tangencies/pasts.md)
there, so $\delta$ lies respectively in
$(.24449384479379,.24449384479380)$ and
$(.316859440881258,.316859440881259)$.
Use the [trace and height notation](codes.md) with primitive
periods and mark at a maximum. Count **different numbers** $m$,
even allowing several words with the same maximum.

## Two results

For either sign, as $T\to\infty$, the number of periodic maxima
with $N\le T$ and
$$
              0<\pm(m-q)\le C/T^\gamma
$$
is $T^{\delta+o(1)}$ for $1\le\gamma<2$ and every $C>0$.
The same holds for $\gamma=2$ and $C>2q$. For $\gamma=2$ and
$C<2q$ the count is eventually zero. On **both** sides,
$$
       \min_{\substack{N\le T\\ \pm(m-q)>0}} |m-q|
                    =\frac{2q+O(T^{-b})}{T^2}                  \tag{16}
$$
for some $b>0$. In particular the optimal trace approximation
exponent at these two points is 2.

Here is a finer estimate including position on the exact fiber.
Let $0<R\ll1$, $\rho=\sqrt R$, $H=\rho^\theta$, $0\le\theta<1$,
$a=\rho/H$. Fix $z_0\in\Gamma_q$. For all sufficiently small
fixed $\beta>0$ the number subject to
$$
 \begin{aligned}
   N&\le C/\rho, & |m-(q\pm R)|&\le R a^\beta,\\
   \|(x,y)-z_0\|_\infty&\le C' H
 \end{aligned}                                                  \tag{17}
$$
is $a^{-\delta+\beta+o(1)}$ for every $C>\sqrt{2q}$ and
sufficiently large fixed $C'$. Here $x,y$ are the two outward
arms at the mark. The result is uniform in $z_0$ and allows
reflection. The upper bound on marked words before identifying
equal heights (read with the mark at zero) is $O(a^{-\delta+\beta})$.
The lower construction uses only ternary words, a unique maximum
in their primitive period and a uniform strict bound $q-1/50000$
at all its other sites. In particular for the **unrestricted**
count in a window of radius $R^{1+\beta'}$ one gets
$R^{-\delta/2+\beta'+o(1)}$ for all sufficiently small
$\beta'>0$, by taking $\theta=0$ and $\beta=2\beta'$.
The $o(1)$ exponents are for fixed parameters.

## Arithmetic and the general upper bound

Near $q$ every word is ternary and has a 3 at its maximum.
Heights for bounded trace cannot accumulate at $q$. Indeed there
are finitely many words and (1) has an irrational square root
after division by $D$, since $N\ge3$ and $N^2\pm4$ is not a
square. Thus the trace tends to infinity in (17). Since
$|m-r|=O(D^{-2})$, $D\asymp N$ and $r=N/D$,
$$
                 |r-q|\ll R+D^{-2}=O(D^{-2}).
$$
This forces $r=q$ by separation of rationals. In particular
$$
        m^2=q^2+4e/D^2,\qquad
        |m-q|N^2=\frac{4q^2}{m+q},\qquad
        D=D_*(1+O(a^\beta)),\quad
        D_*=\frac{2}{\sqrt{|(q\pm R)^2-q^2|}} .                  \tag{18}
$$
Here $e=\pm1$ matches the prescribed sign. Conversely
$|\log(D/D_*)|\le a^\beta/10$ with this sign and $r=q$ suffices
for the height and trace tests in (17) when $\rho$ is small.
The same rational separation giving $r=q$ works throughout the
central $C/T^2$ window with $N\le T$.

First take the wider window $|m-q|\le C/T$. On the dyadic
trace band $B\le N\le2B$, $B\le T$, write the period as
$3W$ and split $W=X Y^*$ as soon as $d_X=Q(X)\ge\sqrt B$.
Then $d_X,d_Y\asymp\sqrt B$. The two arms start with $X,Y$
respectively. Their pair is within $O(1/B)$ of $\Gamma_q$
by proximity. Each ball of radius $1/B$ meets only boundedly
many pairs of these cylinders: use separation at a first
disagreement, and for nested words use bounded length difference
at comparable scales. Ahlfors regularity therefore gives
$O(B^\delta)$ possibilities. Sum the geometric series to get
$O(T^\delta)$, without using (2) or requiring $r=q$.

## The narrower upper bound

In (17) take $B=1/\rho$ for the same split, valid up to fixed
factors by (18). Write
$$
       C_q=\begin{pmatrix}-1&q-3\\0&1\end{pmatrix},\qquad
       Z=[Y]^{-1} C_q [X].
$$
There are boundedly many such $Z$. They have entries with
denominators dividing 10, determinant $\pm1$, and bounded
norm. Indeed $F_X(0)+F_Y(0)=q-3+O(\rho)$, and each first
column differs in slope from its second column by $O(\rho)$.
All cross determinants are thus bounded. From
$C_q[W]=[Y]Z[Y]^{\mathsf T}$ and $r=q$ it follows that $Z$
is symmetric: the difference of the off-diagonal entries
on the left is $D(q-r)$. Also
$$
      D=d_X^2 L_Z(c_X/d_X),\qquad
      L_Z(v)=(v,1)Z^{-1}(v,1)^{\mathsf T}                       \tag{19}
$$
using the bottom rows. The factor is bounded above and away
from zero on contributing words. Given $Z,X$, $[Y]$ is fixed.

Use the [two cuts in the renewal estimate for returns](../2026-12-29-efficiency/windows.md#stopping-at-both-ends)
with scale $\rho$ instead of $R$, outer scale $H$, and exponent
$\beta$. To spell this out, $X$ shadows an exact arm through all
but boundedly many terminal digits by proximity and separation.
By reflection we may use the stream 1 graph for that arm.
Choose the first prefix $L$ after including the entrance with
$\ell_L\le H$ and the shortest suffix $V$ with $\ell_V\le a^\beta$.
There are boundedly many $L$ by locality, and
$O(a^{-\beta\delta})$ choices for $V$ by the deterministic graph
cylinder bounds, allowing a bounded terminal change. Indeed
the intermediate portion after an entrance can be read from
some vertex of the deterministic graph by prepending a fixed
path from the paired base vertex to the entrance destination.
Write $X=L U V$. Then
$\ell_L\asymp H,\ \ell_U\asymp a^{1-\beta},\ \ell_V\asymp a^\beta$.

Fix these two outside strings and the endpoints of the graph
path $U$. Write $\tau=F_V(0)$, $v_V=c_V/d_V$.
Then $\tau$ is in the outgoing interval of the correct first
digit at the end of $U$, since all but the bounded terminal
exception agree. The chain rule and reversal give
$$
   D= \frac{d_V^2}{|F'_L(F_U(\tau))|}
             \exp(t_U(\tau,\tau))\,(L_Z(v_V)+O(a^\beta)),
       \qquad t_U(\tau,\tau)=-\log|F'_U(\tau)|.                 \tag{20}
$$
With $D$ as in (18) this restricts
$t_U(\tau,\tau)-\log(1/(a d_V^2))$ to within $O(a^\beta)$ of
$$
          \log\frac{D_* a |F'_L(F_U(\tau))|}{L_Z(v_V)} .         \tag{21}
$$
This is bounded in $C^1$ as a function of $F_U(\tau)$, uniformly.
Skip choices with $L_Z(v_V)$ outside the fixed enlarged positive
bounds. As in
[the reduction to one renewal time](../2026-12-29-efficiency/windows.md#reduction-to-one-renewal-time)
apply [renewal (2)](../2026-12-29-diagonal/operator.md#the-two-argument-operator)
to this window. Its majorant costs $O(a^\beta)$ in the main
term and $O(a^{\eta'(1-\beta)-(N_0+1)\beta})$ in error, with
$N_0$ the fixed derivative order there. Choose $\beta$ small
enough that the latter is $o(a^\beta)$. The weights are
$\asymp a^{(1-\beta)\delta}$, hence the count of $U$ is
$O(a^{-(1-\beta)\delta+\beta})$. Summing in $V$ proves the
bound in (17).

## A symmetric join for each sign

Use [the paired completion at the recurrent vertex](../2026-12-29-tangencies/pasts.md#a-prescribed-recurrent-vertex).
Orient as in [the checks for all marks](../2026-12-29-transpose/guards.md#returning-from-all-marks-at-41-and-43).
Extend the entrance selected by $z_0$ up to scale $H$ and
then to the prescribed vertex. Use $L$ for this resulting
stream 1 prefix, with $\ell_L\asymp H$. After it use arbitrary
deterministic loops at the singleton, choosing one paired lift.
Complete as in that calculation, including 12 further full
periods of $(21122,12221)$ on streams 0 and 1. Call the two
resulting words $A,B$ respectively. Thus $B$ ends in the
fixed word $E=x(12221)^{12}$, with $x$ the completion string
on stream 1. Both arms are within $O(H)$ of the requested
pair under arbitrary continuations. The identity is
$$
         [B]M=10 C_q[A],\qquad M=\begin{pmatrix}-7&8\\9&4\end{pmatrix}.
$$
Now take $W=A J_e B^*$ with the following
[checked products](distinct.py).

| $e$ | $J_e$ | $M[J_e]=V_e$ in row order | $\det V_e$ |
|---|---|---|---|
| $+1$ | `21` | $(9,17,17,21)$ | $-100$ |
| $-1$ | `2112221` | $(397,561,561,793)$ | $100$ |

The determinant of $[W]$ is $e$ since $A,B$ have the same
length parity. Both products are symmetric. It follows from
$10 C_q[W]=[B]V_e[B]^{\mathsf T}$ that
$$
       r=q,\qquad D=d_B^2 f_e(c_B/d_B),\qquad
       f_e(v)=(v,1)V_e(v,1)^{\mathsf T}/10.                    \tag{22}
$$
Both $f_e$ are strictly positive on $[0,1]$. The maximum in
$\overline{3W}$ is indeed at the indicated 3. Before changing
the terminal continuation, the paired path has an exact
continuation at $q$ with all competitors below
$q-1/50000-10^{-6}$ by the [mixed bound](../2026-12-28-double-430/mixed.md)
as used in the checks above. Every other 3 sees at least 60
unchanged digits toward each modified end. Its change is
$\le 2^{-58}$. All inserted digits are binary. The central
value is within $2^{-58}$ of $q$ by the same comparison. This
proves the strict margin off the mark in one period, also
establishing primitivity.

## Tuning the size

Work in the deterministic stream 1 graph. Form
$$
                   B=L\, U\, V,\qquad V=V_0 E
$$
where $U,V_0$ are loops at the singleton. There are
$\gg a^{-\beta\delta}$ distinct $V_0$ with
$\ell_V\asymp c a^\beta,\ \ell_V\le c a^\beta$ for any
sufficiently small fixed $c>0$. Indeed take the first crossing
of $c a^\beta$ from the singleton, then append a bounded path
back. Use the prefix probabilities comparable to $\ell^\delta$
and disjointness of the first stops. Appending $E$ makes only
a fixed change of scale. The resulting end argument $\tau=F_V(0)$
belongs to an outgoing interval at the singleton, as the
initial portion of $V$ is a long allowed word. Here we use
single edges, also permitted in the renewal estimate.

Apply (20) and (21) with $X=B$ and $L_Z$ replaced by $f_e$.
By choosing $c$ small the replacement of $f_e(c_B/d_B)$ by
$f_e(v_V)$ costs at most $a^\beta/40$ on the log scale.
Use a nonnegative smooth bump of height one, supported within
$a^\beta/40$ of (21) and one within $a^\beta/80$. The main
term of renewal is $\gg a^\beta$, uniformly, by positivity
of the eigenfunction, positive vertex mass, and integration
in the last variable. The preceding error estimate still
applies. There are $\gg a^{-(1-\beta)\delta+\beta}$ choices of
$U$ per $V$ with $|\log(D/D_*)|\le a^\beta/10$, as required.
Reduce $\beta$ if necessary to ensure $(1-\beta)\delta>\beta$.
A given $B$ allows boundedly many splits since $L$ is fixed
and the suffix $V$ has prescribed scale up to constants.

Finally $m$ fixes $D$ by (18). The primitive pairs
$(c_B,d_B)$ have size $O(\sqrt D)$ and their integral quadratic
form with coefficients given by $V_e$ equals $10D$. Its
discriminant is $-4\det V_e=\pm400$. The
[primitive quadratic-form bound](../2026-12-29-heights/separation.md)
therefore gives at most $O_\varepsilon(D^\varepsilon)$
possibilities for any $\varepsilon>0$, including in the
positive definite case. Each pair gives at most two reversed
digit words. Since $D\asymp a^{-1/(1-\theta)}$ this proves
the lower bound in (17).

## The central windows and the boundary constant

Take $\theta=0$, hence $a=\rho$. For $C>2q$ take
$R=C_0/T^2$ with $2q<C_0<C$, and use (17) with trace constant
strictly between $\sqrt{2q}$ and $\sqrt{C_0}$. This gives
$\ge T^{\delta-\beta+o(1)}$ maxima within $C/T^2$. Take
$\beta$ arbitrarily small and use the wider upper bound.
The intermediate $\gamma$ follow by inclusion with adjusted
constants.

For (16) fix one such $\beta$, and take instead
$R=2q(1+T^{-\beta/2})/T^2$. The same construction still
has $N\le T$ by (18): $qD_*=\sqrt{2q/R}(1+O(R))$ and the
relative error in $D$ is $O(T^{-\beta})$. The matching lower
bound follows from the second identity in (18), since every
candidate that could improve the upper bound has $r=q$.
This gives (16) with $b=\beta/2$.

At the exact radius $2q/T^2$ there are eventually no examples
below $q$ since (18) gives $|m-q|N^2>2q$ there. Above $q$
one needs $T-O(1/T)\le N\le T$, allowing at most one integer
trace and then one height. The window is attained for infinitely
many $T=N$ by the construction. It is empty for infinitely
many integral $T$ since $qD=N$ requires the numerator of $q$
to divide $N$. The trace constraints here are essential.

## The threshold also at $31/7$

Formula (16), the zero result for $C<2q$ at $\gamma=2$,
and the statements at the exact boundary extend to $q=31/7$.
For (17) with $\theta=0$ we get **at least**
$\rho^{-\delta+\beta+o(1)}$ heights, where
$.5121916<\delta<.5121917$ is the dimension of the
[deterministic subsystem at 201](../2026-12-29-transpose/count.md).
Consequently the central lower bound is $T^{\delta+o(1)}$
at $C>2q$. We make no matching upper count assertion at this
third point.

Here are the changes. Take the
[entrance and returns to 201](../2026-12-29-transpose/guards.md#a-larger-family-at-317)
with the same notation for $A,B$. Then
$[B]M=7C_q[A]$ with $M=(-21,16,7,-3)$ in row order.
In the cited projective convention the sign is fixed by
the bottom right entry after multiplying by $[J_e][B]^{\mathsf T}$
since the following two products are positive.

| $e$ | $J_e$ | $M[J_e]$ |
|---|---|---|
| $+1$ | `121112` | $(8,23,23,60)$ |
| $-1$ | `12111112112` | $(145,374,374,965)$ |

At the far join $AJ_e B^*$ the longest active suffixes on
either side are `31` and `13` respectively. The
[test](distinct.py) rules out every ban in `31`, $J_e$,
`31` concatenated. This suffices by reversal as in the cited
entrance check. Thus the ceiling $377849/85340<q-1/1100$
holds away from the mark by the same radius-four argument
and the same finite check within four sites of it. The
maximum is within $10^{-6}$ of $q$, using the checked initial
arms and an exact continuation. The trace identity, renewal
for the lower count and primitive multiplicity now hold
as above with 7 in place of 10. Use fixed $L=B_0$ and
empty $E$, choosing the two loops in the deterministic
graph starting at the singleton 201, with paired lifts.
The discriminants are $\pm196$. For the arithmetic lower
bound on distance, only rational separation, (1) and
$D\asymp N$ are needed, regardless of any choice of graph.
