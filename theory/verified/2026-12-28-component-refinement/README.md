# Past-conditioned refinement of the dimension dichotomy

Reviewed from PR #152, exact source head 1c682d82749c0498c274cea23d71f9a8bb4a432a, with the [basic independently reviewed component theorem](../2026-12-28-component-dichotomy/README.md). This proof does not depend on the new rank/escape interval in the PR, using the [older verified connected interval](../../../research/2026-12-25-digit-four-guard/endpoint-corollary.md) [4.31180159050316831821970,4.52] instead. It does not review conjugate or approximation-deficit results. No priority assertion.

Let I=(4.082,4.52173), J=[4.1,4.52], d(t) the classical Markov-sublevel *arm* dimension, S its relative support, and G(t) the set of irrationals with Lagrange constant t. For t∈S the basic theorem gives dim_H G(t)=dim_P G(t)=d(t)>11/20. The small alternative is sharpened as follows; all three columns give packing-dimension upper bounds (the two exceptional height sets are restricted to the named range):

| Range | Exact generator set at any t∉S | L outside S | M outside S |
|---|---:|---:|---:|
| I | 0.08 | 0.16 | 0.785 |
| J | 0.06 | 0.12 | 0.739 |

Hence Berstein's conjecture is equivalent to dim_H G(t)>0.06 at **every** t∈J (also equivalent with packing dimension). The reduction does **not** resolve this conjecture. See [proof.md](proof.md) for the full proof independent of the unreviewed PR sections. It spells out the preservation of actual completions, universally safe inserted bridges, alternating prefix order, no-exclusion on budget exhaustion, prefix-free stopping list induction, threshold/suffix coverage, pressure inequalities and combination into the above height bounds. It also proves the exact characterization of S as the closure (relative to I) of maxima of finite words padded by infinite 2s on both sides.

Combining this support characterization with the separate finite mesh and shell proofs gives [a proximity theorem for S itself](mesh-support.md): throughout J, dist(z,S)≤1/(2·10^13+1), and on [4.217,4.52], dist(z,S)≤|z−(2+√5)|/(2·10^11+1). Thus no flat interval of d within J has length ≥10^-13, and flat intervals close to 2+√5 satisfy an analogous relative-width bound. These are stronger constraints than spectral-gap widths, not a proof of strict increase or interval inclusion. They use the verified mesh fine/one plus bridge, shell and old main inclusion; no new rank dependency.

## Finite inputs and reproducibility

Original exact source and receipts (preserved without modifications):

    d=theory/verified/2026-12-28-component-refinement
    python3 -BS "$d/ceiling.py" | diff -u "$d/ceiling.json" -
    python3 -BS "$d/prune.py" | diff -u "$d/prune.json" -

The pressure upper vector uses 49 grid points (mesh=48) and 28 iterations, exact factors via integer powers; all listed necessary forbidden words are checked with complete finite contexts. The past-dependent prune test uses grid 10^35, upper weight rounding grid 10^10, necessary prefixes of length 24, sufficient bridges to 2∞, threshold subdivisions with both halves retained, and suffix subdivisions with all alphabet digits retained. The branch test closes all seven specified alphabet/split/range cases in the original receipt, with 8,312 leaves, 86,352,369 visits and 1,953,524 bridge-prefix comparisons; its largest upper weight numerator is 9,999,962,915 at scale 10^10. The analytical interpretation of these checks is separate, in proof.md. No floating estimate participates in an accepted inequality.

Independent checker sources are also included. `audit_pr152_ceiling.py` uses a separate mesh (96 subdivisions / 97 points), 40 iterations, 2^48 scale, and exact rational matrix-based guards. `audit_pr152_prune.py` uses a different dyadic grid 2^120, upper weights at 2^40 from a direct integer binary search, independent interval propagation and matrix evaluation, larger visit budget 1000, and independently records the threshold/past leaves. `audit_pr152_leaf_cover.py` tests every recorded leaf partition by unioning interval coverage along the suffix trie, without trusting the generating subdivision heuristic. Replay in an empty work directory for outputs, using the absolute source script path:

    python3 -BS "$d/audit_pr152_ceiling.py"
    cd /empty/work/directory
    python3 -BS /absolute/path/to/Berstein/$d/audit_pr152_prune.py
    python3 -BS /absolute/path/to/Berstein/$d/audit_pr152_leaf_cover.py independent-leaves-*.json

All scripts require enabled assertions. The independent code is a second computational check of the finite conditions, not Lean formalization. The full original exact replays and independent ceiling checks completed; all seven independent dyadic fork cases have complete leaf coverage. See [review-receipt.md](review-receipt.md) for exact statuses, arithmetic controls and hashes. The basic theorem's only prior dependencies are identical on old main b922bc5e and PR #152 (recorded separately in its source manifest). No modifications of the interval registry or figure are made by this theory package.
