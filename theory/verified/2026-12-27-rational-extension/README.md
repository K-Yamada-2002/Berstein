# Combined rational family through denominator 300: 11,508 density points and genuine fibers

2026-12-27 JST. The original denominator-220 family (6,184 rows), the new unfinished-window data (2,685 rows for denominator 221..300 and q<=4.312), and the new complementary right-region data (2,639 rows for denominator 221..300 and q>4.312) are now a **complete exact matched-return family for every reduced rational q in [4.1,4.52] of denominator at most 300**, with one row per height. Compact overlays replace 41 and 31 new high-cost rows, respectively; every cost across all 11,508 rows is then strictly below 2^50. All row guards and matrices are rechecked independently in one combined exact replay.

Each row supplies initial outward words u,v and two paired returns a/b,c/d preserving the marked rational equation and their actual suffix contexts. The independent checker verifies (i) precise coverage of the reduced rational set, disjoint partition into old/below/above, and pinned data SHA256s; (ii) all guards, pad joins, every explicit noncentral stem 3 with every possible four-digit outward prefix, exact projective conjugacy, two separated nonlinearly related squared returns; (iii) independent unsquared cylinder separation and exact continuant-product bound. The bulk guards for the three language variants and all exceptional stems are the same exact proof as documented in the base certificate. Thus every listed pair supports arbitrary independent binary continuations following the padded returns and is safe globally at marked heights sufficiently close to q; at exact q the mark is the unique maximum with noncentral heights at least 0.001 below it. Lagrange realizability follows from increasing finite blocks separated by all-2 runs, cuts inside binary tails preserving all noncentral guard windows. The proof applies all 5,324 new q individually, not only those below the previous spectrum frontier or those where a matched periodic orbit was initially found.

The separated two-return IFS on the first arm has minimum derivative bound (q_w+q'_w)^-2. By AM-GM its two derivative lower factors to power 1/50 have sum ≥2[(q_a+q'_a)(q_c+q'_c)]^(-1/50)>1. Continuity in the dimension exponent and the elementary bounded-distortion Frostman argument yield **Hausdorff dimension >1/50 for every genuine centered rational-height fiber in this finite family**. The matched equation preserves actual opposite tails, and the exact globally safe guard ensures these are genuine maximal representations. This uniform bound comes from the compact overlays; the original larger-cost rows are valid witnesses but need no old dimension cutoff for the density theorem.

By the independent density-one theorem reconstructed from #128 (published ARHW exponential renewal theorem plus uniform L1 smoothing and scale averaging), there are C,eta,r0>0 such that for all these 11,508 selected q and all 0<r<r0,

    |[q-r,q+r] \ (L3∩M3)| <= C r^(1+eta).

There are finitely many q, so positive minima of exponents/radii and maximum constants give one uniform choice. No effective eta or radius is asserted. q=4.1 additionally has this bound with the smaller binary sumset 3+C(2)+C(2). This is an actual total missing-length estimate, not merely a bound on individual holes or existence of points in each small window. No new nondegenerate interval, gap, or component endpoint is asserted.

## Two rigorous elementary consequences for gaps

1. **None of these selected rational q is an endpoint of a nondegenerate open gap of either classical L or M**. If one were such an endpoint, for every sufficiently small r the entire one-sided interval of length r next to q would be missing from that spectrum and hence from L3∩M3, contrary to O(r^(1+eta)). This does NOT exclude q as the endpoint of an existing interval accompanied by a sequence of arbitrarily small gaps accumulating immediately outside it. In particular q=4.1 is a two-sided density-one point but its interiority remains unresolved, consistent with d'(4.1)=0.
2. Every maximal gap of L or M meeting [4.1,4.52] must be entirely inside that range, since the two endpoints 4.1,4.52 of the conjectured interval are in both spectra. The current already-certified common interval begins below 4.312 and extends beyond 4.52, so any such gap lies below 4.312. The exact reduced rationals of denominator<=300 in [4.1,4.312] have maximum adjacent width 1/1188 (between 1262/297 and 17/4). A gap is contained strictly between two neighboring rationals (neither can equal a gap endpoint by item 1). Hence its width is **strictly less than 1/1188**. The prior finite denominator-220 argument gave <=1/868 by simple membership; the new bound ratio is 217/297. This bound is on all actual gaps, not a claim that there is one. There may be much smaller gaps.

## One combined replay command

From this folder:

```sh
python3 -BS check_combined.py \
  PATH_TO_BELOW_BASE PATH_TO_ABOVE_BASE \
  PATH_TO_BELOW_COMPACT_OVERLAY PATH_TO_ABOVE_COMPACT_OVERLAY \
  PATH_TO_ORIGINAL_DEN220_PAIRS_TXT_GZ | diff -u combined-audit.json -
```

In the portable checkout the four folders correspond to `public-below`, `public-above`, `public-compact`, `public-compact-above` respectively; on the repo they can be renamed or nested freely provided the command receives their paths. The original gzip is the tracked `research/2026-12-14-balanced-rational/pairs.txt.gz` (uncompressed hash pinned internally). The combined checker imports only `verify.py` from the below base folder (the independently implemented exact full-stem, context, conjugacy verifier) and revalidates every chosen final row, including every old row and every overlay, with no network or generator search. It also checks replacements target exactly the rows above the old cost cutoff and pins the two resulting overlayed plaintext hashes. The single output receipt records exact counts, guards, commutator and continuant bounds, strict Farey gap bound and combined final plaintext hash. Analytical arguments are in the independent density proof and the base certificates; no claim of Lean formalization or reproof of the cited external ARHW theorem.
