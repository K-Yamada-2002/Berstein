# Corollary: logarithmic variation exponent at rational heights

This additional result uses only the rational-fiber dimension theorem in this folder and the already verified [grid pressure](../../theory/verified/grid-pressure.md), [safe-scale words](../../theory/verified/safe-scale-words.md) and [marker insertion](../../theory/verified/marker-pressure-lower.md) theorems. It does not require the proposed equilibrium-measure density/periodic trace machinery, pointwise Hölder profile, or the stronger claim of a common leading coefficient.

Fix rational q in (4,4.4), so the classical height sublevel is ternary. Write s=d(q), delta=dim_H D_q. For every eta>0 there is a constant C_eta such that for all sufficiently small r>0 both increments

    d(q+r)-d(q),  d(q)-d(q-r)

are at most C_eta r^(2s-delta-eta). In particular if 2s-delta>1 then d'(q)=0. This includes delta=0. Nothing asserts that q is an interior point.

## Upper bound

The local near-pair estimate (2) in the [rational-fiber theorem](README.md), applied at R=1 to finitely many unit intervals, gives N_r(D_q(r)) <= C_eta r^(-delta-eta). For either adjacent r-band (a,b)=(q-r,q) or (q,q+r), every pair in the marked set E_(a,b) of the grid-pressure bound lies in D_q(r). It follows that

    d(b)-d(a) <= C r^(2d(b)) N_r(E_(a,b))
                <= C_eta r^(2s-delta-eta).

The last comparison uses Hölder continuity of d on a compact neighborhood of q, as already established in the grid theorem. The argument includes empty exact fibers.

## What remains for a matching lower bound

At any positive-dimensional strict fiber, the finite strict return family supplies separated exact pairs at a prescribed scale and a common noncentral margin. By choosing two different recurring continuations after each stopped code level and mixing the two arms, one obtains many near-q witnesses in either adjacent band with a margin at every noncentral site. Their number has the desired lower exponent for joint covering counts.

The pressure insertion theorem needs more: finite marker words whose all positions are safe under arbitrary exterior tails. A common strict margin in a periodic or arbitrary infinite continuation alone does not guarantee safe truncation. Ending both arms with a binary protected continuation, as in the separate 4.3 proof, suffices, but such a continuation is not guaranteed for every rational strict family. A general two-sided power law for d therefore remains a separate problem. The upper bound and derivative-zero criterion above do not depend on such an exterior gluing lemma.
