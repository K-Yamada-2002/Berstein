# Near-identity quadratic contacts yield power-law approximate returns

Independent review of the core approximation theorem in owner PR #152,
pinned source 7c2047416fd4dc6be6ecafc768bd53571e34820b
research/2026-12-29-returns/returns.md. This package does not adopt
the additional exact-intersection exceptional-cover or all-4.1/4.3
fiber statements in windows.md. It proves a structural approximation
principle and explains why it is not a solution to stable intersections.

Suppose a finite suffix automaton over digits contained in {1,2,3},
including 1 and 2, is primitive on its live states, the forbidden
words are reversal invariant and every forbidden word contains digit 3.
Let K_i denote its one-sided state Cantor sets, all of dimension d.
For any projectivity g sufficiently near identity with normalized
coefficient distance R>0, there exist b>0, constants c,C>0 independent
of g,R and i, and

    lambda=(1+b)/(1-b)>1,   mu=(d-2b)/(1-b)>0,

such that the distance between g(K_i) and K_i is O(R^lambda H^C),
where H=1+|log R|. More strongly at least c R^(-mu) H^(-C)
pairs of cylinders can be selected, separated on either individual
side by at least c R^lambda H^(-C), with scale of this order
up to H^±C and every image-pair distance at most C R^lambda H^C.

This covers every sufficiently small nonzero R and every g, but
the conjugated projectivity at one return has distance comparable to
R^b, **larger** than R for small R. The procedure must stop before
leaving the controlled neighborhood. It does not prove a nonempty
intersection for any arbitrary g, does not establish the stable-band
condition, and does not imply new intervals or actual classical gaps.

## Proof

Put F_w the fractional-linear continued-fraction map, Q_w its
continuant denominator, ell_w=Q_w^-2 and r_w=c_w/Q_w. Use J=[1/4,4/5],
invariant with separated digits. Let o be the state following an
all-2 suffix longer than the longest forbidden word. Since every
ban contains a 3, pure binary words starting at o are legal.
Choose k large enough that 1112 followed by 2^k and 2111 followed
by 2^k are loops at o; also any reversed finite path ending at o
can be read from o by extending the original path to the left,
appending infinite twos to the right, and reversing the bilateral
legal word. This uses precisely reversal invariance, not a
heuristic symmetry of a chart.

Write A=1112, B=2111. Their integer matrices are (2,5;3,8) and
(2,3;5,8), each of determinant 1. Hence for any preceding word W,
put r=r_W, m=c_W+2Q_W. Directly subtracting the two CF maps yields

    F_{WA}(z)-F_{WB}(z)
     = (-1)^|W| / m² ·
       [1 - (1/4)(1/(2+z)-1/(2+r))²]^-1.

For example the numerator after removing the sign and ell_W is
4(z+2)². The denominator from the two affine CF denominators is
((3+2r)z+8+5r)((5+2r)z+8+3r), equal to
4(2+r)²(2+z)²-(z-r)². The identity is therefore rational on [0,1].
The absolute difference has minimum 1/m² at z=r, first derivative
zero there, second derivative of the bracketed reciprocal at r
equal to 1/[2(2+r)^4], uniformly positive. Its third derivatives
are uniformly bounded. The two individual CF derivatives have
magnitude comparable to ell_W.

### Uniform return matching

Represent g in the chart ( (1+alpha)z+beta )/(1+gamma z)
with R=max(|alpha|,|beta|,|gamma|), and write g(z)-z=R a(z).
The function a has uniform bounded smooth norms on [0,1]
for small R. On one of three fixed distinct survivor arguments
of K_i, |a| exceeds a fixed positive constant: the numerator
(beta+alpha z-gamma z²)/R has a coefficient of magnitude one,
and the Vandermonde interpolation through three distinct
arguments has bounded inverse. Uniform smoothness gives a
fixed finite family of survivor neighborhoods with nonzero
conformal measure on which a has fixed sign and magnitude
bounded below; choose one and a nonnegative smooth cutoff there.

Put tau=F_{2^k}(1/2), b0=ell_{2^{k+1}}. For an even-length path
L:i→o, W=L2^k has 1/m²=b0 |F_L'(tau)| by the continuant product.
By scalar renewal at log(1/R) one can choose at least c R^{-d+sigma}
prefix-free W, for sufficiently small fixed sigma>0, such that

    ell_W comparable to R,
    |a(F_L(tau))|≥c0,
    |m^-2 - R |a(F_L(tau))|| ≤ C R^{1+sigma}.

For clarity, this is a consequence of the one-coordinate CF
renewal strip used in the repository's verified short-window theorem,
generalized to the finite graph as in the near-rational proof.
Group digits into pairs; primitivity implies the grouped
edge graph primitive. The inverse branch map on each separated
two-digit cylinder is C² and uniformly expanding. The roof
log derivative is positive, and the two binary loops at o have
distinct reverse continuant limits (use 1-loop and 2-loop
extensions after a common reset; or AB and BA for any two
loops with different first labels). The difference of their
limiting temporal derivatives is nonzero as in Naud Def.2.1,
Thm.2.3. The pressure-zero transfer consequently has one pole
and polynomial resolvent bounds on a two-sided strip, by
the same high- and low-frequency proof in that verified theorem.
The argument is valid on the entire branch intervals, so the
terminal tau (a rational point in the outgoing 22 cylinder)
need not itself be a survivor. The positive eigenfunction is
bounded below there: inverse branches at sufficiently large
depth enter uniformly close to the survivor sets.

