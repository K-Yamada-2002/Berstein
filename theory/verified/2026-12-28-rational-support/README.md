# Rational support tests, bounded fibers, and rational traces on the binary sum

2026-12-28 UTC. Independent deductions from verified component/ordered-exit theorems and the general rational-fiber theorem merged in PR #158 (7e51bb5). The elementary binary trace is a self-contained specialization and extension of the constant-difference matrix construction in owner PR #152 (research/2026-12-28-traces/proof.md at cff86b7c4d2080bfe60e7ea1be09bd0535c4792c); it needs none of that proposal's finite mesh, seam automation, or claimed rational density in an already covered interval.

Let I=(4.082,4.52173), J=[4.1,4.52], S the support of variation of one-arm dimension d, and V the set of [verified ordered bands](../2026-12-28-ordered-bands/README.md). A marked fiber records **all** pairs (x,y) of fractional arms with h0=H=t, allowing every possible center digit. For ε≥0, D_t(ε) instead imposes |h0-t|≤ε, H≤t+ε. Thus D_t=D_t(0).

## Results

* For t∈V \ S the entire marked fiber is finite. More strongly D_v has uniformly bounded cardinality over a neighborhood of t. For t itself, N_r(D_t(ε))=O_t(1) for all 0≤ε≤r sufficiently small; the near fiber lies within ε of the exact fiber when nonempty, for small enough ε. These statements do not require t rational.
* For all t∈I \ S one has dim_P D_t≤.08, and for t∈J \ S the sharper bound ≤.06. In particular a rational q with positive fiber dimension lies in S on V, and one with dimension >.06 lies in S on all J. A rational q∈L∩V necessarily belongs to S regardless of fiber dimension.
* Given rational q∈V **under the promise q∉S**, membership in M is decidable by a finite computation (after finding the witness graph for that promise). The algorithm enumerates finitely many eventually periodic arms, solves the exact rational sum for the other arm, and performs finite exact maximum-height comparisons. This is not an unconditional decision for rational membership in M or S; if q∈S the first search step need not terminate. For rational q∈V under the weaker promise “q∉S or dim_H D_q>0”, dovetail this algorithm with the positive-dimensional finite return-certificate search of PR #158; this decides q∈M under that promise.
* Put C2={ [0; a1,a2,...] : ai∈{1,2} } and B=3+C2+C2. For **every** t∈B∩I and every positive tolerance, there exists rational r arbitrarily close to t having a positive-dimensional strict fiber, and a compact positive-dimensional K with r+K−K ⊂ S. For t<4.4 these r and all of r+K−K lie in B itself, hence these rational strict-fiber heights are dense relative to B∩I∩(-∞,4.4). In every neighborhood of every point of B in this open range, B has Hausdorff dimension 1 (by the Moreira image theorem). In particular the explicit binary witness of 4.1 is in that part of B. We do **not** assert B contains an interval, or that rational strict-fiber heights are dense in every part of S.

[Proof](proof.md). [Exact binary examples](examples.py) show rational approximants at 4.1 and at 1+2√3 (including the necessary nonbinary complement at the upper example). They are illustrations, not a finite truncation of the density theorem:

    p=theory/verified/2026-12-28-rational-support
    python3 -BS "$p/examples.py" | diff -u "$p/examples.json" -

No new interval or classical spectral gap, no Lean claim.
