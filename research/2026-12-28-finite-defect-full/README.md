# Full bounded-radius finite-defect gaps, including the single central 3

28 December 2026 JST. Baseline main b922bc5e1be9303d075ba8d838f1e4eaf8cde0d9. These are restricted-model obstructions and explicit points in L∩M, **not classical spectral gaps and not new interval inclusions**. They refine the [previous short-ternary-defect experiment](../2026-12-27-finite-defect-frontier/README.md) by including the model with only a single 3.

Let F≤r be the marked maximal heights of bilateral words on digits 1,2,3 with central digit 3, no other 3 at distance >r, and arbitrary binary exteriors (digits 1,2). The mark must be a global maximum. This definition **allows no other 3 at all**, so F≤0=3+C₂+C₂, where C₂ is the continued-fraction Cantor set with digits 1,2. The previous radius-four and radius-five exclusions separately required at least one additional 3. We show two maximal gaps of the full F≤r, by locating exact gaps of F≤0 wholly inside those prior exclusions:

| r | Rational probe | Gap left | Gap right | Width approximately |
|---:|---:|---:|---:|---:|
| 4 | 1535/356 | 4.311797744864146702… | 4.311798627191689237… | 8.8232754e−7 |
| 5 | 8188/1899 | 4.311743022643393185… | 4.311743022643709100… | 3.1591519e−13 |

Both endpoints in each row are exact quadratic numbers in Q(√3); their rational coefficients and extremal prefixes are in [binary-two-gaps-independent.json](binary-two-gaps-independent.json). Both endpoints are actual classical Lagrange and Markov values. Explicit padded witnesses of radius **exactly r+1** lie strictly in the corresponding gaps, so the obstruction disappears at the next radius. Neither row is a classical gap.

## Exact exclusion and maximality

The minimum and maximum of C₂ are (√3−1)/2 and √3−1, realized respectively by periodic 21 and 12. The interval between them is invariant under both binary digit maps, with F₂(max)=min and F₁(min)=max; monotonicity and convergence of cylinders imply all binary tails inside, and the extrema are attained by the alternating periodic tails. For each ordered pair of finite outward binary prefixes u,v the sum of their two exact convex hulls, plus 3, contains every resulting marked value. Since all other digits are at most 2, the mark is automatically maximal at the heights here.

Discovery `search_binary.py` recursively splits the larger arm hull until the target rational is excluded or a depth/visit limit is reached. If all leaves are strictly below or above the target, the closest upper and lower hull endpoints on the two sides are actual sums of attained binary extremes. The gap is maximal in F≤0. The additional candidate search near the radius-five gap gave 8 unresolved probes and one exact gap; those unresolved cases have no exclusion claim (`binary-near-r6.jsonl`).

The separate audit `audit_binary_defect_gaps.py` uses exact quadratic arithmetic via rationalized unimodular matrix values, different split policy alternating by literal arm lengths, and verifies every leaf is at or below the proposed left endpoint, or at or above the proposed right endpoint. Bounds are compared by exact signed square comparisons, including ties. It checks equality of each endpoint to the stated pair of extremal binary cylinders, independently of discovery. The two complete binary partitions have 153 and 369 visited nodes (depths at most 10 and 20 before a split), respectively. The discovery partitions had 139 and 319 nodes.

The first exact gap lies wholly inside the [previous maximal radius-four gap with an additional 3](../2026-12-27-finite-defect-frontier/README.md#1-exact-radius-four-obstruction) in the larger set of marked heights (no maximal-center requirement). The second lies wholly inside the [previous radius-five maximal-center exclusion](../2026-12-27-finite-defect-frontier/README.md#2-radius-five-obstruction-near-the-proposed-stronger-guard), the rational closed window [4.311743,4.311746] excluding all such words with an additional 3. Both prior exact audits were replayed unchanged. Splitting the full model F≤r into words with or without additional 3 now excludes the entire indicated open interval, and the attained single-3 binary endpoints prove maximality in F≤r. They lie in L∩M by the finite-defect return criterion using the full binary shift, as all noncentral heights are <4.

## Escape witnesses at the next radius

The following literal words list both arms center-outwards, followed by all-2 tails (reverse first arm to form a physical bilateral sequence):

    radius 5: 12313221 |3| 111111111211
    radius 6: 121123112121121221112 |3| 112312111122112211211

The independent checker encloses √2−1 by exact rational square brackets on scale 2^120, applies each arm's literal integer matrix, checks that the central height lies strictly between the corresponding radical endpoints, then checks all other digit-3 positions using the same exact padded tails. Radius-five central height 4.31179811171114203789504… has all noncentral 3 heights ≤4.192652. Radius-six central height 4.31174302264354424077588… has all noncentral 3 heights ≤4.113996. Every other digit height is <4. Thus both are actual Markov maxima, and the same finite-defect return argument gives L membership (concatenate growing binary buffers and repeated marked copies with all-2 separators). The additional 3 is visibly at the required distance in each left outward arm. This explicitly shows the necessity of allowing larger defect radius or another type of background **for these model gaps**, without claiming the full spectra have a gap or that the existing verifier cannot cover them. The second gap lies just below the proposed frontier at 4.311744…; its actual larger-radius witness does not prove an interval around that point.

## Replay

    set -eo pipefail
    python3 -BS search_binary.py 1535/356 8188/1899 | diff -u binary-two-gaps.jsonl -
    python3 -BS audit_binary_defect_gaps.py | diff -u binary-two-gaps-independent.json -
    cd ../2026-12-27-finite-defect-frontier
    python3 -BS audit_radius4.py | diff -u radius4-audit.json -
    python3 -BS - <<'PY' | diff -u radius5-audit.json -
    from audit_r5 import *
    z=run(F('4.311743'),F('4.311746'));assert z['closed']
    print(json.dumps(z,indent=2))
    PY

All exact audits pass; only standard Python is used. No registry or figure change.
