# Closing the expansion and exponential mixing for all lengths

Continue the [independent open-word reconstruction](operators.md).
In particular (O3), (O2), (O5) are already obtained using one
ordinary block size and a summable correction series. This chapter
proves circular normalization, the stationary law, and uniform
mixing; no assumption on regularity of a spectrum or derivative
of the dimension function is made.

## 1. Exponentially accurate circular expansion

Take $k\ge3$ consecutive blocks in cyclic order, lengths at least $b$
(also at most $2b$ for nonzero perturbations as before). In a
periodic digit word $w$, let $H(w)$ be the maximum of all
periodic Perron heights, and let
$\lambda(w)=-\log |F_w'([0;\bar w])|$.
The full periodic weight relative to the product block mass is
$$
 W^\circ={\bf1}_{H(w)\le t}\,
          \frac{e^{-s\lambda(w)+u\Phi^\circ(w)}}
               {\prod_i\ell_{v_i}^{s_0}},
$$
where $\Phi^\circ$ sums the fixed-window observable over
the cyclic digit positions. Words having a block outside its
minimum-test family have zero periodic weight.

On the circle there are $k$ links. Let $\mathcal P(E)$ be
the linear segments obtained from a nonempty cut subset
$E$. Define
$$
 \widetilde W^\circ
 =\sum_{E\ne\varnothing}(-1)^{|E|+1}
                    \prod_{i\in E}K_i
                    \prod_{J\in\mathcal P(E)} W_J .
$$
Expanding the linear corrections (C1) into the following
alternative expression gives coefficient
$\sum_{j=1}^m\binom mj(-1)^{m-j}=(-1)^{m+1}$ for a
final nonempty cut set of size $m$:
$$
 \widetilde W^\circ=
          \sum_{E\ne\varnothing}
             \prod_{i\in E}K_i\prod_{J\in\mathcal P(E)}D_J .
                                                        \tag{C6}
$$
The claim is
$$
 \|W^\circ-\widetilde W^\circ\|_{L^1(\prod\mu_{l_i})}
                    \le C e^{-cbk}.                      \tag{C7}
$$

For clarity define an uncut product $G$ on the whole circle:
take all singleton and link factors, and all factors
$(1-A_J)(1+B_J)$ over every oriented interval $J$ of
three through $k$ consecutive blocks, allowing all
starting blocks. For nonempty cuts restricting the latter
product to intervals avoiding the cuts internally is exactly
the linear identity (C3) on each cut segment. This remains
true for one cut and a segment of length $k$: exactly one
oriented full interval avoids that cut. Thus the difference
$G-\widetilde W^\circ$ is the alternating sum over all cuts,
including the empty set.

The cancellation/cover proof of (C5) works also on this
circle. If an internal link is uncovered by the actual
minimal failing intervals and the selected $B$ intervals,
the two choices of that cut cancel. Every surviving collection
covers all blocks. Choose disjoint intervals greedily of
largest length, removing intersecting ones; their triple
enlargements cover the original collection also on a circle
(an interval of length larger than $k/3$ may have its triple
enlargement equal to the whole circle). The total selected
length is at least $k/3$. The disjoint lists have at most
$C^k$ possibilities (mark endpoints, wrap and label); each
interval uses each of its blocks at most once. The bound (C4)
therefore applies on these disjoint intervals and their
product masses factor. The product over all remaining $B$
choices is still at most $\exp(Ck2^{-b})$, since there are
$k$ starts at each length. The same estimate gives
$\|G-\widetilde W^\circ\|_1\le Ce^{-cbk}$.

It remains to compare $G$ to the **actual** cyclic weight.
First ignore the test factors. At each fixed starting block,
the endpoint mixed differences $L_J$ over all lengths
three through $k$, together with its one- and two-block
scale factors, telescope to the log derivative weight of
that block evaluated on the tail consisting of the next
$k-1$ blocks with terminal zero. This follows directly by
telescoping
$\log\ell_{v_i\cdots v_j}-\log\ell_{v_{i+1}\cdots v_j}$
in the ending position $j$, and using the continuant
product identity. The true periodic continuation shares
those $k-1$ blocks, so its derivative log differs by
$O(2^{-b(k-1)})$ per block. The cyclic observable is
accounted for exactly, since its windows cross at most
one link. Hence the relative scale error is
$\exp(O(k2^{-b(k-1)}))-1$ and the absolute weight,
even without tests, is at most $C^k$.
With respect to the product block measures the integrated
weight error is $O(e^{-cbk})$ after enlarging the fixed
ordinary length.

