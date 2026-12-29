# Common-prefix renewal and near-diagonal law: analytical audit

Pinned source 0b625fc60ad8a61f70b95212ee6b1506af59470f.
The proof below uses the high-frequency spectral estimate in
Naud, Expanding maps on Cantor sets and analytic continuation
of zeta functions, Definition 2.1 / Theorem 2.3
(https://www.numdam.org/article/ASENS_2005_4_38_1_116_0.pdf).
We do not replace that theorem by a numerical experiment.
The result is conditional on this external estimate and
the specified primitive prefix-free graph hypotheses;
it does not establish (H).

## Setup and external hypothesis check

Let a finite primitive directed graph have outgoing
edge labels that are distinct prefix-free nonempty CF words
on digits 1,...,b, b≥2, with a branching vertex. Use J a
slight enlargement of [1/(b+1),(b+1)/(b+2)] on which all
individual digit maps are contracting, have images in J,
and have pairwise disjoint images. The same holds for
prefix-free edge images. For a path U let its continuant
scale be ell_U=d_U^-2, and r_U=c_U/d_U. Set

    k_U(x,y)=sqrt(|F_U'(x)F_U'(y)|)
            =ell_U/((1+r_U*x)(1+r_U*y)),
    t_U=-log k_U.

The exact difference identity |F_U(x)-F_U(y)|=k_U|x-y|
is special to Möbius branches. By bounded distortion
k_U≈ell_U, and t_U has bounded first and second spatial
derivatives, independent of U. Every edge increases t
by a uniformly positive and bounded amount.

Pressure sums at d=dim_H K_i are bounded and positive,
also for fixed initial and terminal vertices for all
large edge lengths. The proof is quasi-multiplicativity
with fixed-length connectors and bounded length changes;
this is as in the independent criterion proof, now with
primitivity for prescribed endpoints. Branching gives
positive d, the uniform first-level uncovered interval
fraction with bounded distortion gives d<1. Cylinder
probabilities at d are comparable to ell_U^d, giving
Ahlfors d regularity.

Use disjoint copies of J at vertices; inverse branch
intervals are F_e(J) and the piecewise analytic expanding
map is T=F_e^-1. Each image is the full target copy J
and covers exactly its prescribed allowed intervals.
The induced Markov graph is mixing because the edge graph
is primitive. Naud's non-local integrability follows
from two loops A,B based at the branching vertex with
distinct first edges. AB and BA are unequal (their first
edges differ and are prefix-free) and have equal digit
length. Thus their infinite repeated backward periodic
words give different reversed fractions r,r'. For a past
path U the roof sum at x minus that at y is
2log((1+r_U x)/(1+r_U y)); the derivative of the difference
of the two infinite pasts is
2(r-r')/((1+rx)(1+r'x))≠0 on the common target.
Both pasts can precede any outgoing interval there.
This verifies the relevant NLI condition, rather than
assuming a nonlattice condition from dimension.

Accordingly use the Naud high-frequency bound on the
one-coordinate transfer operator
L_s h_j(x)=sum_{e:i→j}|F_e'(x)|^s h_i(F_e x),
on C^1 separately on outgoing intervals:
||L_s^n||≤C(1+|Im s|)^2 theta^n for large |Im s|,
d-eta<Re s≤d and theta<1.
If a different formulation of Naud is used, any fixed
polynomial factor in |Im s| suffices, with a corresponding
smaller smoothing exponent below.

## Resolvents

The operator at d has a positive eigenfunction H and
positive conformal dual measure m; normalize m(1)=m(H)=1.
For existence take Cesàro averages of 1, using the
uniform upper/lower bounds by the pressure sums, as well
as uniform second derivative bounds to get C^1
compactness. Normalize L_d by H and average point masses
on the survivor set to obtain an invariant probability;
divide by H and normalize. Positivity at all vertex
cylinders follows by connectivity and branch weights.
Conformality is m_i(F_U E)=int_E |F_U'|^d dm_j, because
inverse branch intervals are disjoint. Hence all m_i
restrictions are Ahlfors d regular.

