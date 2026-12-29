# Finding many parts of one exact slice in a small square

Continue with the [derivative selection lemma](stops.md). Require
$f',g'$ to have opposite signs. Write $\pi(x,y)=f(x)+g(y)$ and
$E_t=\{(x,y)\in K^2:\pi(x,y)=t\}$. All balls below are in the
maximum norm. For the fixed block system put $d_K=\dim_H K$.

## Two auxiliary bounds

**Approach to the diagonal.** Uniformly for $a$ with bounded sup
norm and Lipschitz constant on $K$,
$$
       \min_{x,y\in K}|x+\delta a(x)-y|\ll\delta^{1+\kappa}
                                                               \tag{1}
$$
for some $\kappa>0$ and $0<\delta<1$. This also follows from the
[diagonal estimates](../2026-12-29-diagonal/law.md). Here is a
short proof using only (1) of the derivative selection lemma.

Fix $x_*\in K$. If $|a(x_*)|\le\delta^\kappa$ use $x=y=x_*$.
Otherwise put $A=|a(x_*)|$. Choose distinct points in $K$ and
prepend copies of one fixed letter to both until their new
distance is comparable to $\delta^{1/3}$. The result is an ordered
pair $u,v$ with $v-u$ of the sign of $a(x_*)$. Use renewal starting
at $u$ with time $k=\log(|v-u|/(\delta A))$. This is at least
$\tfrac23\log(1/\delta)-O(1)$. Take a smooth bump in position
of width $\delta^{2\kappa}$ around $x_*$ and one in time of width
$\delta^\kappa$ about zero, both equal to one on the middle half.
The main term is $\gg\delta^{(1+2B_0)\kappa}$ for some fixed $B_0$,
since $\mu(B(x_*,r))\gg r^{B_0}$. Indeed a word from that point's
code of length $O(1+\log(1/r))$ has its whole cylinder in the
ball, and the smallest letter probability is positive. The
error is $O(\delta^{2\eta/3-(q+2)\kappa})$. Take $\kappa<1/3$
small enough that the main term wins. At a successful word $w$,
$$
 F_w(v)-F_w(u)=F_w'(u)(v-u)(1+O(\delta^{1/3}))
             =\delta a(x_*)+O(\delta^{1+\kappa}).
$$
We used the bounded logarithmic derivative and positive orientation.
Now $|a(F_w u)-a(x_*)|\ll\delta^{2\kappa}$, giving (1).

**Local gaps.** For the images of $K^2$ by any sum of two maps with
the given derivative bounds, every interval $J$ of length at most
one satisfies
$$
              \sum_{U}|U|^{s_0}\le C |J|^{s_0}                 \tag{2}