Use the compact test of time v and incoming fraction z
which is a smooth cutoff times psi((v-log(b0/|a(z)|))/R^sigma),
and time log(1/R), with the sign convention for time
-log|F_L'|. Its main term has size comparable to R^sigma
by the positive eigenprojection. Laplace inversion across
the strip costs O(R^eta-(N+1)sigma) for fixed eta>0 and N,
as integrating the compact time transform by parts gives
polynomial derivative losses. A uniform small sigma makes
this negligible. Each selected path weight is comparable
to R^d; hence the claimed count. Comparable scales imply
bounded nesting depth and branching multiplicity, so keeping
minimal prefix words gives the disjoint family with only
bounded loss. This uses no two-coordinate renewal theorem.

### One quadratic return and its obstruction

Choose b=sigma/2, rho=R^b. Take a suffix C of W by reading
from its end until ell_C first falls below rho. Then ell_C
comparable to rho. At small enough R, it includes the entire
last 2^k. Read C* from o and append a uniformly bounded
connector to o, possible by finite strong connectivity.
Call the resulting word E. Both A E and B E are legal from o:
the initial reset 2^k of C* erases the state effect of A,B.
The cylinder F_E(J) has scale comparable to rho and lies
within O(rho) of r_W, since r_W=F_{W*}(0) and the leading
reverse prefix C* is common.

Order A,B as P,Q so that F_{WQ}(r)-F_{WP}(r) has the sign of
a(F_L(tau)). Then X=W P E and Y=W Q E are paths i→o with
ell_X,ell_Y comparable to R rho. For z in F_E(J), set
e(z)=g F_{WP}(z)-F_{WQ}(z). By the exact identity, the signed
matching estimate and boundedness of a':

    |e(z)| ≤ C(R²+R^{1+sigma}+R rho²) = O(R rho²).

The first term is the variation of a between the two nearby
arguments F_{WP}(z) and F_L(tau). The second and third terms
follow respectively from the renewal matching and the
quadratic contact. At the same time |e''(z)|≥cR with a
constant sign on the interval for small R, since the
difference in the transposed pair has nonzero second derivative
of order R near r, whereas the term R a(F_{WP}(z)) contributes
only O(R²) by the chain rule. Evaluate a second difference
using the endpoints and midpoint of the interval of
width comparable to rho. This gives sup |e|≥c R rho².

The inverse F_Y^{-1} is defined on gF_X(J) for small R:
gF_X(J) values differ from F_Y's corresponding values by
O(R rho²), while F_Y has derivative of magnitude comparable
to R rho on a fixed enlargement of J, so its inverse
exists there by monotonicity and interval inclusion.
For h=F_Y^{-1}gF_X, these upper/lower error estimates
therefore give sup_J |h(z)-z| comparable to rho. Three
fixed distinct arguments in J determine the normalized
projective coefficients near identity by a uniformly invertible
linear system with rows (1,z,-z h(z)). Thus ||h-1|| comparable
to R^b. The count remains at least c R^{-d+2b}; different W
are incomparable prefixes of comparable scale R, so the
pairs are separated on both sides by cR at this stage.

This is the key concrete diagnostic: arbitrary near-identity
g can be matched with quadratic error, but after rescaling
the return increases coefficient distance to R^b.

### Finite repetition

Let D(R)=max_i sup_{||g-1||≤R} dist(g K_i,K_i).
The return above yields D(R)≤C R^(1+b)D(CR^b) (use monotonicity
for smaller distances; the identity has zero distance).
Iterate until a fixed small coefficient threshold. Put
lambda=(1+b)/(1-b). Dividing by R^lambda gives bounded
multiplicative losses at each of O(1+log H) steps, hence
D(R)≤C R^lambda H^C.

Keep the many disjoint pairs at every stage in a tree.
The two-sided radius bounds imply that along each branch
log(1/R_j) differs from b^j log(1/R) by at most a fixed
constant. Stop all branches at the first index n with
b^n log(1/R)≤B for a fixed sufficiently large B (so bB
is still large). All intermediate returns are in the
controlled neighborhood and the final radii are bounded
above and away from 0 by fixed constants. The sum of the
logarithmic radii through n−1 is log(1/R)/(1-b)+O(n+1).
Product of branching counts yields the R^{-mu} H^{-C}
bound; product of continuant factors gives scales
R^lambda H^±C. Separation in each coordinate follows
from the first different W at any common ancestor, with
bounded distortion. Since final projectivities stay
bounded near identity, every pair of continued tails
satisfies the approximate distance estimate.

Thus a uniform power gain is proved for approximate
contacts, with a finite stopping error. In particular
decreasing R cannot by itself force exact intersection
for a fixed nonzero perturbation (nor stable-band H).
