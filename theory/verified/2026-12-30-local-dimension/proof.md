# Independent reconstruction

## 1. Finite graph height-window lemma

Let Y be a bilateral SFT on a bounded positive digit alphabet,
presented by centered block overlaps with vertices not on bilateral
paths trimmed away. Cyclic SCCs refer to strongly connected components
with cycles. For such a component C let d_C be its arm dimension and
p_C the maximum central Perron height over the bilateral component.
Write s_C=p_C for a simple cycle and -infinity otherwise. If C can
reach D, let p_CD be the supremum of H over words with these two
eventual end components. Equivalently it is the maximum central
height over the graph between them, including limits: any finite
word there can be attached to ends in C and D, and heights are
continuous on bounded-alphabet windows.

For a lower cut a define
```
B_L(Y,a) = max{2 d_C : p_C>a}
B_M(Y,a) = max{d_C+d_D : C reaches D, p_CD>max(a,s_C,s_D)}.
```
Empty maxima are zero. For either spectrum of Y, on (a,infty)
the Hausdorff dimension of the strict centered triple set
equals the Assouad dimension of the whole centered triple set, and
both equal B_T. The corresponding Hausdorff dimension of strict
heights and upper box dimension of all heights equal min(1,B_T).
A centered L triple is specifically a bilateral limit at peaks
along a one-sided ray with the prescribed limsup.

**Upper bound.** Finite-word continuant scale ell(w)=Q(w)^(-2)
satisfies ell(u)ell(v)/4 <= ell(uv) <= ell(u)ell(v). On any fixed
bounded alphabet, continuation cylinders have separated first-digit
images and bounded distortion, so stopped prefixes at scale R
meeting an interval of size R occur in uniformly bounded number.
A family following the finite DAG of SCCs, whose chunks in each
SCC either have dimension <=d or are prefixes of a single ray
specified by current vertex and parity, has covering bound
O_s((R/r)^s) for every s>d. Indeed inside the first kind of
component the sum over all word lengths of ell(w)^s converges
by the pressure characterization; in the second kind each
length has bounded multiplicity and ell(w) decays exponentially.
For continuations of a stopped prefix, stop at relative scale r/R;
multiplication over the finitely many component visits bounds
the total weight, and stopping comparability converts weight to
count. This is uniform even when the prefix ends inside a visit.
Reversing does not change the dimension or continuant.

For L the limiting word stays in a single SCC with p_C>a, so
taking products proves the bound. For M examine a path with
h_0=H>a. On each side a visited SCC is *improving* when keeping a
vertex in the visit and the part towards the center, a continuation
forever within the SCC strictly increases h_0. In a nonimproving
visit every internal continuation must agree, up to exit, with
the parity-dependent optimum from each vertex: an earlier differing
digit could otherwise improve by taking that optimum. This uses
strict comparison of infinite bounded-digit continued fractions.
Thus nonimproving visits are single-ray prefixes as above.
On sides with positive maximum improving dimension choose a
component realizing that maximum; on a zero side keep the
original eventual component. The improvements are independent
given the center (both choices retain the center vertex), so
p_CD is strictly greater than H, hence a. Any chosen simple end
was unchanged and p_C or p_D was <=H. The pair therefore qualifies,
and the sum of improving dimensions is <=B_M. If no side has a
positive improving dimension the desired upper bound is automatic.
The covering bound on both arms, and finite unions over component
and central-digit possibilities, give the triple estimate. Projection
by h_0 is Lipschitz, giving the height upper box bound.