$$
for some $s_0<1$, using all components of the complement in $J$,
even those truncated at the edges. This is the
[local estimate](../2026-12-28-chambers/local.md#restarting-on-an-arbitrary-interval)
in its block version. To see this case directly, if the middle
half of $J$ misses the image, record that half and recurse in
the two outer quarters. Otherwise take a witness there and stop
both arms at length $c|J|$ for a sufficiently small fixed $c$.
The product image is inside $J$, and after normalizing $J$ the
two maps are in a fixed class as above. Apply the
[compact slice lemma](../2026-12-28-slices/compact.md). Recurse
in the rejected intervals. The sum of relative $s_0$ powers at
each step is bounded by a fixed constant below one, taking $s_0$
close to one. Never-stopping points have length zero. The recorded
open intervals fill the complementary intervals up to a null set,
so subadditivity and a geometric series prove (2). Translation
and a common rescaling of the maps and test interval preserve
the estimate.

## The input windows

Choose $z$ to be the fixed point of a letter $B_0'$ of the grouped
system. For $h=2^{-n}$, $\epsilon=h^b$, $l=h\epsilon^2$ as in
[(2) of the derivative selection lemma](stops.md#statement), consider
any two selected words $w,v$, one on each side, with positive
weights. Write
$$
   t_{wv}=f(F_w z)+g(F_v z),\qquad
   J_{wv}=[t_{wv}-l,t_{wv}+l].
$$
Append the same word $u=(B_0')^m$ on both sides, stopping at
length $\epsilon$. Thus $F_u z=z$. Put
$$
     A=f\circ F_w\circ F_u,\quad B=g\circ F_v\circ F_u,\qquad
                        H=h\epsilon .
$$
Both absolute derivatives are comparable to $H$ and both second
derivatives are $O(H)$. The matched derivative selection gives
$$
     \sup |A+B-t_{wv}|+\sup |A'+B'|\ll l.                      \tag{3}
$$
Indeed $(f\circ F_w)'(z)+(g\circ F_v)'(z)=O(h\epsilon)$.
Their second derivatives are $O(h)$, and all arguments after
$u$ are within $O(\epsilon)$ of $z$. Multiply by $F_u'=O(\epsilon)$
and use equality at $z$ for the values.

Let $0<\alpha<1$ be a small constant to be chosen. For **every**
stop $a$ at length $\epsilon^\alpha$ ask that
$$
                      t\in P_a=A(F_aK)+B(F_aK).
$$
Call the pair good at $t$ when $t\in J_{wv}$ and all these
requirements hold. Then, on removing the prefixes $wu,vu$, the
part of the exact slice in this product of cylinders is within
Hausdorff distance $O(\epsilon^\alpha)$ of the diagonal copy of $K$.
In fact $|A(x)+B(y)-t|=0$ implies $|x-y|\ll\epsilon$ by (3)
and the derivative lower bound. Conversely each stopped cylinder
contains both coordinates of at least one pair. This uses the
**same** $w,v,u$ for all the stops.

## Cost of the failures for one pair

For a stop $a$ set $A_a=A F_a$, $B_a=B F_a$ and $H_a=H\epsilon^\alpha$.
Their absolute derivatives are comparable to $H_a$ and their second
derivatives are $O(H_a)$. For any $t\in J_{wv}$ put
$$
     G_t(x)=B_a^{-1}(t-A_a(x)),\qquad \delta=l/H_a=\epsilon^{1-\alpha}.
$$
The map is defined on a fixed closed subinterval of $(0,1)$
containing $K$ in its interior when $\epsilon$ is small. Indeed the
argument differs from $B_a(x)$ by $O(l)$, smaller than the margin
to the endpoints of $B_a([0,1])$. We have
$$
              \|G_t-\mathrm{id}\|_{C^1}\ll\delta .
$$
First use the derivative lower bound to get the value estimate.
Then $A_a'+B_a'=O(l\epsilon^\alpha)$ by (3), and changing $B_a'(x)$
to $B_a'(G_t x)$ costs $O(H_a\delta)$. Differentiate the inverse
formula. Applying (1) and scaling back gives
$$
          \operatorname{dist}(t,P_a)\ll l\,\delta^\kappa .
$$
Every complementary interval in $J_{wv}$ therefore has length
$O(l\,\delta^\kappa)$, including the edge intervals. Use (2) after
division by $H_a$. For $s_0<s<1$, their $s$ powers sum to
$O(l^s\delta^{\kappa(s-s_0)})$. The stopped intervals have
disjoint interiors and length comparable to $\epsilon^\alpha$,
so there are $O(\epsilon^{-\alpha})$ of them. Thus the bad
heights in $J_{wv}$ have an interval cover $\mathcal U_{wv}$ with
$$
 \sum_{U\in\mathcal U_{wv}}|U|^s\ll l^s\epsilon^\omega,\qquad
 \omega=(1-\alpha)\kappa(s-s_0)-\alpha.                       \tag{4}
$$
Use component closures for nonempty gaps. A gap consisting
only of an endpoint cannot occur since $P_a$ is closed.
First fix $\alpha$ small enough that $\omega>0$ at $s=1$, then
$s<1$ so close to one that
$$
                   b\omega>(1+2b)(1-s).
$$
In particular the bad fraction of length tends to zero by a
power, uniformly over all selected pairs.

## Passing to a typical exact height

Use dyadic averages $P_m p$ of the full density $p$, as in the
compact slice lemma. Put
$$
   K^+=\{t:\liminf_{m\to\infty} P_m p(t)>0\}.
$$
We may omit dyadic endpoints. For some $s_1<1$, every $t\in K^+$
outside a set of Hausdorff dimension at most $s_1$ has a good
pair at **every sufficiently large** $n$. Here $s_1$ is uniform
over the derivative bounds.

To prove this, take any fixed $\tau>0$ and suppose $P_m p(t)\ge
\tau$ for all large $m$. Set
$$
     p_h=\phi_l*\nu_f*\nu_g .
$$
It is $O(l^{-2})$-Lipschitz by bounded total masses. Take a
fixed integer $M>2(1+2b)$ and $m=Mn$. If $P_m p(t)\ge\tau$
but $p_h(t)<\tau/2$, then on its cell of length $h^M$ we have
$p_h\le 3\tau/4$ for all large $n$. By (2) of the derivative
selection lemma the union of such cells has length
$O_\tau(h^\xi)$. Summing covers over $n$ bounds the dimension
of their limsup by some $s_1<1$ chosen with $M(1-s_1)<\xi$.

If $p_h(t)\ge\tau/2$ and there is no good pair, all contributing
pairs are bad at $t$. The weighted cover
$$
     \sum_{w,v}\frac{\|\phi\|_\infty m_f(w)m_g(v)}{l}
                \sum_{U\in\mathcal U_{wv}} {\bf1}_U
$$
is then at least $\tau/2$ there. Its weighted $s$ cost is
$O(l^{s-1}\epsilon^\omega)$ by (4) and the mass bounds. This
decays by a positive power of $h$.

Here is an elementary conversion to an ordinary cover. Replace
each interval by at most three dyadic cells of comparable length,
with the same weight on each. Add weights of identical cells.
Choose a common threshold uniformly in $(0,\tau/2)$. On every
dyadic path keep the first cell where the cumulative weight
reaches this threshold. The probability of keeping a particular
cell is at most $2/\tau$ times its weight. Every threshold covers
the indicated set off dyadic endpoints. Some choice therefore
costs $O_\tau(l^{s-1}\epsilon^\omega)$, with maximal length $O(l)$.
The sum over $n$ is finite. Increase $s_1$ to at least $s$ and
take countably many positive $\tau$ tending to zero. This proves
the claim. The same argument works in an affine normalization
of the original output interval, using its own dyadic averages.

## Local covering numbers

The set $K$ supports a probability with ball masses between
constant multiples of $r^{d_K}$ at centers in $K$, by the
[continuant estimate](../2026-12-29-diagonal/operator.md#graphs-and-measures)
or the one-vertex block argument. Thus $N_r(K)\asymp r^{-d_K}$.
Also $d_K\ge D$ by the ball upper bound of $\mu$.
The pair of maps $(F_{wu},F_{vu})$ scales distances between
constant multiples of $H$. The Hausdorff approximation on a
good pair therefore gives a ball centered on $E_t$ of radius
$CH$ in which, simultaneously for $H\epsilon^\alpha\le r\le H$,
$$
                    N_r(E_t\cap B)\gg (H/r)^{d_K}.              \tag{5}
$$
Indeed a cover pulls back to balls of radius $O(r/H)$, whose
enlargements by $O(\epsilon^\alpha)$ cover the diagonal. This
argument still works if each coordinate is sent to the actual
arm by a fixed bi-Lipschitz map. Constants may change.

Consecutive $H=2^{-(1+b)n}$ have bounded ratio, and the claim
holds for every sufficiently large $n$. Hence for every small
$R$, by taking the first radius $CH\le R$, (5) holds in some
ball of radius $R$ for every
$$
        R^{1+\lambda_0}\le r\le R,
          \qquad 0<\lambda_0< b\alpha/(1+b).                   \tag{6}
$$
When $r>H$ just use a point, since $R/H$ is bounded.
One can take $\lambda_0$ to be half the indicated upper limit.
By monotonicity and regularity the exponent cannot exceed
$d_K$ on $E_t$: the second coordinate is a Lipschitz function
of the first. In particular on the specified typical heights
the Assouad spectrum is constant at $d_K$ for
$1/(1+\lambda_0)\le\theta<1$.

## The whole image

In fact $\dim_H(\pi(K^2)\setminus K^+)<1$ uniformly. Start
from dyadic unit intervals. Repeat the proof of (2) here, using
dyadic subintervals at every step. In the middle-half case the
retained compact set in a dyadic interval $J$ belongs to $K^+$
up to dyadic endpoints. Indeed the proof of the
[compact slice lemma](../2026-12-28-slices/compact.md#an-estimate-for-averages-on-cylinders)
gives dyadic density averages at least $1/3$ at every sufficiently
fine level for the **normalized conditional** probability. The
term corresponding to the unrestricted partition at level zero
controls the absolute changes of its dyadic averages with summable
total below $1/6$, from an initial average at least $1/2$.
If $u,v$ were the stopping prefixes in $J$, the full law dominates
this probability in the original coordinates times $p_u p_v$.
At all sufficiently fine dyadic levels, the original averages
are therefore at least $p_u p_v/(3|J|)>0$. This positive number
need not be uniform. Points of the image not retained on any
step, apart from dyadic endpoints, lie on never-stopping paths,
of dimension at most $s_0$ by the contracting sum. This proves
the stronger assertion.

In particular (5)–(6) hold off a subset of the image of dimension
uniformly below one, without an extra density hypothesis. They
also hold inside **every** relatively open part of $E_t$ with
the same exponents. For this last claim use all countably many
pairs of cylinders of comparable scale, normalized by that scale
and conditioned independently. The normalized derivative bounds
remain uniform, and any relatively open piece contains such a
pair intersected with the fiber. A dyadic unit cover can always
be taken after output normalization.