An actual safe cycle passes every interval test. If all
intervals and links pass but the periodic extension fails,
choose a failing site and read a length-$k$ block window
centered as nearly as possible on that site's block.
It passes the minimum test, yet the actual site height
exceeds $t$. The minimum therefore lies in
$(t-C2^{-p},t]$ where
$p=b\lfloor(k-1)/2\rfloor+$ the smaller distance from
the site to its own block edges. Each side has that many
available digits; fixing the other side, the concentration
lemma bounds the product mass at that minimum by
$C^k 2^{-Dp}$. (The rotation simply reorders the
independent block variables.) The site sum inside its
own block is a geometric sum in the distance to the
nearer edge, uniformly even for arbitrarily long blocks.
The total for all $k$ blocks is bounded by
$C^k k 2^{-Db\lfloor(k-1)/2\rfloor}$, which is
$O(e^{-cbk})$ for $k\ge3$ after the same absorption of
constant powers. A test factor failing only annuls $G$,
as does the true weight if any interval fails.
This proves (C7). This comparison does not replace a
periodic maximum by a maximum in the open word;
the possible near-threshold error in that replacement is
exactly the bad event just bounded.

## 2. Periodic normalization: ordinary and distinguished blocks

For $k$ ordinary blocks let $Z_k$ be the integrated
$\widetilde W^\circ$ from (C6). For $k=1,2$ define it
by (C6) as well; these finitely many coefficients do not
need the error estimate (C7). The formal identity
$$
 \sum_{k\ge1}\frac{Z_k}{k}z^k
     =\sum_{m\ge1}\frac1m
                         \operatorname{tr}((D(z)K_*)^m)
     =-\log\det(I-D(z)K_*)                       \tag{P1}
$$
has the following multiplicity justification. Expanding
$D(z)$ on the right, an ordered composition of $k$ into
$m$ positive segment lengths yields the trace integral
for the corresponding segments and outgoing links, with
a specified cut at the origin. Allowing $k$ possible
origins counts every cut subset with $m$ cuts exactly
$m$ times. This is true on labelled positions even if
the numerical digit period is a proper repetition
(no primitive-word filter). Integration agrees under
rotation because all ordinary block lengths and measures
are the same. The singleton multiplier convention in
(O1) makes the trace product integrate each block variable
exactly once (including all-singleton decompositions).

Apply $z\,d/dz$ in (P1). By the factorization from (O1)
the determinant is $\det L(z)\,g(z)$; $L$ is invertible
on the disk and $g$ has only one simple zero $z_*$.
The log derivative has principal part $z/(z_*-z)$
and analytic remainder uniformly bounded on a fixed
circle of radius $R_1>1$ with $|z_*|<\sqrt{R_1}$.
For the bound, the matrix dimension is at most $A^b$
with $b$ now fixed, the analytic factors and their
derivatives are bounded, and the matrix inverse is
bounded on that circle. It follows by coefficient
integration that $Z_k=z_*^{-k}+O(R_1^{-k})$.
Using (C7) on the periodic word integral, and (O3) to
normalize by $e^{-bkP_t(s,u)}=z_*^k$, proves
$$
 e^{-nP_t(s,u)}
     \sum_{|w|=n,\ H(w)\le t} e^{-s\lambda(w)+u\Phi^\circ(w)}
         =1+O(e^{-cn}) \qquad (n=bk).                \tag{P2}
$$
The normalization is a statement about period words
with a specified origin, including repetitions. It
does not claim that periodic *orbits* counted once have
that normalized total.

To remove the length divisibility restriction, take
one distinguished block of length $l\ge b$ and $k$
ordinary blocks; at nonzero perturbation let $b\le l<2b$.
Insert an arbitrary bounded test $F$ ($|F|\le1$) on that
block. Define $J_{ij}(F)$ to be the kernel from the
preceding ordinary variable to the following ordinary
variable obtained by integrating the correction segment
consisting of the distinguished block and $i,j$ ordinary
blocks immediately before and after it, the test on its
distinguished variable, and the two links from/to the
boundary ordinary variables. Those boundary variables
are not integrated within $J_{ij}$. By (C5), its trace
norm is at most $C_b e^{-cb(i+j)}$: for $i+j\ge2$
use the absolute integral of the correction and the two
bounded links, and bound the finite ordinary dimension;
for $i+j=0$ the distinguished block mass is bounded
uniformly and for $i+j=1$ the correction is zero.
At zero perturbation this is independent of $l$.
If $i+j<k$, the ordinary remainder of length
$k-i-j$ has its full linear expansion $R_{k-i-j}$.
The trace of its product with $J_{ij}(F)$ is the sum
of all decompositions with that distinguished segment.
If just one ordinary block remains, $R_1$ is a multiplier:
the trace integrates the coincident two ordinary boundary
variables only once. When $i+j=k$ there is a single
distinguished segment and one closing link. Its total
contribution is bounded by (C5) and the bounded link,
and summing the $k+1$ choices is $O(e^{-cbk})$ after
reducing $c$. This argument also ensures that no large
ordinary length appears in a bound for a single segment.

