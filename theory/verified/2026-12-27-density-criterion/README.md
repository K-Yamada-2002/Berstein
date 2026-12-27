# An analytic criterion and counterexample for the density-one route

2026-12-27. This is an abstract analytical contribution, not a new
interval or global spectral gap. It uses the exact conditional setting of
the independently reviewed density-one proof ([verified proof](../2026-12-27-density-one/README.md))
at q=4.1 and the rational-center extensions.

## 1. Upgrade by regularity of the *actual averaged density*

Fix one of the matched rational centers q and either side of q in the
verified renewal/scale-averaging proof. Write S for the compact set of
proved guarded heights (e.g. 3+C(2)+C(2) at q=4.1), or the closed common
spectrum. For small r>0 that proof constructs a probability measure
nu_r supported in (S-q)/r for the positive side, and (q-S)/r for the
negative side. More precisely, it averages the laws of
s_r(t)|f_{V,n}(X)-f_{V,n}(Y)| over t in [l,u], where
X,Y are independent fixed separated padded binary CF tails,
s_r(t)=|G'(z)|/r, and the conjugate word V is piecewise constantly
chosen. Compare with the ideal average law of t Z_n, where
Z_n=|H_n(X)-H_n(Y)| lies in [a,b], 0<a<b, with l=1/(2b), u=3/a.
The actual and ideal densities f_r and g_n satisfy the existing
bound ||f_r-g_n||_1 <= C r^eta, eta>0.

The ideal density is **constant** on [1,2], not just bounded below:
for the law rho_n of Z_n,
    g_n(x) = (u-l)^(-1) integral (1/v) d rho_n(v)
            = c_n >= 1/((u-l)b)       (1<=x<=2).
In fact this formula holds on the larger interval [lb,ua]=[1/2,3].
It is simply the conditional density of the uniform variable t times
v, and does not need any regularity of rho_n.

**Sufficient criterion.** If the actual *averaged* densities have
continuous representatives on [1/2,3] with a uniform Hölder seminorm
|f_r(x)-f_r(y)| <= K |x-y|^alpha, alpha>0, then the entire annulus
[q+r,q+2r] (respectively [q-2r,q-r]) belongs to S for every sufficiently
small r. It suffices to bound the seminorm by K_r <= C r^-k with
k<alpha eta instead of uniformly.

Proof: write epsilon=C r^eta and M=|f_r(x)-c_n| at x in [1,2].
If K_r=0 use the full interval of length one. Otherwise consider the
one-sided interval of length h=min(1/2,(M/(2K_r))^(1/alpha))
next to x inside [1/2,3]. Throughout it |f_r-c_n|>=M/2. Thus
epsilon >= M h/2, and
    sup_[1,2]|f_r-c_n|
       <= max(4 epsilon, 2 K_r^(1/(1+alpha))
                                      epsilon^(alpha/(1+alpha))).
The right side tends to zero under k<alpha eta, proving positivity
everywhere in [1,2]. Each neighborhood of each such point has positive
actual probability, hence lies in the support of nu_r and in the
closed rescaled S. The two sides for all small r give an interval about
q. For just one fixed small r with this explicit error below c_n, the
one corresponding nondegenerate annulus is already proved.

One need not show this for *every* smooth change of coordinates or
even every individual convolution. It suffices to show the estimate
for the actual averaged densities built by those finitely many V
chosen at each r. A common modulus of continuity tending to zero
would also suffice in place of the power. This focuses the analytic
problem rather than asserting the missing estimate.

There is a topological limit to this simplification: at every fixed
r the piecewise constant selection of V uses only finitely many
words, with the other padded stems fixed. The support of the actual
averaged law is contained in the finite union of their compact
two-arm sumsets. If an annulus is covered by that support, Baire
category (in the annulus) implies that at least one of those branch
sumsets already contains a nondegenerate interval. Averaging may
make an analytical proof easier, but a finite mixture cannot produce
an interval solely from branch sumsets that are all nowhere dense.

A practical alternative sufficient test is: for a fixed r, let
p_j=f_r*phi_(2^-j) for a smooth approximate identity phi, normalized
integral one. Obtain any strictly positive lower bound m on p_J over
[1,2] and certify sum_(j>=J) ||p_(j+1)-p_j||_infinity < m. Uniform
convergence then gives a continuous positive representative on
[1,2], hence covers the annulus. The summability needs an actual
a-priori tail estimate (e.g. a provable geometric bound), not just
finite sampling.

