# Projective displacement criterion: independent reconstruction

Let a finite strongly connected right-resolving digit graph with digits
1,2,3 have a 1-loop and a 2-loop, possibly at different vertices a,o.
Write K_i for the allowed CF tails from i and F_b(x)=1/(b+x).
All maps act on J=[.24,.82], strictly contracting with separated digit
images. For a word U write F_U(z)=b_U/d_U+(-1)^|U| d_U^{-2} p_r(z),
where p_r(z)=z/(1+rz), r=c_U/d_U in the usual positive matrix.
In particular physical cylinder scale is L_U=d_U^{-2}, up to universal
constants, and L_U has bounded one-letter shrink. Every K_i is infinite:
connect the two loops into distinguishable equal-length loops (repeat
two different loops, or rotate their concatenation at the respective
branch). There is a common positive Hausdorff and Assouad dimension d.

Here is the measure fact needed below, to avoid an implicit primitivity
hypothesis. At the pressure zero d, sums of L_U^d over all length-n
paths are bounded above and below uniformly. Indeed concatenation has
bounded distortion, and at most a fixed bounded number of extra digits
connect any two vertices. The upper and lower quasi-multiplicative
bounds with bounded-length connectors give the bounds at the zero
of pressure (length changes have bounded multiplicative cost since
there are finitely many vertices, all with outgoing edges). For clarity,
one may use primitive or periodic classes separately: if period p>1,
length-n sums comparing two different starting vertices can be
compared by prepending a path of bounded length and adding or removing
the bounded number of digits at the end. Hence each fixed starting
vertex has comparable sums, and concatenation is quasi-multiplicative
at exact lengths without connectors. Taking limits of normalized
weights at length n gives cylinder mass comparable to L_U^d. One-letter
separation and stopping cylinders imply the Ahlfors d bounds locally.
This also identifies d by Hausdorff covering and the mass distribution
principle.

**Theorem.** The following are equivalent:
* H: some legal backward shape pair r,s at vertices i,j and some t≠0
  have a common interval contained in p_r'(K_i)+t'p_s'(K_j) for all
  sufficiently close r',s',t'.
* A whole identity neighborhood in PGL(2,R) consists of self-contact
  maps at some vertex.
* The same at all vertices. Moreover for g sufficiently close to id
  every point of K_i is within C||g-id|| of a self-contact point.
* For every compact family of projectivities finite on J there is
  u<d and C such that for every unstable member g (limit of projectivities
  displacing K_i from K_j), every interval I of length R and 0<eta≤R≤1,
  N_eta(I∩K_i∩{dist(g(x),K_j)≤eta}) ≤ C(R/eta)^u.
  It suffices to require this for displacers.

## From H to stable translation and local contact

Fix rho=sqrt(2)-1. Prepend to the two arms paths from o, consisting
of a connector to a, an even run 1^(2m), and on the other side
2^(2n), followed by connectors and long fixed suffixes from the two
H pasts. The two suffixes make the induced shapes arbitrarily close to
the H shapes, uniformly in m,n. One optional digit at the loop adjusts
parity. In p_rho coordinates the exact formula is

p_rho F_U(z) = p_rho F_U(0) + (-1)^|U|/(d_U+rho b_U)^2 p_R(z),
R=(c_U+rho a_U)/(d_U+rho b_U).

By Perron diagonalization of [[0,1],[1,b]], the scales ratio is a
positive constant times lambda_1^(4m)/lambda_2^(4n) times (1+o(1)).
The Perron eigenvalues are the golden ratio and 1+sqrt(2), respectively.
Their logs have irrational ratio: equal positive integer powers
would belong to both distinct quadratic fields and hence be rational;
their conjugates have magnitude <1, impossible. The irrational
rotation therefore gives arbitrarily large m,n with any desired
open ratio. Choose parameters inside the H neighborhood and a target
inside the fixed common interval. Thus p_rho(x)-p_rho(y)=h_* has a
stable solution at K_o × K_o, for h_*≠0 (target ranges over a
nondegenerate interval and may avoid zero).

Openness here really is projective, not merely translational:
holding one input shape fixed, the equation p_r(x)+t p_s(y)=h
in the first coordinate p_r(x) gives the projectivity with matrix
[-1,h; s,t-sh]. Its top-left entry can be normalized to -1 on
an open chart; the three parameters are local coordinates because
t≠0. Conjugating or composing with fixed prefixes is a group
homeomorphism. Inversion supplies the opposite translation.

