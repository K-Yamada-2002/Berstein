# Ordered exits on 14,526 additional bands and local dimensions

Source owner PR #152 at fixed head cff86b7c4d2080bfe60e7ea1be09bd0535c4792c, path research/2026-12-28-bands. Independent review on checked main d5e72329918810d1e5167b3db1b202c044108632 with upstream fixed at 3d149dc34f94e67fee0bd2a9a51642a9ba8fd537. The exact source files and data are copied here unchanged. The proof is reconstructed below only from already verified main dependencies; no reliance on unreviewed analytical PRs.

Write E' for the set of accumulation points of E and define local Hausdorff (packing) dimension as the infimum of the corresponding dimensions of intersections with neighborhoods. Use d(t), S and I=(4.082,4.52173) as in the verified component dichotomy.

For every t in I, the following are equivalent: t belongs to S; the local Hausdorff dimension of L is 1; the local Hausdorff dimension of M is 1; the local packing dimension of M is 1. At each such t every neighborhood contains a dimension-one set in both spectra obtained by a finite block and two independent binary continued-fraction tails. No interiority is implied.

In the set V formed by the union
* (4.082,4.127328),
* (4.216371,4.52005],
* all 14,526 closed bands in bands.txt (endpoints in units of 10^-12),

one has S=L' and M'=M''. At any t in V ∩ (M' \ S), the local Hausdorff and packing dimensions of M and M \ L all equal d(t)>11/20. More precisely, all Markov values in some neighborhood of t have centered representations with at least one fractional arm from a fixed finite list of eventually periodic arms. Every neighborhood of such a t contains a bi-Lipschitz fractional-linear image of a Cantor set of dimension d(t) in M \ L.

The additional bands have total width .03691975; the union V ∩ [4.1,4.52] has width .36787675, about 87.58970238% of the conjecture interval. The remaining unclassified width is .05212325, with largest remaining interval width .000693625. These are ranges of the accumulation-point identities, not new intervals in either spectrum or bounds on actual gap width.

## Reproduction and trust

From the repository root:

    set -eo pipefail
    p=theory/verified/2026-12-28-ordered-bands
    w=$(mktemp -d)
    for name in check inspect; do
      c++ -std=c++17 -O3 -Wall -Wextra "$p/$name.cpp" -o "$w/$name"
    done
    "$w/check" < "$p/bands.txt" | diff -u "$p/report.txt" -
    "$w/check" --recipes < "$p/bands.txt" | "$w/inspect" "$p/bands.txt" | diff -u "$p/independent.txt" -
    python3 -BS "$p/check-counts.py" | diff -u "$p/counts.json" -

Fresh GCC replay on 28 Dec matched both pinned receipts: 31,853 pieces; 406,001 contexts; 35,060 exclusions; 27,051,918 improving-digit checks. The first implementation selects cuts and checks outward height caps; the second independently reads the complete certificate tree with a different integer scale and verifies necessary and sufficient constraints, including every better digit. The third Python calculation checks interval union arithmetic and the binary pressure weight.

[Analytical review and exact dependency boundary](proof.md). No new Lean result, no numerical interval extension or claimed classical gap. The original unverified owner proposals about asymptotic derivative rates, absolute continuity, rational-fiber dimensions and all-scale estimates are outside this package.