A Fourier version of the first criterion gives a sharply stated
next estimate: if for some s>1/2, k>=0,

    integral (1+xi^2)^s |hat nu_r(xi)|^2 dxi <= C r^(-2k),

with an alpha in (0,min(1,s-1/2)) satisfying k<alpha eta,
then the required local Hölder estimate follows directly.
Indeed Fourier inversion is absolute by Cauchy-Schwarz since
s>1/2; apply |exp(i xi h)-1|<=C_alpha |xi h|^alpha
and Cauchy-Schwarz again to obtain a Hölder bound O(r^-k).
The precise Fourier normalization does not matter. Only the
actual averaged law needs this estimate. In contrast, converting
an L1 bound for a band-limited frequency-annulus term into an
L-infinity bound in one dimension loses a factor comparable to
its frequency; a positive but small L1 decay exponent does not
give the summability used above.

Neither condition follows from the existing L1 approximation and
uniform positive L1 frequency-annulus decay. The counterexample below
illustrates the insufficiency even for an absolutely continuous
convolution of Frostman measures of exponent greater than 1/2.

## 2. Mixed-radix counterexample, with both inputs >1/2-Frostman

Choose B_1=256, P_0=1, P_j=B_1...B_j, and B_(j+1)=P_j.
Thus P_j=P_(j-1)^2 for j>=2, all B_j powers of 2^(8), hence
B_j=1 mod 3. Put b_j=B_j^(3/4) (an integer), a_j=B_j-b_j-1.
Define the compact sets

    K_A = {sum_{j>=1} x_j/P_j : 0 <= x_j < a_j, x_j integer},
    K_B = {sum_{j>=1} y_j/P_j : 0 <= y_j < b_j, y_j integer}.

Use independent uniform digits within each set, producing independent
probability measures mu_A and mu_B. No carries occur when adding their
digit sequences since (a_j-1)+(b_j-1)=B_j-3. Consequently

    S=K_A+K_B={sum d_j/P_j : 0<=d_j<=B_j-3, integer}.

For any allowed prefix of length j-1, the last two digit intervals in
that parent mixed-radix unit interval are missing; the open subinterval
of length 2/P_j at its right end is disjoint from S. The cylinder grid
mesh tends to zero, so every open interval intersecting S at an
interior point contains a full parent interval at some later level
and a point not in S (or an entire forbidden parent). More formally
any open interval contains a complete level-(j-1) grid cell for large
j; if its prefix is forbidden its interior misses S, otherwise its
last two digit intervals do. Thus S is compact nowhere dense.

**Frostman input measures.** For mu_A, prefix mass at level j equals
1/(product a_i) <= C/P_j, since product B_i/a_i converges
(1-a_i/B_i=B_i^-1/4+B_i^-1 is summable). A grid interval of length h
meets at most h P_j+2 of the level-j all-digit cells; take j large and
get mu_A(I)<=C h. There is no endpoint atom (prefix masses vanish).

For mu_B, prefix mass is exactly P_j^(-3/4). For j>=2 and
P_j^-1 <= h < P_(j-1)^-1, write P=P_(j-1). The interval intersects
at most 3 parents and h P^2+2 children, so

    mu_B(I) <= C min(P^(-3/4), h P^(1/2))
             <= C h^(3/5).

The last inequality follows by taking the first bound to power 2/5 and
the second to power 3/5, giving P^(-3/10+3/10)=1 exactly. The finite top scale j=1 is absorbed
into C. Thus both measures satisfy D-Frostman with D=3/5>1/2.

**Convolution has density with positive power L1 smoothing.** Let
p_j(d) be the distribution of x_j+y_j, extended by zero for the last
two digits. Its point masses are <=1/a_j. If u_j is the uniform law
on all B_j digits then

    ||p_j-u_j||_1 <= 2(B_j/a_j-1) <= C B_j^(-1/4).

Indeed the sum of positive excesses over 1/B_j is bounded by
B_j(1/a_j-1/B_j), and the negative excess sum equals it.