At Re s=d the iterates are C^0 bounded. Their derivative
bound is C(1+|s|)||h||_infty+C theta_0^n||h'||_infty,
from bounded roof derivatives and contraction. Finite
rank approximations by Bernstein polynomials with bounded
C^1 operator norm and uniformly vanishing C^0 error on
the unit ball imply essential spectral radius <1;
the estimate persists in a thin strip with multiplication
by exp(C|Re s-d|n). No eigenfunction of unit eigenvalue
modulus can vanish on all survivors, since branch images
approach the survivor sets uniformly. Normalize by H:
maximal modulus on the survivors yields equality in
the triangle inequality along every backward branch,
and the backward orbit is dense by mixing and contraction.
Thus modulus constant and branchwise phase agreement.
At s=d this gives uniqueness/peripheral simplicity by
period 1; power boundedness rules out a Jordan block.
For s=d+it≠d any unit eigenphase to a high integer
power gives a nonzero value eigen-relation on survivors
at frequency kt; extend via the same power of the C^1
normalized function times H. The Naud bound forces
decay in n for this extension, contradicting the
survivor eigen-relation. This argument avoids needing
an extension that is itself an eigenfunction off survivors.

A single simple pole of (1-L_s)^-1 at d follows on a
smaller strip by analytic perturbation and compactness
of bounded imaginary frequencies. Residue Hm/chi with
chi=int tau H dm>0, from differentiating the eigenvalue
(tau=log|T'|). On the left large-frequency bound gives
polynomial resolvent norm; on the right use absolute
iterate sum bound C(1+|Im s|)/(Re s-d) for Re s>d
by the positive roof increment. For a very narrow
right strip of width (1+|Im s|)^-4 use the estimate
at Re s=d and the Neumann perturbation of the one-step
operator of size O((1+|Im s|)|Re s-d|). Thus throughout
a strip excluding a neighborhood of the pole the
resolvent is polynomially bounded.

Now use pairs of outgoing intervals on the same copy.
Define A_s h_j(x,y)=sum_{e:i→j}k_e(x,y)^s
h_i(F_e x,F_e y). Diagonal restriction D intertwines
A_s and L_s, and E h(x,y)=h(x) is a bounded splitting.
On ker D every common nonempty word puts both arguments
in the same interval. The output value of h is
O(theta_0^n)||h||_{C^1} because the second point tends to
the first, and differentiating each argument gains
the same contraction. Differentiating the weight costs
O(1+|s|), since t_U has uniform derivative bounds;
the sum of absolute weights costs at most
exp(C|Re s-d|n). Therefore ||A_s^n|ker D||≤
C(1+|s|)theta_1^n on a smaller strip. The block
triangular decomposition now yields the same pole
and polynomial resolvent bounds for A_s. Its residue
is H2(m∘D)/chi with DH2=H. H2 is positive and uniformly
bounded below by taking the limit of A_d^n EH:
the consecutive differences telescope geometrically
on ker D, and absolute path sums of positive weights
have positive lower bounds. This two-coordinate reduction
is the central additional analytic step; there is no
new Dolgopyat estimate for pairs.

## Renewal calculation and diagonal limit

For a smooth test Phi(z,w,v) supported in a fixed
compact time range, let its Laplace transform be
hatPhi(s)=int exp(sv)Phi(v)dv. Invert on Re s>0
and sum the absolutely convergent geometric operator
series. The integrand is exp(sL)(1-A_{d+s})^-1 hatPhi(s).
Shift to Re s=-eta' in the strip. Integrate by parts
N times in v (including mixed first spatial derivatives)
with N larger than the resolvent polynomial exponent
plus two. The pole contribution and shifted integral
give, uniformly over terminal pairs,

    sum_{U:i→j} k_U^d Phi_i(F_Ux,F_Uy,t_U-L)
      = H2_j(x,y)/chi * int Phi_i(z,z,v) dm_i(z)dv
        + O(exp(-eta' L)||Phi||_{1,N}).

The starting vertex is enforced by taking Phi zero on
other copies. Empty prefixes included. This transform
sign is worth specifying: the time argument is t_U-L,
hence the inversion contains exp(sL) and k_U^s,
not k_U^-s.

Fix K=K_i and mu=m_i. Split the off-diagonal pair
measure by the maximal common edge prefix, followed by
an ordered pair x<y with distinct first edges at the
terminal vertex j. Denote terminal collection by Omega_j.
There is a fixed positive lower bound on b0=y-x on
these collections by the prefix-code gaps. Their
measures are positive for some j by branching.
Conformality gives weight k_U^{2d}. For an annular
test phi(X,(Y-X)/R), replacing the first argument of
the reversed ordering by F_Ux costs O(R||phi||_Lip)
after normalization R^-d by regularity. Both signs
are thereby included independent of parity.

Set L=-log R. The factor R^-d k_U^{2d}
equals k_U^d exp(-d(t_U-L)). In the renewal formula
use Phi_i(z,w,v)=exp(-dv) sum_{±} phi(z,±b0 exp(-v)).
Its time support is uniformly bounded for an annular
test. On each half-line change variable b0 exp(-v)
to obtain the limiting density |v|^{d-1} and factor
b0^-d. Thus for some xi>0, uniformly for Lipschitz
tests supported in |v|≤C,

    R^-d int phi(X,(Y-X)/R) dmu(X)dmu(Y)
      = C_* int phi(z,v)|v|^(d-1) dmu(z)dv
        + O_C(R^xi ||phi||_Lip),

    C_* = chi^-1 sum_j int_{Omega_j} H2_j(x,y)
                          (y-x)^-d dm_j(x)dm_j(y).

There is NO extra factor 2, since the density is
two-sided. Pass from annular smooth tests by mollification
at R^alpha, keeping away from zero; regularity controls
the mollification error and the derivative norms cost
at most a fixed power. A dyadic annular partition yields
general bounded support, applying the formula at scales
lambda R and summing normalized errors with weights
lambda^d. The omitted diagonal has zero mass by d>0.
Fixed finite disjoint entrance pieces with weighted
conformal pushforwards obey the same formula, since
cross-piece pairs vanish for small R and Taylor expansion
of each smooth diffeomorphism changes the scaling by
|F'|: the two weights |F'|^(2d), combined with the
change of density |F'|^-d, leave the claimed measure.

## Consequences verified without any image-dimension theorem

Write g(x)=x+Ra(x) with bounded Lipschitz norm of a.
Lipschitz ramps of width sigma bound the indicator of
|v-a(z)|≤h from both sides. Limiting layers have mass
O(sigma^d) uniformly, even near v=0. Take
sigma=R^(xi/(1+d)), zeta=d xi/(1+d), obtaining

    R^-d mu²{|Y-g(X)|≤Rh}
       = C_* int int_{a-h}^{a+h}|v|^(d-1) dv dmu + O(R^zeta).
    The integral ≍ h B(a,h),
    B(a,h)=int (|a|+h)^(d-1) dmu.

Fix 0<kappa<zeta. For h≥c0 R^kappa the main term
dominates uniformly, because B has a positive lower
bound. In particular dist(g(K),K)≤R^(1+kappa) for
all such maps. Product regularity shows the covering
number of the first coordinates of this tube at
epsilon=Rh is ≍R^-d h^(1-2d) B(a,h):
for the lower bound each first-coordinate ball contributes
at most C epsilon^(2d) pair mass, by the Lipschitz
bound on g. For the upper bound take a maximal
epsilon-separated collection of first coordinates
and corresponding second coordinates. Disjoint
product balls of radius epsilon/4 contribute
≥c epsilon^(2d) each and lie in the doubled tube.
Use the formula at both widths.

For near-identity projectivities a(x)=P(x)/(1+Dx),
P quadratic of coefficient norm 1. Three pairwise
separated points at distance >M sqrt u in |a|≤u
contradict coefficient normalization by Lagrange
interpolation, for fixed large M. Thus two intervals
of diameter O(sqrt u) cover the sublevel set, giving
mass O(u^(d/2)). Dyadic summation shows B(a,h) bounded
by h^(3d/2-1) if d<2/3, by 1+log(1/h) at 2/3,
and uniformly if d>2/3. Sharpness for unrestricted
projectivities follows from a double zero at a point
of K, using regularity balls and thick annuli.
A displacing map has no fixed point in K, so this
sharpness example does not prove sharpness among displacers.

If a projectivity actually displaces K, its image
within epsilon of K occupies at most two intervals
of length epsilon per complementary gap hit. The
uniform inverse Lipschitz bound and the tube covering
law imply

    # complementary gaps hit ≳
         R^-d-kappa(2d-1) B(a,R^kappa).

This is finite, since a disjoint compact image has
positive clearance. It is a necessary cost, not an
impossibility theorem for displacement: no upper bound
on how many gaps have to be used is available.

Taking translations gives density of K-K within
R^(1+kappa) of every point of [-R,R]. Thus at
r≥R^(1+kappa) its covering number in that window
is ≳R/r, at every small R. The Assouad spectrum
equals 1 for theta≥1/(1+kappa), and both quasi-Assouad
and Assouad dimension are 1; this conclusion requires
no lower Hausdorff image dimension estimate.
The elementary two-scale upper covering bound is
min(R/r,R^-d(R/r)^(2d)), since first stop one coordinate
at R, and each has boundedly many partner stopped
cylinders for a target window of radius R. If d<1/2
it proves upper box dimension ≤2d and measure zero.
In an interval of length ≳R inside [-R,R], choosing
r=c R^((1-d)/(1-2d)) makes the r-neighborhood
take a small fraction of the interval by this upper
bound, proving a gap at least r. Its largest gap is
at most O(R^(1+kappa)) by the translation bound.
These are statements about the difference set, not
gaps in the whole Markov or Lagrange spectra.

## Additional source spectrum estimates (external Moreira input)

If one imports Moreira's smooth image dimension theorem
(https://arxiv.org/pdf/1611.00933, Theorem 1), the exact
ordinary dimension follows by using full shifts built
from all length-n loops at each vertex: pressure sums
of minimum derivative s-powers tend to infinity for
s<d, so these Cantor sets approach d in dimension.
Non-essential affinity follows directly, as follows. If a C²
coordinate H made the expanding dynamics have zero second
derivative on the Cantor set, the conjugate inverse branches
and all their compositions would have zero second derivative
there too. For each such composition F_U the logarithmic
derivative chain rule would therefore yield

    H''(x)/H'(x) =
        H''(F_Ux)/H'(F_Ux) * F_U'(x) + F_U''(x)/F_U'(x)

at every Cantor point x in the tail domain. As U grows
through repetitions of AB, or repetitions of BA, the first
term vanishes uniformly, while the second has respective
limits -2r/(1+rx) and -2r'/(1+r'x). They are unequal,
a contradiction. Equal-length loop subsystems used for
dimension have at least two distinct words for large n,
and AB and BA again give distinct reverse periodic shapes.
The restriction to each full shift is a smooth regular
Cantor set on its own hull, so Moreira's Theorem 1 applies.
In this paragraph only we rely on that external smooth-image
theorem. It gives image dimension
D=min(1,2d) even for any fixed smooth two-coordinate
map with nonzero partials.

The further uniform lower-covering argument does not
assume a rate from Moreira. At two stopped prefix
intervals of lengths comparable to L, normalized
maps to their difference images form a precompact
family in C^1. This follows from compact CF shapes;
fixed smooth entrances converge after affine rescaling
to nonsingular affine maps composed with those shapes,
and bounded prefixes have only finitely many maps.
Every limit has nonzero partials. For each limit and
s<D choose a scale u<1/16 with ≥u^-s points separated
by >10u, from its Hausdorff dimension. These preimages
still separate by >8u nearby. Compactness gives a
finite subcover of choices and a positive minimum u.
Recursively stop both arms at absolute scale uL and
keep one pair per such selected point. Their images
have diameter ≤2uL and mutual separation ≥4uL.
Each level multiplies child probability by ≤u^s.
At first scale ≤r each leaf has probability
≤(r/L)^s; any r-ball meets boundedly many leaves
since the scale at their first separation was >r
and all u bounded below. Hence N_r of every image
pair ≳_s (L/r)^s uniformly.

At scale rho=R^(1+kappa), choose ≳R/rho differences
in [-R/2,R/2] separated by ≥10rho via translation
density. Stop their two coordinates at rho, yielding
disjoint separated local difference pieces, each
having ≳_s(rho/r)^s r-covering number for r<rho.
The resulting lower exponent at r=R^(1/theta) is
min(1,D+kappa(1-D)theta/(1-theta)), after s↑D.
The upper exponent is min(1,2d+d theta/(1-theta)).
For d<1/2 one may shrink kappa to <d/(1-2d)
to keep the bounds consistent. This is conditional
on the imported dimension theorem; the terminal
spectrum=1 result above is independent of that import.

## Scope

The nine-ban graph, if its strict height and dimension
data are verified, supplies the necessary gap-cost
constraint for displacing maps, but (H) remains logically
open. The additional source statement about volume
fraction of displacers uses a separate local gap
summability theorem (chambers) and is not part of
this audit. Claims about D_4.1/D_4.3 require a complete
marked-fiber presentation and safe mixing of arms,
with strict noncentral margin and explicit Lagrange
exits; checking only a pressure automaton does not
establish those. A finite core audit is reported
separately. No endpoint or interval inclusion is claimed.
