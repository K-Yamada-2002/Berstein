# Non-Lagrange right endpoints: independent orbit and finite-cutoff audit

2026-12-29 UTC; owner PR #152 pinned `f8c40add2be13f2768797e990e096558b952f154`; main `5c7fb84d517f15ffb31a0a9762f3a78738b4ff47`. This is an analytical reconstruction of
[graph](https://github.com/K-Yamada-2002/Berstein/blob/f8c40add2be13f2768797e990e096558b952f154/research/2026-12-29-bridges/graph.md),
[signs](https://github.com/K-Yamada-2002/Berstein/blob/f8c40add2be13f2768797e990e096558b952f154/research/2026-12-29-bridges/signs.md),
and [rate](https://github.com/K-Yamada-2002/Berstein/blob/f8c40add2be13f2768797e990e096558b952f154/research/2026-12-29-bridges/rate.md).
No new actual gap, interval or priority claim is made.

**Setting.** Let (a,b) be an actual bounded gap of the classical Markov
spectrum, 4<a<b, b∉L. Write X_s for the bilateral height sublevel over
digits up to floor(b). Assume (E): any two maxima of any witness of b
have even separation. This assumption is automatic if deg(b)=4,
not established in general.

**Conclusions audited.** Under (E), X_b\X_a consists of finitely many
shift orbits, all isolated as points of X_b; X_b is sofic. Define the
oriented directed-join graph below, and k as its maximum number of
vertices in a path. For the finite binary form approximants M[Q], the
maximum remaining distance from b in the upper portion [c,b] of the
gap (a<c<b) has order Q^(-2/k). If deg(b)=4, or b is quadratic with
b-b'≥a, then k=1. This implies existence of a *finite strict pruning*
graph which excludes individual site heights just below b, without
asserting a finite denominator test locates b itself. Neither k>1
examples nor removal of (E) are claimed.

## 1. Uniform transient bound

Since L is closed and b∉L, choose a<θ<b and ε>0 so that
[θ−ε,b+ε] does not meet L. For a sufficiently long radius m all
families of heights with the same window have diameter <ε; use
the bounded alphabet. Take the overlap graph whose edges are all
radius-m words whose possible height minimum is ≤b; mark an edge
if its possible maximum is ≥θ. A directed cycle traversing a marked
edge could be repeated periodically. Its heights would all be
≤b+ε and its maximum would be ≥θ−ε, contradiction to the
exclusion from L of this interval. Thus marked edges cannot recur
on any directed walk. Their finite number J bounds the number of
marked visits. Also by finiteness of the omitted words and their
strict lower bounds this graph contains X_(b+η) for sufficiently
small η>0. We need only X_b and graph paths of spliced words,
not that those paths satisfy the global height bound b.

The already independently proved
[finite-marker theorem](https://github.com/K-Yamada-2002/Berstein/blob/5c7fb84d517f15ffb31a0a9762f3a78738b4ff47/theory/verified/right-end-finite-markers.md)
applies. Each actual witness of b has two eventually periodic arms.
Indeed the one-sided limsup in either direction belongs to L and
is ≤a; maxima therefore attained in a finite window. Three equal
heights force bilateral periodicity (already used in the finite-marker
theorem); thus each witness has either one or two maxima. All
nonmaximal sites have a uniform margin below b for each fixed
witness. Both asymptotic periodic words have all heights ≤a.
The double-maximum case has degree ≤2, hence (E) is automatic
for quartic b.

## 2. Joining and signs

Use oriented representatives with first peak at 0 and last at
its fixed distance r≥0. To join A followed by B require equality,
after a phase translation, of their facing eventual periodic
tails. Place B progressively farther to the right along allowed
translations of a fixed parity and cut inside their common periodic
overlap. All windows far from the two heads come from the common
period; the remaining nonpeak sites have uniform margin below b:
if not, take offending centers on a subsequence. A bounded distance
from a head gives its nonmaximal site; diverging distance from both
heads gives a phase of the low periodic word. The finite set of
other heights near the heads and the periodic tail bound establish
a common positive margin for large separation. The right fraction
at A changes by a strict nonzero signed quantity: its first differing
digit is near B, at a bounded fixed offset. Symmetrically the left
fraction at B changes, first difference near A. No facing arm can
agree completely because one head would then have no peak over a.

As the finite CF map on a fixed length r has determinant sign
(-1)^r, the sign of this change is the same at A's two peaks and
also at B's two peaks, by (E). Its magnitude at both peaks is
comparable, since the absolute derivative of the fixed map is
bounded above and below away from zero on [0,1]. Consequently
both changes cannot be negative, for then the joined word would
have all heights <b and its maximum >a for sufficiently large
separation. Draw A→B if the earlier head decreases; the later head
must increase. Multiple parity choices do not affect the argument.

No directed walk lists more than J vertices, *even before
finiteness of the vertices is known*. Choose very long pairwise
overlaps with the permitted residues/parities and splice all heads.
Every local window in the resulting path lies in the overlap graph,
and each head still has at least one marked window copied from that
head. Thus J bounds their number, counting repeated vertices.
Cycles are impossible.

## 3. Propagation and compactness

Consider actual witnesses or sublevel words w_n approaching A.
Suppose their right fraction at A's last peak is lower than A's.
The first mismatching digit d_n→∞. Center at it, take a subsequence
with fixed periodic phase and parity and take a bilateral limit W.
The negative half of W agrees with the right periodic tail of A
up to the departure. Then W∈X_b. If W∈X_a, replace A's future at
that departure by the future of W. At A's peaks the same first
difference strictly decreases their heights, and every other site
has uniform margin by the same shifted-limit proof, now using
H(W)≤a. This contradicts the gap. Hence W has maximum b and is a
translate of another representative B. It determines a join A→B
at the fixed offset between the departure and B's first peak.

The actual w_n left fraction at this B peak is higher than B's
left fraction: on the long common periodic part all digits agree
with the join, and at the first difference near A a fixed collar
agrees with A. So its first-difference sign is exactly the join
sign. Since H(w_n)≤b, its right fraction must decrease by at least
the left increase. By (E) this decrease propagates across the
possible second peak with comparable magnitude. Iterate on
subsequences a finite J times to contradict the bound on walks.

The quantitative estimate for each step is as follows. If C_n is
the continuant strictly between the relevant two peaks, both the
initial decrease and the incoming increase have order C_n^-2:
at the separating digit the two limiting tails are different and
bounded-digit irrational, hence strictly separated; common-prefix
continuants are comparable to C_n by fixed-length insertion/deletion,
and the fractional-map derivative is between (4 C_n^2)^-1 and
C_n^-2. Constants can depend on the fixed pair A,B and subsequence.

To prove isolation take distinct w_n∈X_b→A. At A's first peak
the sum of both arm changes ≤0 and not both zero (CF uniqueness).
After choosing a side on a subsequence and reflecting, a right
decrease exists. It remains a decrease at the last peak by (E),
so the preceding propagation contradicts the J bound. Every
point in the compact set {w∈X_b : h_0(w)=b} is isolated, hence
this set is finite. Every word in X_b\X_a has height b and
meets this compact set after shifting. The old left-endpoint
theorem gives X_a an SFT presentation. Add separate copies of the
two cycles and intervening finite path for every new eventually
periodic orbit. Their end cycle words already lie in X_a. This
presents X_b as a sofic shift, not necessarily a finite type shift.

## 4. Algebraic join signs and local height pruning

For a join write b=S+u=T+v, where u,v are the two facing fractions
and S,T contain the peak digit and the other arm. Let N=[[p,q],[r,s]]
be the product of symmetric reciprocal digit matrices [[0,1],[1,d]]
on the intervening word, σ=det N. In the common periodic tail
at a cut, let its forward and backward fractional values be f,g.
The positive fixed points of the period products and the equation
for the other quadratic fixed point give f'=-1/g (transpose
reverses the word). Splitting N=UV and using
V(-1/V^t(z))=-1/z gives u=N(-1/v') and v=N^t(-1/u').
The joined fractions are N(1/T), N^t(1/S). Subtract by the
fractional-linear difference identity:
```
Δ_A = -σ(T+v') / ((r+sT)(r-sv'))
Δ_B = -σ(S+u') / ((q+sS)(q-su')).
```
For any eventually periodic arm x at these peaks, D_x=x-x'≤a:
if x'≥−1 then D_x<2<a; otherwise 1/x is reduced, hence purely
periodic. Its periodic comparison has height x−x', obtained as
a limit far along that arm, so D_x≤a. In particular the displayed
numerators T+v'=b-D_v and S+u'=b-D_u are positive. As the gap
between heads grows, r/s→v and q/s→u, since these are the last
finite reversed and forward fractions. Therefore for all large
separations the two signs are −σ sign(D_v), −σ sign(D_u). The
first-difference proof already makes signs stable for a fixed parity.

If deg(b)=4, b generates the compositum of its two distinct
quadratic arm fields. The facing u,v belong to a common quadratic
field K from the periodic cut. In the basis 1,√d,√e,√de of this
biquadratic compositum, each of u and v supplies the unique component
of b in the radical line of K, hence D_u=D_v. They cannot have
opposite signs, so a decreasing-earlier edge would make both
changes negative, impossible. Likewise if b quadratic and
b-b'≥a, both arms belong to the same field and their nonzero D
values sum to b-b', each ≤a, so both positive. These cases have
no edges and k=1.

More generally k=1 is equivalent to existence of an SFT containing
X_b but with no site heights in (b−ρ,b) for some ρ>0. A directed
edge gives joined configurations with the earlier site approaching
b from below; every sufficiently separated join belongs to any
fixed finite-window outer approximation of X_b, hence to any such
SFT. For the converse use outer approximations consisting of all
allowed radius-m windows actually occurring in X_b. If each has
individual heights arbitrarily near b from below, take m→∞ and
center at such an occurrence. Every translated limit lies in X_b
by local compactness. At the limiting peak at least one arm
decreases, and the first identification of a join in §3 uses only
the direction of the decrease plus translated-limit membership,
not an exact bound on the finite approximants. This gives an
edge. Notice that the step requiring a decrease at B used the
upper bound, but that step is not needed for this implication.
Finally replace an SFT with the overlap graph of sufficiently
large windows whose possible height minimum ≤b. Any forbidden
block of the SFT surviving such approximations at arbitrarily
large radii would occur in a translated limit in X_b. Omitted
words have strict height lower bound >b, hence finite uniform slack.
By refining the central window until its height oscillation <ρ,
the possible heights in the kept graph separate into the low
(≤b−ρ) and high (≥b) cases. On each fixed central window, the
legal arms are independent; their extrema are realized by greedy
eventually periodic paths tracking suffix state and parity. In
the high case the greedy minimum across all such windows equals
b, since an actual witness exists. This proves existence of the
finite local exclusion certificate, not a uniform radius or a new
endpoint.

## 5. Sharp finite-form cutoff (analytical verification)

Use M[Q]={t>4: some z mod 1 has |(p−qz)^2−(tq/2)^2|≥1 for all
integer p, 1≤q≤Q}. Recall independently that setting right
fraction x=z+t/2 mod1, t=a0+x+y gives F=(p−qx)(p+q(a0+y)).
At the convergent of x through the digit before site j, the
unimodular CF difference formula gives |F|=t/h_j; the corresponding
convergent of y is obtained by reflection/translation of p. If
a reduced form value has modulus ≤1.1, its distance to the nearer
root is ≤ (1.1/q²)/(t/2+sqrt(t²/4−1.1/q²)) < 1/(2q²) for t>4;
Legendre's criterion makes it a convergent. This gives the usual
all-denominator identity and allows checking only these convergents
for possible near-violations. With rational roots finite tests force
their reduced denominator >Q. Stop each arm at the first
continuant >Q, using the finite external fraction there. Every
included site is tested at the prior convergent, has height ≤t,
and digit≤floor(b). Both final continuants are in (Q,(floor(b)+1)Q].
All shifted limits centered increasingly far from the ends are in
X_b. The first propagation step extends to these growing segments
if the departing digit is increasingly far from the right end;
same compactness and first-difference estimates apply.

For a<c<b define δ=b−t with t∈M[Q]∩[c,b]. If an upper bound
O(Q^(-2/k)) failed, pass to Q→∞ with Q² δ^k→∞. Compactness of
circle parameters and nested tests gives t→b. Limiting marked word
A∈X_b and a right decreasing arm with magnitude ≥δ/2 after
reflection. At the last peak of A the decrease is ≫δ. After j
propagation steps maintain a decrease ≫δ and a continuant P from
the original center through current last peak of size O(δ^(-j/2)).
The remaining right continuant D is ≫Q/P by the product bounds
K(U)K(V)≤K(UV)≤2K(U)K(V). Hence D²δ≫Q²δ^(j+1)→∞ for j<k.
The first differing digit cannot be at bounded distance from
the end: any such change or change only of the external fraction
would be O(D^-2). Thus propagate to a new vertex as in §3, with
the intervening continuant O(δ^-1/2) from the quantitative estimate
for the departing decrease. This produces k+1 vertices,
contradiction. Therefore the maximal surviving distance is
O(Q^(-2/k)). The same one-step argument for k=1 shows both arm
deviations from a fixed limiting centered word are O(Q^-2) on
subsequences; finiteness makes the distance to the set of witnesses
uniform.

For the matching lower bound fix a path of k vertices. Place
successive heads at very long gaps of the required phase/parity;
let s_i be the bridge continuant and d_i=s_i^-2. By the same
quantitative join estimates, the left contribution at each peak
of head i>1 is between c0 d_(i-1) and C d_(i-1), and the right
contribution at head i<k is between −C d_i and −c0 d_i. This
remains true even if farther neighboring heads are present:
the first difference is at fixed offset from the immediate
neighbor and the finite collar converges. At the last head
decrease the right fraction by d_k (a freely chosen small
real/irrational perturbation, not a claim of a legal infinite
bounded-digit tail). This produces a similar decrease at all
last-head peaks by (E). For h=εQ^(-2/k) choose d_i between
B^(i−1)h and C1 B^(i−1)h. This is possible by adding even
numbers of fixed periods, whose successive continuant ratios
are uniformly bounded; d_k need not be a bridge. Take
c0 B>3 C C1 so all peaks outside first head are lower than
the highest first-head peak t=b−Θ(h). The left side is unchanged.
The reference word before terminal perturbation has all nonpeak
heights uniformly below b by shifted limits. The perturbation
changes the center right fraction, and hence both t,z in the
same lift, by O(d_k ∏_(i<k) s_i^-2)=O(ε^k/Q²). Any violating
primitive form vector with q≤Q has |p|=O(q), so its reference
form modulus ≤1+C2ε^k<1.1; the preceding Legendre test identifies
it with a noncentral site of the reference word. Uniform
nonpeak margin makes that site an original peak for ε small.
The digits through every original peak, and the entire left
arm, are unchanged by the terminal perturbation for sufficiently
large Q. Thus the same form pair still gives t/h_j≥1 because t
was chosen as the highest peak. This contradicts violation;
nonprimitive vectors obey homogeneity. k=1 uses the same proof
with no bridge, simply decrease the outward fraction past the
last peak: at the second peak the sign is preserved by (E).
The first-head maximum remains the largest of all old peaks,
and every potential violation is handled by the reference
argument. So the lower bound holds for every large Q, not only
a subsequence, and the sharp order follows.

## Scope and independent check

The analytical argument does not import the owner's numerical
source; the arithmetic sign audit evaluates the joined fractions
explicitly via repeated exact reciprocal transformations of
quadratic elements, compares their signs using integer/rational
operations, and tests equality of the actual two marked heights.
It uses the owner endpoint word strings merely as input data.
No finite computation is needed for the preceding conditional
theorems. The 7 actual examples here belong to L and so do not
test existence of the non-Lagrange endpoint hypothesis. The
calculation is a direct consistency check of the two algebraic
signs, including all four orientation pairs per endpoint. On
synthetic arms S=T=4 tests only the sign identity, not an orbit
maximality or equality theorem. It exactly recovers the owner
counts for 686 synthetic configurations and 28 actual pairs.

Reproduce with `python3 -BS sign_audit.py | diff - sign_receipt.json`
in this directory. Measured wall 3.398s, CPU 3.289+0.072s. No
claims from the unrelated phase/profile or costs stacks accepted
by this audit. No actual gap inside [4.1,4.52], nor improvement of
interval inclusion or Lean status.