Let f_j be the piecewise constant density on the full level-j grid
with the prefix digit probability on each interval, multiplied by
P_j. These are probability densities supported in [0,1] with
sup norm <= product B_i/a_i <= M. Comparing each level-j interval
shows exactly ||f_(j+1)-f_j||_1=||p_(j+1)-u_(j+1)||_1. Hence they
converge in L1 to a bounded density f, with
||f-f_j||_1 <= C sum_{i>j} B_i^(-1/4) <= C P_j^(-1/4).
Their weak limit is the law of the sum of the two independent
digit expansions: replacing the remaining digit tail by an
independent uniform remainder changes values by at most 1/P_j.
Therefore f is the density of mu_A*mu_B.

The piecewise constant f_j with at most P_j+1 boundary points
(including zero/one) has total variation <=2M(P_j+1).
For a translation u with 0<|u|<1 small, choose j with
P_j <= |u|^(-1/2) < P_(j+1)=P_j^2. Then
P_j>|u|^(-1/4), and
    ||f(.+u)-f||_1 <= 2||f-f_j||_1 + 2M(P_j+1)|u|
                    <= C |u|^(1/16).
For larger u absorb constants. In particular for any Schwartz
kernel psi with integral zero, psi_R(x)=R psi(Rx),

    ||psi_R*f||_1 <= integral |psi(v)| ||f(.-v/R)-f||_1 dv
                   <= C_psi R^(-1/16).

In fact the analogue holds uniformly under arbitrary smooth
bi-Lipschitz coordinate changes with fixed derivative and second
derivative bounds, not just for this convolution. To see this,
apply the same piecewise constant approximation to mu_A itself:
replace p_j in the preceding argument by the uniform law on the
first a_j digits. Its L1 deviation from u_j is exactly
2(1-a_j/B_j), giving a bounded density F_A and approximants F_A,j
with the same L1 tail estimate and total variation O(P_j).

For any C² map A with m<=|A'|<=M, |A''|<=M on [0,1], the transformed
approximant has density F_A,j(A^-1(x))/|A'(A^-1(x))| on A([0,1])
and zero outside. Its L1 error is unchanged by the change of
variables, and its total variation is O_(m,M)(P_j): in the original
coordinate use the product variation inequality with multiplier
1/|A'| (sup norm <=1/m, derivative absolute value <=M/m²), accounting
also for the two bounded endpoint jumps. Monotone change of variable
preserves total variation. Hence the preceding scale argument gives
the same uniform translation regularity of A_*mu_A. Convolution
with B_*mu_B for *any* second map B cannot increase its L1 translation
difference, since this is convolution with a probability measure.
Thus the resulting density has the displayed L1 smoothing rate
uniformly for all such smooth A, B. This does not say that the two
input measures are the same measure or that these sets are regular
continued-fraction attractors.

**Density one with power error at a rational point.** q=1/3 has
every mixed-radix digit d_j=(B_j-1)/3, since
sum (B_j-1)/P_j telescopes to 1. In its level-(i-1) grid
interval it lies exactly one third from the left boundary (the
remaining tail is again 1/3 in normalized coordinates). For
i<=j the discarded last two children are at least
1/(4P_(i-1)) from q, and q is at least that distance from
all other parents at level i-1. Given small r choose j with
1/(4P_j) <= r < 1/(4P_(j-1)). No removed open interval at levels
i<=j meets [q-r,q+r]. At level i>j at most 2r P_(i-1)+2
parents meet the window, each removing length at most 2/P_i.
Therefore
    |[q-r,q+r] minus S|
       <= sum_(i>j) (2r P_(i-1)+2)2/P_i
       <= C (r/P_j + 1/P_j^2) <= C' r^2.
Boundary points have zero measure and do not change this estimate.
Both-sided density 1 is thus present with a positive power, at an
explicit rational q, in a compact nowhere-dense arithmetic sum with
both input Frostman exponents >1/2 and a bounded convolution
density satisfying positive L1 frequency decay.

