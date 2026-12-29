# A single uniformly isolated mode and all-length open-word estimates

Use [the independent minimum-test bounds](foundation.md). Fix $t$,
write $s_0=d(t)$ and $\mu_l(v)={\bf1}_{V_l(t)}(v)\ell_v^{s_0}$.
These finite measures on words have total mass between 1 and $C$.
The constants below are uniform in $t$, although the block size
and constants depend on the fixed alphabet. This proof only uses
minimum-test families, not any finite presentation of the actual shift.

## 1. The adjacent-block operator

Fix a block length $b$, to be chosen large. On the finite Hilbert space
$\mathcal H=L^2(\mu_b)$ define the kernel
$$
 K(U,V)={\bf1}_{\,UV\in V_{2b}(t)}(1+r_U x_V)^{-2s_0},
 \qquad (Kf)(U)=\int K(U,V)f(V)\,d\mu_b(V).
$$
Kernel products always integrate the shared block variable with
$\mu_b$. All entries are nonnegative, bounded by 1 and either zero
or bounded below by $1/4$.

For sufficiently small fixed $c_0>0$ and $1\le j\le e^{c_0 b}$,
$$
 \langle 1,K^{j-1}1\rangle\asymp1,\qquad
 \sup_{U,V}K^j(U,V)\le C.                         \tag{K1}
$$
For the first estimate, iterate the continuant product formula.
The kernel product times the independent block weights agrees with
the weight of their concatenation up to $\exp(O(j2^{-b}))$: at
any join the preceding reverse fraction can be replaced by that of
its last whole block, changing it by at most $2^{1-b}$.
Actual words are allowed by all the pair tests and have total
weight $\ge1$, giving the lower bound. For the upper bound, every site
outside the first and last block lies inside one of the two
adjacent pairs with at least $(b-1)/2$ letters to each edge.
The pair's sitewise minimum is at most $t$. In any extension,
the contributions differ by at most $C2^{-b/2}$ from those minima,
so the inner word belongs to $V_{(j-2)b}(t+C2^{-b/2})$.
The higher parameter is treated on the next alphabet if necessary:
the old minimum-test word still passes on the larger alphabet,
and the pressure zero changes by at most $C 2^{-Db/2}$ by
the cross-boundary estimate at the end of the foundation.
By (F), its weight sum at the higher exponent is bounded, and
returning to $s_0$ costs at most
$\exp(Cjb\,2^{-Db/2})$ by the Hölder bound and the lower length
scale bound. Sum the two end blocks by the uniform length estimate.
Small $j$ (including $j=1,2$) are bounded directly.
Taking $c_0$ small proves (K1)'s scalar estimate. Its kernel
estimate follows by dropping the first and last link factors
(bounded by 1) and using the scalar estimate for the intervening chain.

Write $R(U)=\int K(U,X)d\mu_b(X)$ and
$L(V)=\int K(X,V)d\mu_b(X)$.
For each fixed $\delta_0>0$ and all sufficiently large $b$,
$$
 R(U),L(V)\ge\delta_0\quad\Longrightarrow\quad
 K^2(U,V)\ge c(\delta_0)>0.                        \tag{K2}
$$
Indeed the family of words $X$ with $UX$ passing the pair test
has mass at least $\delta_0$. If its prefix tree up to length $m$
had no vertex with branches 1 and $\ge3$, its full weight would be
at most $C e^{-\lambda m}$ by the unsplit-tree bound and the
uniform remaining length sum. Fix a sufficiently large $m$
depending only on $\delta_0$; there is such a split after some
prefix $P$ of length $<m$. By reversal obtain another split
after $Q$ coming out backwards from $V$.

For any safe-under-all-exteriors word $Z$ of the required length
let $X=P2Z2Q^{\rm rev}$. We check both pairs $UX$ and $XV$.
At every site of $UP$, choose from the two old continuations
of $UP$ the branch at which the outward contribution is larger
(according to the parity from the site to the split).
Replacing it by the actual 2-leading tail of $X$ strictly
decreases that contribution even with all the new right letters
specified. The old left-extremal tail remains an allowed exterior
for that site's minimum in $UX$. The same argument from $V$
backwards verifies $Q^{\rm rev}V$ even with all its new left
letters fixed. For the sites of $Q^{\rm rev}$ in the other
pair $UX$, take the actual missing $V$ and the chosen far
exterior as part of the freely tested exterior, and similarly
for sites of $P$ in $XV$ use the missing $U$. The middle
$Z$ is safe for all surroundings and the added digits 2
have height $<4$. This proves both pair tests and, by
factoriality, $X\in V_b(t)$. Their mass is bounded below
uniformly by the safe-word supply in (F), since the specified
attachments have bounded length and the lower product bound
applies. Both nonzero kernel entries in the integrand are
$\ge1/4$. This proves (K2).
In particular no irreducibility or positivity theorem for the
actual infinite shift is being assumed.

