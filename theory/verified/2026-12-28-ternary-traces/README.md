# Unbounded rational trace density for the one-ban arm sum

2026-12-28 UTC. Analytic extension of the [binary trace construction](../2026-12-28-rational-support/proof.md#3-elementary-binary-traces-at-arbitrary-precision), with no finite-projection premise in the density theorem.

Let C be the set of fractional continued fractions with ternary digits, avoiding the word 131 throughout the arm, and let B=3+C+C. For every t∈B∩(4.25,4.52173), rational heights with a positive-dimensional strict marked fiber are dense relative to B in this range. More precisely, in every neighborhood of t there is a rational r and compact K with dim_H K>0 such that r+K−K lies in the neighborhood and in B∩S. The construction uses explicitly guarded seams, not a claim that all pairs in an unrestricted ternary product are safe.

Combining with the [new local finite mesh](../../../research/2026-12-28-frontier-fine/README.md), every open interval contained in [4.31,4.311783] whose width is strictly above 2/(2·10^14+1) contains a rational r in S with positive-dimensional strict marked fiber. The single finer-mesh receipt uses only entry 11/12, both arms C, so its actual approximants lie in B. The new infinite-density theorem around *those actual points* lets us replace each proximity witness by an arbitrarily close rational r in B with positive-dimensional fiber. No assertion of interiority of B, or density in the whole real window at arbitrarily fine scales; arbitrarily small actual holes remain possible.

[Proof](proof.md) · [Finite local orientation and seam checks](check.py), [receipt](checks.json). Exact check:

    p=theory/verified/2026-12-28-ternary-traces
    python3 -BS "$p/check.py" | diff -u "$p/checks.json" -

The support conclusion is via actual padded principal maxima, not merely membership in a numerical projection.