**Lower bound.** For each eligible pair and each branching end E,
find a complete block alphabet of equal-length loops based at a
fixed vertex with arm dimensions >=d_E-epsilon in either direction
and a uniform height bound q_E<p_E. The construction is as follows.
At each vertex the maximal central height fixes both optimal arms,
whose alternating greedy tails in a finite graph are eventually
periodic (track possible states and parity). Thus the finitely
many words maximizing p_E together have only O(n) distinct length-n
subwords. Branching yields exponential growth along some lengths;
choose a word absent from all maximizers and a fixed loop
containing it. Approximate dimension by common-length loop
families with log Q=r+O(1), cardinality exp((2d_E+o(1))r),
and append this fixed loop, keeping both common length and
distinctness. Such families follow by stopping at continuant scales,
pigeonholing lengths and end vertices, connecting to the fixed
base by bounded words. A uniform Bernoulli loop measure, using
Q(uv)<=2Q(u)Q(v) and separated cylinders, gives the claimed
dimension in both directions (Q is invariant under reversal).
All maximizers are omitted by the bounded-gap marker, even after
taking finitely many shifted loop systems; compactness yields
q_E<p_E. For a simple end use its single orbit with q_E=p_E.

Because p_CD>=p_C,p_D and the eligibility inequality is strict at
simple ends and cut a, choose a finite central peak with height
strictly above a,q_C,q_D, retaining enough of the given path to
keep this margin under arbitrary continuations. Extend in the
two components and join loop base vertices. All sites far from the
middle have heights uniformly below the forced peak (by uniform
cylinder contraction against either loop system). In the bounded
remaining region the finitely many heights are b+F_u(x)+F_v(y).
At distinct peak candidates and on any free side, the derivative
magnitudes differ strictly: the farther expression adds a nonempty
prefix, whose derivative magnitude is <1 on positive tail hulls.
Fix the other arm, choose a tail avoiding the finitely many ties
and retain small cylinders on each free arm. The same maximizing
site is now strict with a uniform gap. Taking its height yields
the desired product dimension or, if one arm is fixed, the
bi-Lipschitz one-arm image. If both arms vary apply Moreira's
[nonessential affineness of complete Gauss shifts, Proposition 1](https://arxiv.org/pdf/1612.05782#page=7)
and [image theorem, Theorem 1](https://arxiv.org/pdf/1611.00933#page=1);
complete equal-length block alphabets meet the regularity and
non-prefix conditions, and both partials are everywhere nonzero.
Then the image dimension is min(1,d_C+d_D-2epsilon) or larger.
The zero-dimensional cases are automatic and need no strict witness.

For L take the same loop alphabet on both ends of a path in a
single SCC C and concatenate arbitrarily increasing finite
portions around the middle at the common base. At the junctions
away from all middles there are only limits in the loop system,
so the limsup along this ray is exactly the strict height of the
constructed bilateral word and it occurs as a two-sided peak
limit. This establishes the finite lemma without assuming a
special return for the fixed bilateral word.

## 2. Realizing exact levels by nested components

For a one-sided ray of finite limsup its bilateral window limits
form a compact subshift W on a finite digit alphabet. The overlap
graph of the finite languages of W at every radius is strongly
connected: each word of W occurs arbitrarily late in the ray,
and eventually all sampled finite words belong to W. Conversely
a nonempty compact W with this condition is an intersection of
nested transitive SFTs C_n. At level n choose a base vertex and a
tour containing every word of length 2n+1 of C_n, then a path to
the next base projected into C_n. The radii increase, and all
subsequent graph paths trim into the earlier graphs. Concatenated
tours have exactly W as their bilateral limit subshift.

The set of rays with that W has Hausdorff and packing dimension
d(W), where d is the one-arm dimension. For the upper bound each
ray eventually lies in a finite transitive approximation;
its dimension decreases to d(W) by stabilization of each word
language and the strict pressure upper test. For the lower bound
insert arbitrarily many independent common-length loops at level n,
of cardinality >=exp(2(d(W)-1/n)r_n), log continuants <=(1+1/n)r_n,
r_n increasing to infinity. Prescribe all stage lengths in advance,
and choose multiplicity m_n so that m_n r_n exceeds n^2 times the
sum of prior and next tours' lengths and r_{n+1}+1. The cumulative
log continuant is at most (1+o(1)) times the sum of r_i over
completed loops, including prefixes in the middle of a stage: the
prior stage dominates the next prescribed transition/tour and the
unfinished loop. The negative log product mass is at least
(2d(W)-o(1)) times that sum. Bounded distortion and separated
stopping cylinders give the mass lower bound on ordinary balls.
For d(W)=0 existence from the tours suffices. The same argument
applies to arbitrary nested transitive approximants of W, not
just the canonical ones.

For any family of possible W (no measurability required), the
dimension of the union of their rays is the supremum of d(W):
the above lower bound is immediate, and for every s above the
supremum each ray is eventually in *some* finite graph of
dimension <s. There are countably many such graphs and prefixes,
so packing countable stability provides the upper bound.

For fixed t choose eps_n decreasing to zero and use nested
overlap outer graphs Y_n with local lower height tests at
b_n=t+eps_n and radius n. Every path in Y_n has height
<=b_n+e_n for uniform e_n tending to zero; X_{b_n} is contained
in Y_n. An alphabet with maximum digit >t+1 suffices. At
a_n=t-eps_n set f_n=max{d_C : p_C>a_n, C a cyclic SCC of Y_n}.
Every ray of limsup in (a_n,b_n) eventually lies in such an
SCC. The maxima f_n decrease under projection of each later
SCC into an earlier one. If there are qualifying SCCs at all
levels, choose a nested infinite chain via the finite branch
principle, whose dimensions are >=lim f_n. Their intersection W
has max h_0=t (continuity and compactness), and can be realized
with ray dimension d(W)>=lim f_n by the preceding construction,
where dimensions converge by finite language stabilization.
This proves D(t)=lim f_n, equal for Hausdorff and packing;
if the lists eventually empty the exact level is empty.
The bound on all rays in (a_n,b_n) proves upper semicontinuity.
The arbitrary-union dimension formula follows from the family
of W whose maximum lies in the designated set.

## 3. Local and exact-window results

For T=M,L, centered triples of heights in the open window
(t-eps_n,t+eps_n) lie inside the corresponding finite graph
triple set cut above a_n. For M this is immediate; for L the
late ray eventually lies in Y_n and its bilateral peak limits
remain in that SCC. Conversely graph triples above a_n have
height in (t-eps_n,t+eps_n+e_n+1/n) and are genuine centered
classical triples with the appropriate witnesses. These
inclusions preserve strictness. The finite lemma sandwiches
shrinking local Hausdorff and Assouad triple dimensions between
the common limit of B_T(Y_n,a_n), and local Hausdorff and upper
box height dimensions between min(1,B_T(Y_n,a_n)).
In particular B_L(Y_n,a_n)=2f_n gives delta_L=min(1,2D).
All intermediate dimensions agree, even if the strict witness
set is empty at an individual point. For any open U countably
many small windows show the corresponding Hausdorff and packing
dimensions are the supremum of their local values; this argument
does not give a global upper box bound.

If b is outside M, a sufficiently large local lower-height
overlap test presents X_b exactly: its paths have height <=b+e_n
and H belongs to M, so choose the error smaller than the open
gap at b. Then all its heights are strictly below b. The finite
lemma therefore gives exact dimensions on any open (a,b).

## 4. Specialization to Berstein's range

Invoke the verified
[component dichotomy](../2026-12-28-component-dichotomy/proof.md)
and [cut-free bound](../2026-12-29-cut-free-bounds/README.md):
on S, D=d(t)>11/20 and local dimensions equal one; off S
one can choose arbitrarily close outer graphs with principal
component P containing all-2, p_P<t and d_P=d(t)>11/20.
Other components have dimensions at most a common sigma<.04
(the earlier independent bracket test has a strictly positive
margin). Off S in the target is below 4.31158 by the earlier
verified upper interval. There are points b outside M arbitrarily
close above t, since off S the ambient dimension of M is <1.
Obtain an exact graph X_b as in section 3, with P projecting
into that of the earlier graph; choose b sufficiently close and
radius large so that the earlier strict principal height margin
and dimension comparison with X_t persist. Shrink the lower cut
a so that p_P<a<t<b. The exact-window finite lemma applies.

Define A to consist of maximum heights strict above both
limiting periodic maxima, one eventually all-2 end and the other
eventually periodic. R=closure(A). For t in S the principal
criterion gives periodic words with maxima approaching t and
arbitrarily long 2 runs. Cut inside these runs and pad by 2s
at both ends; all changed sites with digit 2 are below 4 and
other sites agree in increasing windows. The resulting heights
belong to A and converge to t. This also shows the claim at
the target endpoints. On S local dimension of L is one and
the local exceptional set L\\S has dimension <1, so S and R
have local dimension one there.

For the exact window U=(a,b) above, U meets R iff an eligible
pair in section 1 uses P as an end. In one direction openness
gives a witness in A and p_CD>max(a,s_C,s_D). In the other
direction the entire product construction for a qualifying pair
P,E lies in R: replace the P tail progressively farther out
by a joining path within P to all-2; make the other tail
eventually periodic using its loop family. The retained central
height is still strictly above both limiting periodic maxima.
The maxima converge because fixed-site heights converge and
any sites escaping the middle lie asymptotically in P or in
the E loop system, heights bounded by p_P or q_E, below the
forced peak. For E simple leave its end unchanged. Both ends
cannot equal P since p_P<a.

If no pair contains P then every pair contributes at most
2sigma, giving exact-window upper box dimension <=2sigma<.08.
If some pair contains P let q_U=max(d_E for partners E).
All other pairs contribute at most 2sigma<d_P, so the finite lemma
gives local-window height dimension d_P+q_U (strictly below 1
using the previously verified absolute bounds d_P<.685).
Indeed R has this dimension since the whole approximating product
lies therein. L in the window has dimension <=2sigma (p_P<a),
so removing L preserves the Hausdorff and packing dimension of
R and M there. Shrink these windows to t. For t in R outside S
the expression d(t)+q_U converges by monotonicity of the local
dimensions and is independent of chosen windows; q(t)<=sigma<.04.
For t outside R the window is disjoint from R; a countable
subcover with the common 2sigma bounds the packing dimension
of (M\\R) intersect J. In particular R has positive local
Hausdorff dimension at each of its points in J, hence these
points are in M'. D(t)<=sigma off S already follows from the
earlier theorem or the exact L window formula.

On J, inclusion in L implies inclusion in S: otherwise the
small exceptional dimension would forbid a relative subinterval.
Conversely if J lies in R then J lies in M and local dimension
of M is 1 also at either endpoint; the preceding alternative
forces J subset S subset L. This proves the one-ended criterion
without constructing the approximants throughout J.

## 5. Prior condensation criterion

A separate literature note, not used in the preceding proofs:
[Gbur's 1976 thesis, printed p.74, Theorem 10](https://etd.ohiolink.edu/acprod/odb_etd/ws/send_file/send?accession=osu1487002706775199&disposition=inline#page=80)
gives condensation for a centered Markov height with both ends
eventually periodic with semi-symmetric periods, distinct from the
two periodic maxima. See also [Erazo, Lemma 3.8](https://arxiv.org/pdf/2508.09872v2#page=16)
for the modern statement L' (attributed to Flahive, 1977 Theorem 2).
Combine with the verified
[scattered Markov reduction](../2026-12-29-global-scattered/global-scattered-markov.md):
outside L and outside the perfect kernel K of M every centered
realization has two eventually periodic ends. At least one end
period must fail to be semi-symmetric, since equality with an end
height gives a point in L and otherwise Gbur gives L' contained
in K (by Moreira's L'=L''). This necessary filter is not a
classification and leaves the case of an isolated point of L open.