### Rank-one separation

Put $T=K^2$.
We show the two-by-two minors of its powers decay exponentially,
uniformly whenever $2j\le e^{c_0b}$:
$$
 \sup_{U_i,V_i}\left|\det[T^j(U_i,V_l)]_{i,l=1,2}\right|
 \le C e^{-c_1 j}.                              \tag{K3}
$$
Use the two-row Cauchy--Binet expansion over intermediate pairs
of block values. In detail the determinant is the integral of
the product of the $j$ one-step two-row minors, divided by
$2^{j-1}$; the factor follows by swapping the two intermediate
variables at every junction and expanding the minors.
For each one-step minor, its absolute value is bounded by the
sum of the two nonnegative permutation products of $T$ entries.
When both departures have $R\ge\delta_0$ and both arrivals have
$L\ge\delta_0$, (K1) and (K2) bound all four entries above and
strictly below, so the last inequality improves by a factor
$1-\alpha_{\delta_0}<1$.
On the part of the integral where at least half of the steps are
of this type, expand all permutation products, discard the
remaining restrictions, and relabel the two paths at each
junction. Each of the $2^j$ product integrals is bounded by
(K1), since it is a product of two $T^j$ kernels.
The resulting bound after division is
$C(1-\alpha_{\delta_0})^{j/2}$.

On the complementary part designate at least $\lfloor j/8\rfloor$
nonadjacent failing steps, neither the first nor the last,
for all sufficiently large $j$. (Greedily pick every second failing
step after omitting the endpoints; this leaves more than the
specified number.) Mark at each such step one of its four low
row/column variables. The number of choices is at most $C_3^j$,
independent of $\delta_0$. After expansion and relabeling into
the two paths, integrate the free segments between designated
steps; each has positive length and hence a uniformly bounded
kernel by (K1). The designated steps have disjoint variable
pairs, so integrate their endpoints independently. On the
marked path one has
$$
  \iint_{R(U)<\delta_0} T(U,V)\,d\mu_b(U)d\mu_b(V)\le C\delta_0,
$$
because $\int T(U,V)d\mu_b(V)\le C R(U)$; the analogous
column estimate follows the same way. The other path's integral
is bounded. Thus the complementary contribution is at most
$C_4^j\delta_0^{\lfloor j/8\rfloor}$, with $C_4$ independent of
$\delta_0$. Choose $\delta_0$ small enough, then $b$ large enough
for (K2); this proves (K3), with a constant covering bounded $j$.

Here is specifically how the minor bound yields the required
operator gap. Fix a large even $l=2j$ and put $B=K^l$.
Its exterior square has Hilbert--Schmidt norm $O(e^{-c_1 j})$
from (K3) and the bounded mass of $\mu_b$. The operator norm
of that square equals the product of the two largest singular
values of $B$ (take a singular-value decomposition). By (K1)
both $\|B\|$ and $\|B^2\|$ are bounded above and away from zero.
A singular expansion therefore writes
$B=\lambda u v^*+E$ with $c\le\lambda\le C$,
$u,v$ unit nonnegative vectors, and $\|E\|\le C e^{-c_1j}$.
Nonnegativity of the top singular vectors follows by taking
componentwise absolute values in the maximizing bilinear form.
The lower bound on $\|B^2\|$ forces
$a_0=\lambda\langle v,u\rangle\ge c'>0$ for large $j$.