Moreover the same construction can give this power-density-one at
**any prescribed finite set of reduced rational centers in (0,1)**.
For this generalization replace B_1=256 by (1+kQ)^4, where Q is a
common multiple of their denominators and k is a large integer.
Then every B_i is 1 mod Q and still a fourth power. For each center
q its digit is q(B_i-1) at level i, an integer; choose k large
enough that these digits are all <=B_i-3. The relative position
inside every parent interval is again exactly q. Use any common
c>0 smaller than half the minimum of all q and 1-q, and enlarge
B_1 so the final two digit intervals are at least c from every q
in each normalized parent. Select j by c/P_j <= r < c/P_(j-1)
instead of the previous 1/4. The same sum gives O(r²) with one
constant for the entire finite rational set, and every other bound
is unchanged. Affine rational translation and scaling allow an
arbitrary finite set of rational centers in a bounded real interval.

**The rescaled L1 approximation itself can have microscopic holes.**
At any chosen center q write S_r=(S-q)/r, let J_0=[1/2,3],
and take h_r=1_(S_r intersect J_0)/|S_r intersect J_0|. Density one
gives ||h_r-1_(J_0)/|J_0|||_1=O(r), yet no h_r has support
containing an interval. Even these rescaled densities have a uniform
positive L1 translation exponent. Choose j by
c/P_j<=3r<c/P_(j-1), so only levels i>j contribute holes to J_0.
The number of level-i discarded intervals meeting the window is
N_i<=C(r P_(i-1)+1)<=C' r P_(i-1), and each has rescaled length
ell_i<=2/(r P_i). For any fixed 0<omega<1/2,

    sum_(i>j) N_i ell_i^(1-omega)
      <= C r^omega sum_(i>j) P_(i-1)^(-1+2omega) <= C'.

The complement of S_r in J_0 is a union of these intervals up to
a null set (and any discarded intervals contained in earlier holes
may be ignored). The L1 translation difference of an interval
indicator is at most 2 min(|u|,ell), which is at most
2 |u|^omega ell^(1-omega). Taking also the two outer window
endpoints into account and using |S_r intersect J_0| bounded below
gives ||h_r(.+u)-h_r||_1<=C |u|^omega uniformly in r.
Thus even convergence in L1 at a quantitative rate to a strictly
positive ideal density on an annulus, together with this uniform
rescaled L1 smoothing, does not imply exact annulus coverage.
This auxiliary family is normalized restricted Lebesgue measure;
it is not asserted to be the renewal-selected convolution mixture.

This is not a counterexample to the full renewal/scale-averaging
construction for the same fixed nonessentially affine CF measure.
It refutes the abstract inference from the listed conclusions
(dimension, absolute continuity, uniform positive L1 smoothing,
and uniform power-density at any fixed finite family of rational
centers) to an interval. A new pointwise/scale-consistent estimate
or actual closed return construction is needed.

## Status

All results here are analytical. The counterexample uses explicit
mixed-radix digit products, not a claim about the genuine spectra.
Section 1 is conditional; no regularity estimate sufficient for its
hypothesis has been established for the actual averaged CF density.

## 3. Nearby annuli and the scale discretization: what can actually be gained

Fix a positive target displacement h=|x-q|, and let the renewal
scale r vary in a fixed compact multiple of h, for example
r in [h/2,h]. This keeps x inside the annulus of radius r (unless
an endpoint, which is harmless). All possible n with theta^n
comparable to sqrt(r) lie in a finite set: theta in (0,1) is fixed
and the comparison constants are fixed. The selected V satisfy
|G'(z)|/r in a fixed positive compact interval, hence the derivatives
of F_u A_V are bounded below by some positive constant depending
on h and the finitely many allowed n, by
G=F_u A_V A_1^n. The return maps have a fixed uniform derivative
upper bound less than one after conjugation as in the verified
proof. It follows that the length of V is bounded for this whole
range of r; consequently the collection of physical configurations
(V,n, side) across **all** nearby scales is finite.

The corresponding physical (unscaled) probability laws do not
depend on r once these words are specified. In particular averaging
over a continuous interval of r while unscaling back to heights
can only reweight this finite family. It cannot create new support
by continuously dilating the original Cantor sets. This is different
from the ideal tZ_n average, which genuinely has a continuum of
scale factors unconstrained by digit words. The finite closed-union obstruction
therefore applies to coverage obtained by mixing all
nearby r: one branch must already have interval support.