Suppose displacers g_n→id exist at any vertex i. Take coefficient
distance epsilon_n in the chart g(x)=(Ax+B)/(1+Dx). The normalized
displacements converge on a subsequence in C^1 to a nonzero polynomial
P of degree at most two. Eventually-1 tails based at a are dense
in K_i by strong connectivity; choose a prefix V to a whose
limit x_*=F_V([0;overline 1]) satisfies P(x_*)≠0. With a connector
W from a to o set U_n=V1^(2m)W2^(2l). Its denominator squared
is asymptotic to C lambda_1^(4m)lambda_2^(4l). The positive log
semigroup approximates every sufficiently large target with error
tending to zero and both indices tending to infinity: for each
fixed tolerance and lower index bound, take a finite net of allowed
m modulo 4log lambda_2, and choose l large enough; diagonalize.
Hence choose epsilon_n d_{U_n}²→|h_*|/|P(x_*)|.

The signed affine coordinate v=(-1)^|U_n| d_{U_n}²(x-F_{U_n}(0))
takes F_{U_n} to p_{r_n} with r_n→rho because the trailing 2 run
diverges. In this coordinate the conjugate of g_n converges to
the translation ±h_*: the displacement converges uniformly on
bounded intervals to (-1)^|U_n| d_{U_n}² epsilon_n P(x_*).
Three distinct test points also give projective convergence.
The resulting F_{U_n}^{-1} g_n F_{U_n} belongs to a stable
neighborhood of the K_o contact, contradicting displacement at i.

Now stop any prefix at its first L_U≤M||g-id|| for a large fixed
M. The signed affine rescaling and bounded distortion put the
conjugate within O(1/M) of identity uniformly over the prefix and
terminal vertex. The resulting contact lies in the chosen cylinder,
of diameter O(M||g-id||). Conversely, an identity neighborhood of
self-contacts gives H by taking r=s legal backward shapes at that
vertex, t=-1, h=0 and varying all these and h slightly.
If a displacing sequence tends to identity, all of K_i belongs to
the tube at eta=C||g-id||, so its covering number is at least
c eta^-d. This disproves the asserted contact exponent drop.

## Uniform contact tube bound

Assume the identity neighborhood conclusion at every vertex.
The set of unstable pairs is closed in the projective group.
An unstable map G cannot map K_k entirely into K_l: otherwise,
for a nearby displacer G', the map G^{-1}G' displaces K_k from
itself. On any compact family (allow poles here, measuring
distance on the projective line), compactness and finitely
many vertices thus give a uniform m and xi>0 such that some
whole length-m cylinder of the first set maps at distance ≥xi
from the second. Refine to equal depth m.

Consider a first prefix U with L=L_U≥eta whose cylinder meets
the tube. Every relevant point of the second set lies within
O(L) of a reference second contact point since g has uniformly
bounded derivative on J. Along that point stop at the first
L_V≤M L, using the empty prefix if M L≥1. All relevant second
points share this prefix: a split earlier implies separation
≥c M L by the digit gap and bounded distortion, impossible for
M large. L_V is comparable to L. Thus G=F_V^{-1} g F_U is
unstable for the terminal sets, by restricting displacing
approximations.

These G belong to a compact family in the projective group.
When L→0, the affine rescalings subtract F_U(0),F_V(0) and
divide by signed scales. The original maps have bounded
first and second derivatives and a derivative bounded away
from 0 on a common enlargement of J. The origins are within
O(L) of the relevant pair. The rescaled maps have bounded
intercept, nonvanishing bounded slope and second derivative O(L);
subsequences converge to nonsingular affine maps. Compose with
p_{r_U} and p_{r_V}^{-1}, compact projective families. If L stays
bounded below, only finitely many U,V occur, so compactness is
immediate. The normalized tube distance in the projective line
is O(eta/L), since p_{r_V}^{-1} has uniformly bounded chordal
Lipschitz constant. Consequently when L≥C0 eta, one whole
depth-m child cylinder is excluded from the tube.

For the regular path law, each m-step child has a uniformly
positive portion of its parent mass, hence retained child
ratios sum to ≤1-xi' for some xi'>0. All positive ratios have
a common lower bound. Taking v<1 sufficiently close to 1
keeps the sum of v-powers ≤1 uniformly. Begin with the
bounded number of first-crossing cylinders at physical scale R
meeting I; each has mass O(R^d). Iterate m-step cuts until
the scale first falls below C0 eta. Every surviving leaf has
scale comparable to eta, mass ≥c eta^d, and diameter O(eta).
The sum of mass^v cannot increase, proving the bound with
u=dv, including intervals smaller than an initial stop threshold
by a change of C.

This is an equivalence, not a solution of H. In particular
measuring displacing projectivities on finite grids cannot establish
the uniform exponent drop, and the dimension d alone does not decide it.