Choose $l$ large enough that on two fixed-radius circles, one
about $0$ and the other about $a_0$, the rank-one resolvent
perturbation is small. For example take radii
$r_0=\min(1/4,c'/4)$ and use the explicit rank-one projection
$uv^*/\langle v,u\rangle$ to bound the unperturbed resolvent
uniformly. The Neumann series ensures uniform bounds for the
perturbed resolvents and persistence of projection ranks along
the perturbation parameter. Hence $B$ has a simple positive
eigenvalue outside the zero disk and a uniformly bounded
projection; the complementary powers obey $O(r_0^m)$ by
contour integration. Positivity of the simple eigenvalue and
of an eigenvector follows from the finite Perron theorem for
the nonnegative matrix. Since $K$ commutes with $B$, its
action on the leading line is a positive scalar $\theta$,
and the complementary powers inherit exponential decay (use
the bounded finitely many remainder powers of $K$ up to length
$l-1$). We have proved
$$
 K=\theta\Pi+S,\qquad
 \Pi^2=\Pi,\quad \operatorname{rank}\Pi=1,\quad
 \Pi S=S\Pi=0,\quad \|\Pi\|\le C,\quad
 \|S^m\|\le C\rho^m\quad(\rho<1).                 \tag{K4}
$$
The projection is not assumed orthogonal. Finally (K1) at a
length $m$ tending to infinity with $b$, together with (K4),
gives $\theta^m\asymp1$ since $1\le\|\Pi\|\le C$ and
$\|K^m\|$ is between two positive constants. Thus
$\theta\to1$ uniformly as $b\to\infty$.

## 2. Exact cut expansion and summability

Now keep $t$ fixed and permit prescribed block lengths $l_i\ge b$.
At exponent $s=s_0+\zeta$ also allow a perturbation $u\Phi(w)$,
where $\Phi$ is the sum in a word of a fixed real observable
of windows of length $h\le b$, bounded by 1. For nonzero
perturbations require $b\le l_i\le 2b$ and
$b(|\zeta|+|u|)\le1$. Use the product of $\mu_{l_i}$
as the measure of the block variables. Zero perturbations
permit arbitrary $l_i\ge b$, essential for later end laws.
For an interval $I$ of consecutive blocks define $w_I$ by
concatenation,
$$
 W_I = {\bf1}_{V(t)}(w_I)
       {\ell_{w_I}^{s}e^{u\Phi(w_I)}
          \over \prod_{i\in I}\ell_{v_i}^{s_0}},
 \qquad a_i=W_{\{i\}} .
$$
The adjacent link $K_i$ is the pair-test factor
$(1+r_{v_i}x_{v_{i+1}})^{-2s}$ times the observable correction
for the windows crossing that link; include the indicator
of the pair test. Thus $W_{\{i,i+1\}}=a_i K_i a_{i+1}$.
Every length-$h$ observable window crosses at most one link.
All one-block and link factors are bounded; any interval weight
is bounded by $C^{|I|}$, since at nonzero perturbation the digit
length is at most $2b|I|$.

For an internal cut subset $E$, let
$$
 F_I(E)=\prod_{i\in E}K_i\prod_{J\in\mathcal P(E)} W_J,\qquad
 D_I=\sum_{E}(-1)^{|E|}F_I(E),                  \tag{C1}
$$
where $\mathcal P(E)$ lists the segments between cuts. Expanding
the right side of
$$ W_I=\sum_E\prod_{i\in E}K_i\prod_{J\in\mathcal P(E)}D_J \tag{C2} $$
gives coefficient $\sum_{E\subset E'}(-1)^{|E'\setminus E|}$
for each eventual cut set $E'$. This is 0 except when $E'$
is empty, yielding the identity. A singleton correction is
$a_i$ and a two-block correction is identically zero.

For an interval $J=[i,j]$ of at least three blocks let
$A_J$ be the indicator of a minimal failure: $w_J$ fails the
minimum test but both deletion words $w_{[i+1,j]}$ and
$w_{[i,j-1]}$ pass. Then a failing concatenation always has
a failing link or one such interval: descend to a minimal
failing subinterval, using factoriality. Also put
$$
 L_J=s\,\log{\ell_{w_J}\ell_{w_{[i+1,j-1]}}
                  \over\ell_{w_{[i+1,j]}}\ell_{w_{[i,j-1]}}},
 \qquad B_J=e^{L_J}-1 .
$$
The log ratio is real before multiplication by $s$; all scales
are positive. Its telescoping form compares the derivative weight
of the first block under two tails agreeing through the intervening
blocks. Hence from the continuant identity
$|B_J|\le C\,2^{-b(|J|-2)}$. Combining these multiplicatively
gives
$$
 F_I(E)=
 \left(\prod_{i\in I}a_i\prod_{i\text{ internal}}K_i\right)
 \prod_{\substack{J\subset I,\ |J|\ge3\\
                  E\text{ avoids interior links of }J}}
            (1-A_J)(1+B_J).                    \tag{C3}
$$
For an explicit check of this identity: a bad internal pair
annuls both sides irrespective of whether its link is cut;
otherwise a failing segment is precisely one containing a
minimal failing $J$. The sums of mixed endpoint differences of
$\log\ell$ telescope to the log scale of each individual segment.
The observable correction factors cross at most one link,
so the one- and two-block factors already account for them
exactly. This proves (C3) at complex perturbations as well.

### The cost of one long failure

For $k=|J|\ge3$ the product mass of $A_J=1$ is
$$
 \int A_J\,d\!\prod_{i\in J}\mu_{l_i}\le
                   C^k e^{-c b(k-2)} .          \tag{C4}
$$
Choose a failing site in the concatenation. Delete a remote
end block (one that does not contain the site). Its minimum
now passes; the full minimum lies inside an interval
$(t,t+C2^{-p}]$, where $p$ is the number of intervening
digits between the site and deleted block in that direction.
The opposite arm's contribution is unchanged. Use the
[block-product concentration lemma](foundation.md#3-a-block-product-concentration-lemma)
on those $p$ contiguous digits, after fixing all other letters.
The mass at this site is at most $C^k 2^{-s_0 p}$,
even when the segment of $p$ letters crosses many block cuts.
Let $m$ be the total digit length of the interior $k-2$
blocks. For a site of the first block choose deletion of the
last: $p\ge m$ plus its distance inward from the end of
the first block. Sum geometrically over the sites, even when
that first block is arbitrarily long. For the last block
use the reversed argument. For an interior site choose the
farther end, giving $p\ge(m-1)/2$, and sum its at most
$m$ positions. As $m\ge b(k-2)$ and $s_0>D$, this proves (C4)
with a uniform positive $c$.

### Cancellation covers every link

Expand only the $1+B_J$ factors of (C3). For a chosen
subfamily of $B$ factors, dependence on a given cut link
is through these selected intervals and the intervals with
$A_J=1$. If none of their interiors contains that link, toggling
the cut leaves the summand invariant while reversing its
sign in (C1). Therefore only collections covering every
internal link can contribute. For every such cover choose
disjoint intervals of total block length at least $k/3$ by
greedily selecting a longest interval then removing all that
meet it. Removed intervals lie in the triple enlargement of
their chosen interval, and every block is in the original
cover. Label the selected intervals by failure or $B$.
There are at most $C_1^k$ possible such disjoint labelled lists
(mark beginning/end of each interval and its label). For each
list keep its necessary failure indicators and selected
$|B_J|$ factors; sum all the other $B$ choices freely at cost
$$
 \prod_J(1+|B_J|)\le
             \exp(Ck2^{-b}) .
$$
Do **not** expand the failure factors: their values are
zero or one and imposing just the selected failures is an
upper bound. This avoids a factor exponential in the number
of failing intervals. The cut choices have at most $2^{k-1}$
terms. Their prefactors, the unconstrained independent
block masses, and the possible selected lists are all
bounded by constants to the power $k$.
On disjoint selected intervals the integrals factor and
each costs either (C4) or $C2^{-b(|J|-2)}$.
Each such interval has $|J|-2\ge |J|/3$, and their total
length is at least $k/3$. After increasing $b$ to absorb
the constant powers, for all $k\ge3$,
$$
 \|D_I\|_{L^1(\prod\mu_{l_i})}
          +\|D_I\|_{L^2(\prod\mu_{l_i})}\le
                C e^{-c_2 b k}.                 \tag{C5}
$$
For the second norm use the crude pointwise bound
$|D_I|\le C^k$ from (C1) and the first norm, reducing
$c_2$ and further increasing $b$ if needed. All constants
remain independent of the exceptional end block lengths
when unperturbed, and hold uniformly for the stipulated
complex perturbations.

## 3. Simple pole for open blocks

Choose one ordinary length $b$ large enough for all preceding
bounds, to be fixed from now on. For $j\ge2$ integrate the
interior variables of the correction on $j$ ordinary blocks;
denote the resulting kernel on $L^2(\mu_b)$ by $D_j$.
Use the multiplier $D_1=a$ for one block. Define $R_j$
from the full word weight instead of its correction, again
using the one-block multiplier. Write
$D(z)=\sum_{j\ge1}z^jD_j$, $R(z)=\sum_{j\ge1}z^jR_j$,
and $K_*$ for the perturbed ordinary link.
The integral of (C2) gives, as a formal power series,
$$
  R(z)=D(z)+D(z)K_*R(z)=(I-D(z)K_*)^{-1}D(z).
                                                        \tag{O1}
$$
There are no guessed kernels: adjacent correction segments
join by exactly one link and each interior block is integrated once.
The multiplier convention means that a single shared variable
is integrated only once when a singleton segment occurs.

The series for $D$ is uniformly analytic on $|z|\le2$.
To see this for $j\ge2$, (C5) and Cauchy--Schwarz in the
interior block variables bound the Hilbert--Schmidt norm
of $D_j$ by $C^j e^{-c_2 bj}$. In particular $D_2=0$ and at
zero perturbation $D(z)=zI+O(e^{-cb})$, since $D_1=I$.
At that point $K_*=K=\theta\Pi+S$ from (K4).
Choose $1<R_0<2$ with $R_0\rho<1$. On this disk
$I-zS$ is uniformly invertible by summing its powers.
With
$$ L(z)=I-D(z)K_*+z\theta\Pi $$
we have $L(z)=I-zS+O(e^{-cb})$ unperturbed; after choosing
$b$ large enough, its inverse is uniformly bounded.
At small complex perturbations (with $b$ fixed) the same
holds because $D_1$, $K_*$ change by
$O(b(|\zeta|+|u|))$ and the other terms have the uniform
exponential estimates. Choose the complex neighborhood so
that these errors are small on the whole disk.

Factor $I-D(z)K_*$ as $L(z)$ times the identity minus a
rank-one operator. Its remaining determinant factor is
$$
 g(z)=1-z\theta\,\operatorname{tr}(L(z)^{-1}\Pi).
$$
Since $(I-zS)^{-1}\Pi=\Pi$ and $\theta\to1$ uniformly,
$g$ is uniformly close to $1-z$ on the disk, and in
particular on its boundary and a small fixed circle about
$1$. Rouché's theorem gives exactly one zero $z_*$ there,
simple, close to 1. It is holomorphic in the perturbations
by the simple-zero implicit function theorem (and real
positive at real perturbations). The rank-one inverse formula
shows that the only possible pole of (O1) is simple and its
coefficient $Q$ in the form $(1-z/z_*)^{-1}Q$ has rank at most one.
Comparison on the small circle with $(I-zK)^{-1}zI$
makes $Q$ close to $\theta^{-1}\Pi$ unperturbed. Thus it
has rank exactly one after the perturbation neighborhood
is again shrunk. The analytic remainder is uniformly bounded
on $|z|=R_0$ and by Cauchy's coefficient formula,
$$ R_j=z_*^{-j}Q+O(R_0^{-j})                 \tag{O2} $$
in operator norm. All contour bounds are uniform in $t$;
we may decrease $R_0$ slightly so that $|z_*|<\sqrt{R_0}$.

Unperturbed, $\langle1,R_j1\rangle$ is exactly the
minimum-test length-$bj$ sum at $s_0$, hence bounded above
and below by (F). In (O2), a zero scalar coefficient
$\langle1,Q1\rangle$ would contradict the lower bound,
and $z_*\ne1$ would contradict one of the bounds. Therefore
$z_*=1$ and $\langle1,Q1\rangle\ge1$. At small real
perturbation the scalar remains nonzero uniformly by
holomorphic continuity and the contour bound.
The exponential rate per digit of these open sums is
$-b^{-1}\log z_*$. This is the actual word pressure:
the same middle-factor compactness proof in the
[foundation](foundation.md#1-pressure-and-a-uniform-loss-for-unsplit-trees)
applies to weights $\ell_v^{s}e^{u\Phi(v)}$ at real
perturbations, since factorizing them across a cut
costs just a constant (bounded distortion and the bounded
number of crossing observable windows). Fekete's lemma
with that additive constant gives an actual pressure limit
over all lengths. Comparing $m$-blocks in the minimum-test
family to actual word blocks bounds the former rate by the
length-$m$ actual log mass divided by $m$ plus $O(1/m)$;
take the infimum as $m\to\infty$. The reverse inclusion
is immediate. Consequently
$$ P_t(s,u)=-b^{-1}\log z_*                  \tag{O3} $$
is a bounded holomorphic continuation on a uniform
small polydisk. The branch of the logarithm is fixed
near $1$; for real parameters the pressure is independent
of the ordinary block length. In particular the analytic
continuations obtained from any two sufficiently large
ordinary lengths agree on their common polydisk by
the identity theorem (successively in each variable).

## 4. Arbitrary long unperturbed end blocks

At zero perturbation distinguish a first block of length
$l_1\ge b$, then $k$ ordinary blocks, and a last
block of length $l_2\ge b$. Leave the two end blocks
as separate variables. Let $A_i$ be the kernel from
the first end through a correction segment containing
that end and $i$ of the ordinary blocks, and then one
outgoing link to the next ordinary block (integrate
the $i$ internal ordinary variables). Let $B_j$ be
its right-end counterpart with incoming link.
Their Hilbert--Schmidt norms are at most
$Ce^{-cbi}$ and $Ce^{-cbj}$: for $i=0$ this is the
bounded link using the uniform end mass, for $i=1$
two-block correction is zero, and for $i\ge2$ use
(C5) and Cauchy--Schwarz. Crucially no factor depending
on $l_1,l_2$ is needed.

In (C2), if the two end segments are distinct with
nonempty ordinary remainder, their contribution is
$$ \sum_{i+j<k} A_i R_{k-i-j}B_j. $$
The omitted configurations have either one segment
covering both ends, or exactly two adjacent end
segments and no ordinary remainder. The first costs
$Ce^{-cbk}$ by (C5) after integrating interior variables.
In the second, the two end segment variables are disjoint
and the single direct link is bounded, so the
Hilbert--Schmidt estimate is $Ce^{-cb(i+j)}$ by
(C5) and Cauchy--Schwarz; sum the $k+1$ choices
with $i+j=k$. These are $O(e^{-c'k})$.
By (O2), replacing each remaining $R_m$ by $Q$ has
total Hilbert--Schmidt cost $O(e^{-c'k})$ by geometric
convolution (reduce the exponent to absorb a polynomial
factor in $k$). Extending the sum of the $A_i,B_j$
to infinity costs the same. Thus the joint end kernel
has the rank-one limit
$$  \big(\sum_{i\ge0} A_i\big) Q
                      \big(\sum_{j\ge0} B_j\big)          \tag{O4} $$
with $O(e^{-c'k})$ Hilbert--Schmidt error, also an
$L^1$ error by the bounded end masses. The limiting
kernel is nonnegative as a limit in this finite end
space, has rank one, and has mass between $1$ and $C$
from (F).

Project to $m$ first and $m$ reversed last letters
of the two ends. For each total length residue modulo
$b$, take end lengths between $m+b$ and $m+2b-1$
to realize that residue; on its progression the
$L^1$ error is $O(e^{-c(n-2m)})$. Bounded $n-2m$
can be absorbed into the constants by (F).
Repeat this construction with ordinary block length
$b+1$. Every residue progression modulo $b$ has an
infinite intersection with every one modulo $b+1$.
The projected limits on any such intersection are
therefore equal, so a single limit works for **all**
integer lengths. For different $m$ the limits are
compatible under projection. Their mass $a_t$ is
independent of $m$ by forgetting both ends.
Rank-one positivity means each joint law is a product
after normalization; reversal invariance makes its
two factors equal. Consistency gives one probability
$\kappa_t$ on infinite one-sided words, with
$$
 \left\|\mu_n\big|_{\text{two }m\text{-letter ends}}
       -a_t\,\kappa_t^{(m)}\otimes\kappa_t^{(m)}
 \right\|_{\rm TV}\le C e^{-c(n-2m)},\qquad
             1\le a_t\le C .                     \tag{O5}
$$
Here the second end is read backwards, and no word
renormalization occurs before taking the marginals.
Finally fixing a prefix $v$ in the open word sum
costs at most $C\ell_v^{s_0}$ by factoriality,
submultiplicativity, and the length bound on the remainder.
Passing to the limit preserves this cylinder upper bound
for $\kappa_t$ (and even the factor $a_t^{-1}\le1$).