A useful finite-scale occupation conclusion, requiring no Hölder
estimate, is immediate. Let phi be a nonnegative continuous kernel
supported on [-1,1], integral one, and phi_delta(x)=delta^-1
phi(x/delta). If the ideal density is c_n on [1/2,3] then for
x in [1,2] and delta<=1/2,

    (nu_r * phi_delta)(x)
       >= c_n - ||phi||_infinity ||f_r-g_n||_1/delta.

It is positive whenever delta exceeds C r^eta ||phi||_infinity/c_n.
Thus every x in the annulus is within delta of actual support,
which is an O(r^(1+eta)) proximity bound at the physical height
scale. The positivity holds jointly for the whole ideal flat band.
This gives no zero-distance conclusion at fixed r: delta has a
strict lower bound for this error estimate, and varying r in
[h/2,h] leaves that order of magnitude unchanged. Allowing r->0
would instead move the physical annulus to q and cease to answer
membership of the particular target x != q.

To certify a full annulus without a uniform Hölder estimate, it
would suffice to show the actual rescaled mollified densities
positive at **each** x for a sequence delta->0 (possibly depending
on x and allowing the finitely many nearby scales just discussed).
Compactness of the finite union of physical supports then gives
inclusion. Neither the existing renewal approximation nor the
abstract uniform L1 smoothing gives such positivity at arbitrarily
fine resolution; Section 2 provides explicit failures of this
inference. No new way of obtaining that fine-scale lower bound for
the actual CF family is asserted.


## 4. A second counterexample with both inputs Lebesgue-null

The previous counterexample uses one positive-measure input, so its
uniform smooth-coordinate stability should not be mistaken for a result
about two singular CF measures. One can at least retain the *untransformed*
convolution and density conclusions with both input supports null.
Use the same radix sequence B_i, and put m_i=B_i^(1/4). At
level i, take digit sets

    A_i = {0,...,m_i^3-1},
    D_i = {m_i k : 0<=k<m_i^3-m_i^2}.

Their uniform independent digits have no carries, and their digit sum
is exactly {0,...,B_i-m_i-1}: the translated first-digit
intervals overlap because m_i^3>=m_i. The largest sum is
m_i^3-1+m_i(m_i^3-m_i^2-1)=B_i-m_i-1. Thus the compact sum
has empty interior by the same full-grid argument, now missing the
last m_i children of every allowed parent. Both input supports
have Lebesgue measure zero, since at level j they consist of
at most P_j^(3/4) cylinder intervals of length P_j^(-1).

For either input, the probability of any prefix of length j is
at most C P_j^(-3/4): for the second digit set this uses convergence
of the product of (1-1/m_i)^(-1). Counting intersected parents and children
as in Section 2 gives the same uniform 3/5-Frostman estimate.
The digit-sum law has point masses at most

    m_i^2/[m_i^3(m_i^3-m_i^2)] = 1/(B_i-m_i^3),

because an interval of m_i^3 consecutive integers intersects any given
residue class mod m_i in exactly m_i^2 positions. Its L1
distance from the uniform digit law is at most
2(B_i/(B_i-m_i^3)-1)=O(B_i^(-1/4)).
The same conditional-density martingale approximation therefore
gives a bounded convolution density and
||f(.+u)-f||_1=O(|u|^(1/16)).

At each prescribed finite rational center choose the initial fourth-power
radix congruent to 1 modulo all denominators and sufficiently large
that the removed final m_i children stay a fixed normalized distance
from the center. The level-i hole length per parent is now
m_i/P_i=P_(i-1)^(-7/4) for i>=2, rather than 2/P_i.
The same window count bounds omitted length by

    C sum_(i>j) (r P_(i-1)+1) P_(i-1)^(-7/4)
      <= C (r P_j^(-3/4)+P_j^(-7/4)) = O(r^(7/4)).

Hence both inputs can even be singular with dimension at least 3/5
while the convolution has the stated quantitative smoothing and the
sum has density one at the prescribed finite rational centers but
no interval. This second example does not prove uniform smoothing
under nonlinear coordinate changes; that stronger abstract conclusion
is covered only by Section 2. Neither example satisfies the fixed
CF dynamical/renewal hypotheses in full.
