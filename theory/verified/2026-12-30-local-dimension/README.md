# Local dimensions via strongly connected components; one-ended approximations

Independent analytic review of the core claims in
[owner PR #152, pinned a246950f3e78a2d67ed289dd7f57efc58885ed6d](https://github.com/K-Yamada-2002/Berstein/tree/a246950f3e78a2d67ed289dd7f57efc58885ed6d/research/2026-12-30-local-dimension).
The [proof](proof.md) below reconstructs the finite-graph and decreasing
finite-window arguments, and the target specialization. No new interval,
global M'=M'', priority claim or proof of Berstein's conjecture is made.
The separate owner parity/low-block reduction and the uniform approximate
fiber estimate at one-sided S-gaps are not certified by this review.

Let G(t) be the irrationals in (0,1) of finite Lagrange constant t;
let delta_T(t) denote local Hausdorff dimension for T=L,M (shrinking
open neighborhoods). Then, with D(t)=dim_H G(t),

* dim_P G(t)=D(t), and delta_L(t)=min(1,2D(t)).
* D is upper semicontinuous. For every real set B of finite heights,
  dim_H{alpha:lambda(alpha) in B}=dim_P{alpha:lambda(alpha) in B}=sup_B D.
* Local Hausdorff, packing and upper box dimensions of L and M agree.
  The same local dimension is obtained restricting to heights with
  a strict centered maximum amongst all sites. This does not imply
  existence of a strict-centered realization of an arbitrary individual height.

On J=[4.1,4.52] use S (support of variation of one-arm dimension d),
and let R be the closure in R of heights of bilateral sequences with
one eventually all-2 end, one eventually periodic end, and maximum
strictly above both limiting periodic maxima. Then

* S intersect J is contained in R intersect J, which is contained
  in M' intersect J.
* On S both local dimensions are 1.
* On R outside S, delta_M=d(t)+q(t) where d(t)>11/20 and
  0<=q(t)<1/25; the local dimensions of R without L and of M without L
  have this same value. On the complement of S, delta_L<.08.
* Outside R, delta_M<.08; in fact dim_P((M without R) intersect J)<.08.
* J subset L iff J subset R. This is a reduction, not a density
  assertion about the approximants.

No additional pressure calculation is needed for these constants:
the earlier [cut-free bound](../2026-12-29-cut-free-bounds/README.md)
independently verified a uniform nonprincipal maximum exponent
less than 1/25, and the fixed upper cap is available on main.
The independent graph proof invokes two standard Moreira projection
results, whose exact hypotheses were checked from the cited articles.