It follows by (C6), (C7) that the periodic sum with
the test (not yet normalized) is
$$
   \sum_{i+j<k}\operatorname{tr}(J_{ij}(F)R_{k-i-j})
                  +O(e^{-cbk}) .                  \tag{P3}
$$
Replacing $R_m$ by $z_*^{-m}Q$ in (O2), and then extending
the index sum to infinity after normalization, yields
$$
 e^{-lP_t(s,u)}
    \sum_{i,j\ge0} z_*^{i+j}\operatorname{tr}(J_{ij}(F)Q)
               +O(e^{-c'k}),                       \tag{P4}
$$
for the periodic sum normalized by $e^{-(kb+l)P_t(s,u)}$.
The geometric bounds give the errors independently of $F$
and $l$ (the latter at zero perturbation); at nonzero
perturbation $l$ is bounded and we choose a smaller polydisk
so that $|z_*|<\sqrt{R_1}$ and the estimates absorb
normalization. In particular $e^{-lP_t}=1$ unperturbed.

For $F=1$, choose each of the residue classes modulo $b$
by selecting $b\le l<2b$. On this progression (P4) gives
one limit. Rebuild the entire ordinary-block proof with
length $b+1$; the analytic pressure is the same by (O3).
Every progression just chosen has infinitely many lengths
divisible by $b+1$, where (P2) gives limit 1. Hence
every normalized distinguished limit is 1, and its
error yields (P2) for all integer $n$. This is the
only use of changing ordinary block length; no claim
that one can increase block length arbitrarily after
taking an infinite-word limit is needed.

## 3. The stationary law and dependence on cap

At zero perturbation the periodic measure of length $n$
gives unnormalized weight $e^{-s_0\lambda(w)}$ to each period
word with its origin fixed, viewed as a point in the
bilateral shift. Its total mass tends to 1 by (P2).
Project to $m$ consecutive digits and insert any bounded
test on those digits inside a distinguished block of
length between $m+b$ and $m+2b-1$. Formula (P4) is uniform
over these tests and over the length of this block.
Choose its length per residue class of $n$ modulo $b$
as in the open-law proof. Then compare to the proof
with ordinary size $b+1$ via the simultaneous residue
classes as in (O5), so there is a unique limit for
all lengths. The total variation error to that marginal
is $Ce^{-c(n-m)}$, with bounded $n-m$ absorbed into the
constant by (P2). Consistency of the finite marginals and
invariance under rotation of the finite periodic measures
define an invariant probability $\omega_t$ on the
actual closed shift $X_t$.

For later use its cylinder weights obey
$$
             \omega_t([v])\le C\ell_v^{s_0}.       \tag{P5}
$$
Indeed for each finite period beginning in $v$, its weight
is no larger than $\ell_w^{s_0}$, since
$\lambda(w)=-\log|F_w'([0;\bar w])|\ge-\log\ell_w$.
Drop all the test restrictions except the minimum test on
the remaining word and use the upper product bound and
(F). This estimate holds for any fixed $v$ as $n$ grows.
Take the marginal limit to obtain (P5).
It does not assert a matching lower weight for every
word of $X_t$.

To verify equilibrium and uniqueness, define the bounded
one-site potential
$\Lambda(x)=2\log(x_0+[0;x_1,x_2,\ldots])$.
Its sum on any length-$n$ actual word differs from
$-\log\ell_w$ by at most $\log4$ by the derivative formula.
On a periodic word it equals $\lambda(w)$.
For any invariant probability $\eta$ the elementary finite
log-sum inequality on its digit marginals gives
$$
 h(\eta)-s_0\int\Lambda\,d\eta+u\int f\,d\eta
                      \le P_t(s_0,u) ,
$$
where the entropy per digit is the limit of its normalized
block entropies, and the finite window observable's missing
end terms are bounded by $O(1/n)$ after normalization.
By (P5), the entropy of $\omega_t$ is at least
$s_0\int\Lambda\,d\omega_t$ (take minus logs and integrate
the cylinder estimate, divide by length, pass to the limit).
Together with the preceding inequality at $u=0$ this
gives equality. Thus it is an equilibrium measure. For
any equilibrium measure $\eta$, equality at $u=0$ and
the inequality for both signs of small real $u$, with
the differentiability of (O3), force
$\int f\,d\eta=\partial_uP_t(s_0,0)$.
Taking every finite cylinder observable proves
uniqueness (the complex perturbation is verified
separately for each finite window, sufficient here).

Write
$$
 T_n(t)=\sum_{|w|=n,\ H(w)\le t}e^{-d(t)\lambda(w)},\quad
 B_n(t)=\frac1n\sum_{|w|=n,\ H(w)\le t}
                           \lambda(w)e^{-d(t)\lambda(w)} .
$$
The uniform complex bound (P2), differentiated via Cauchy's
formula on a smaller disk at $s=s_0$, gives
$$
 |T_n(t)-1|+|B_n(t)-B(t)|\le Ce^{-cn},\qquad
 B(t)=-\partial_s P_t(d(t))=\int\Lambda\,d\omega_t,
 \qquad \log2\le B(t)\le2\log(A+1).                 \tag{P6}
$$
The integral formula follows also from rotation and marginal
convergence, with the infinite fraction in $\Lambda$ uniformly
approximated by finite-window coordinates. The lower bound
comes from $\ell_w\le2^{1-n}$ and continuity of the limit.
For $a\le b$ set $\Delta=d(b)-d(a)$. Comparing period
words of the two caps at their respective zeros, the old
weights decrease by at most $C n\Delta$ times their old
value (use $\lambda(w)\le 2n\log(A+1)$).
The sum of the new weights is at most that loss plus
$|T_n(b)-T_n(a)|$. Therefore the total variation difference
of the unnormalized finite period measures is
$\le C(n\Delta+e^{-cn})$. The same estimate applies to the
difference of $B_n$ by its bounded observable $\lambda(w)/n$.
For $\Delta>0$, use
$n=m+\lceil C_0\log(e/\Delta)\rceil$ with sufficiently
large $C_0$ and the preceding marginal bounds. Thus
$$
 |B(b)-B(a)|\le C\Delta\log(e/\Delta),\qquad
 \|\omega_b^{(m)}-\omega_a^{(m)}\|_{\rm TV}
       \le C\Delta(m+\log(e/\Delta)).               \tag{P7}
$$
At $\Delta=0$ send $n\to\infty$; both differences vanish.
The Hölder bound (F) for $d$ gives Hölder continuity of $B$
(reduce the positive exponent to absorb the logarithm).

If $d$ is constant on a cap interval then the entire analytic
pressure germs near the common zero coincide, including with
any fixed finite-window perturbation. Indeed the total new
word mass at the zero is $O(e^{-cn})$ by the finite
period comparison when $\Delta=0$. For small real
$\zeta,u$ the perturbed new mass remains $O(e^{-cn/2})$
because each weight changes by at most $e^{C(|\zeta|+|u|)n}$,
whereas the perturbed common old mass is at least
$c e^{-cn/4}$ on a smaller neighborhood by (P6)
and the same per-letter bounds. Hence the exponential
pressure rates for the two periodic sums agree on that
neighborhood by (P2). Their holomorphic continuations agree
by identity. Individual words can still change along
a dimension plateau; this assertion is only about the
equilibrium law and local pressure functions.

A further consequence important for common-cap comparisons:
let $\nu$ denote the Stieltjes measure of the continuous
nondecreasing $d$ on this parameter interval. Define
$$
 P_n^*=\frac1n\sum_{|w|=n,\ A<H(w)\le A+1}
                   e^{-d(H(w))\lambda(w)}\delta_{H(w)} .
$$
The exact Stieltjes derivative of the finite sum $T_n$
on intervals $(a,b]\subset(A,A+1]$ is
$$                   \frac1n\,dT_n=P_n^*-B_n\nu . $$
Each crossing height creates the atom of the corresponding
period word, and between crossings differentiation in the
continuous monotone $d$ gives the negative term. There is no
ambiguity at a crossing for that negative term since
$\nu$ has no atoms. The chain rule for a continuous
monotone function follows, for example, by integrating
ordinary one-variable derivatives over its Stieltjes
measure. Integrating this identity and using (P6) yields
$$
 \sup_{(a,b]\subset(A,A+1]}
 \left|P_n^*((a,b])-\int_{(a,b]}B(t)\,d\nu(t)\right|
                       \le Ce^{-cn}.              \tag{P8}
$$
This is an interval discrepancy, not a total variation
bound (the finite measure $P_n^*$ is atomic).
Further smoothing and site-law comparisons are separate
results and are not used to prove (P8).

## 4. Uniformly separated observations

Still unperturbed, distinguish two blocks of arbitrary lengths at
least $b$ on a circle, values $U,V$, with $k$ and $l$ ordinary
blocks on the two arcs separating them. Leave $U,V$ as variables
with their product measures. Define $J_{ij}(U)$ just as
the one-distinguished kernel above but with $U$ left
unintegrated. Importantly,
$$
 \int\|J_{ij}(U)\|_{\rm tr}\,d\mu_{|U|}(U)
                       \le C_b e^{-cb(i+j)} .      \tag{M1}
$$
To justify the integrated norm, take absolute values of the
underlying correction before integration and use the bounded
links. Since the ordinary matrix space has fixed finite
dimension, this bounds its trace norm by a fixed factor.
Integrating $U$ and the local ordinary variables then permits
(C5). Identical estimates apply for $V$.

For distinct distinguished segments with nonempty remainders
on both arcs, use the cut expansion (C6). With $i,j$
the preceding and following ordinary counts for $U$ and
$p,q$ those for $V$, their contribution is
$$
 \sum_{\substack{j+p<k\\q+i<l}}
   \operatorname{tr}\big(J_{ij}(U) R_{k-j-p}
                        J_{pq}(V) R_{l-q-i}\big).
                                                        \tag{M2}
$$
The bounds (M1) on disjoint distinguished variables, together
with (O2), show that replacing both $R$ terms by $Q$ costs
$O(e^{-c'\min(k,l)})$ in $L^1(d\mu(U)d\mu(V))$:
for example $j+p$ plus $k-j-p$ equals $k$, so convolution of
the two rates yields an exponential in $k$ after absorbing
an index-count polynomial; the other indices are summed
geometrically. The same argument extends the index range
to all nonnegative indices. Since $Q$ has rank one,
$\operatorname{tr}(JQJ'Q)=\operatorname{tr}(JQ)\operatorname{tr}(J'Q)$
even if $Q$ is not a projection. By (P4) this is exactly
the product of the two stationary block densities.

For completeness the remaining terms must be bounded
uniformly in the length of the longer arc.
* If the distinguished segments are distinct but adjacent
  on an arc, then $j+p=k$ or $q+i=l$. At a zero remainder
  use just the one direct bounded link; for a positive
  remainder integrate its full chain via $R_m$ between
  the two links bordering it. This gives an expression
  uniformly bounded pointwise in the neighboring block
  values: the two link sections have bounded $L^2(\mu_b)$
  norm and $\sup_m\|R_m\|$ is bounded by (O2), including
  the singleton multiplier. Integrate the absolute two
  distinguished corrections before the other variables.
  They involve disjoint segments, so the bound is
  $C e^{-cb(i+j+p+q)}$. Summing over indices with at
  least one equality costs $O(e^{-c'\min(k,l)})$, by
  geometric sums in the unrestricted other arc.
* If one segment contains both distinguished blocks, it
  covers at least one entire separating arc. For example
  if it covers the $k$ arc and takes $i,j$ more ordinary
  blocks from the other arc, its absolute correction mass
  is $Ce^{-cb(k+i+j)}$ by (C5). The remaining ordinary
  chain between its outside links is bounded pointwise
  as before; if no chain remains use the direct closing
  link. Sum over $i,j\ge0$; similarly for the other arc.
  When one segment covers the whole circle, multiple
  possible single closing cuts are included in these
  sums, and their polynomial count is absorbed by the
  exponential bound.

Thus with (C7) the periodic joint law of these blocks
differs from the product of the two stationary marginal
densities by $O(e^{-c'\min(k,l)})$ in total variation.
Now for two specified finite digit intervals with $g$
intervening digits, enlarge the two distinguished blocks
on their outside ends to lengths at least $b$ as necessary,
and absorb at most $b-1$ digits of the gap into one block
to make the remaining gap a multiple of $b$. For fixed
observations let the exterior arc tend to infinity through
ordinary block lengths. The actual periodic marginal
converges to the stationary joint marginal by Section 3.
Projecting away padding gives
$$
 \|\mathcal L_{\omega_t}(U,V)-
       \mathcal L_{\omega_t}(U)\otimes\mathcal L_{\omega_t}(V)\|_{\rm TV}
                                      \le C e^{-c g}.      \tag{M3}
$$
Bounded $g$ is absorbed into the constant. It is vital
that constants do not depend on the lengths of the two
observations; this is why the arbitrary-length estimates
(C5), (O5), (M1) were verified. Increasing the observed
finite intervals to the two half-lines yields the same
bound, since cylinder sets approximate measurable sets
in total variation testing for the sum of the joint and
product measures. This is exponential absolute regularity
(in the usual $\beta$-mixing convention, up to the
constant factor in total variation).
