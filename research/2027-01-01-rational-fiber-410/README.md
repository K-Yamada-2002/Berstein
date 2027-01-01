# Short guarded rational fibers and finite matched-graph pressure near 4.1

1 January 2027 JST. Baseline `841cdc8` (#205). This package extends exact local rational-fiber work and a **restricted** cross-family geometry experiment. It does not prove a new spectral interval or actual gap, and does not change any interval registry. Stronger global gap-width results from different methods are not superseded by this finite mesh.

## Public package and exact reconstruction

All proof explanations, source programs, indexes, audit summaries and discovery logs are directly visible in this directory. Bulky literal/pressure receipts are in the four logical compressed groups in `archives/`, split into parts no larger than 500 KiB. The index records each part hash, complete-concatenation SHA256, and every member hash. To reconstruct the checkable tree, run `python3 -BS archives/unpack.py` from any current directory; it verifies all hashes, exact member lists and extraction. Requires standard `tar`/`zstd`.

The large raw graph matrices (about 49.6 MB total) are intentionally not stored redundantly: `graph/rebuild-index.json` gives each exact target, root stems path, compiler mode, graph budget and raw SHA256, and `python3 -BS graph/rebuild.py` regenerates all periodically replayed raw graph files and verifies their original hashes and root stems. Requires a C++20 compiler, tested with g++ 14.2.0. You can regenerate only selected graphs, e.g. `python3 -BS graph/rebuild.py 525 845-full 2866`. This is separate from exact proof verification; no pressure receipt is accepted merely because its bytes match a hash. The exact independent audit checks the regenerated raw transitions, compressed paths, every pressure inequality and guard. No network or paid compute is needed for either unpacking or rebuilding. The graph raw file generation may take a few minutes for the two larger denominators.

## New literal families: all 30 short-denominator rational centers

The prior independently checked denominator≤220 dataset (`research/2026-12-14-balanced-rational/pairs.txt.gz`, uncompressed SHA256 `41c30349a49a9335d9e60b69784059ddaf921f04d5431494b61bf641b368d26a`) contains precisely 30 reduced rational levels in [4.1,4.102] (fresh uncompressed SHA and row-count check in `literal/prior-data-audit.json`, independent denominator enumeration in `literal/rational-list-audit.json`). All have previously known membership and a positive-dimensional strict difference-set construction. We reconstruct short entrance families at the 27 levels not already upgraded in the grid/restricted-hole work (which had upgraded 4.1, 775/189, 857/209).

For each of these 27 levels t, construct a compact left-arm set K_t with

    t + (K_t−K_t) ⊂ S ⊂ L₃∩M₃.

Combined with the earlier three, at **every reduced rational level of denominator ≤220 in [4.1,4.102] there is such a compact set with dim_H K_t>1/7 (using the enlarged graph certificates below)**. The literal certificates alone give the uniform bound >1/8. This is a uniform explicit finite-list statement, not a statement about unbounded denominators. The 27 new literal constructions all have stems of lengths at most 6 (each arm), with 25 additional fibers of strict dimension >1/7 except 845/206, whose literal proof is >1/8. The two targeted new levels inside the previous restricted outer-model hole (4.101501104,4.101599482) are:

| t | literal stems | literal loops | strict dim lower | exact physical diameter lower (decimal) |
|---|---|---:|---:|---:|
| 525/128 | 12112,21112 | 4347 | 1/6 | 0.00027799910050027446 |
| 808/197 | 2122,12121 | 969 | 1/7 | 0.0006782127721379676 |

The earlier literal certificates, reconstructed from `literal/prior-rows.txt`, had six initial return copies, making their entire left stem cylinders no wider than about 5.56e-50 and 1.41e-62 respectively. The new diameter lower bounds are many orders larger, while remaining diameters of compact sets, not interval widths. See `literal/index.json` for all 25 additional literal fibers and `literal/*-diameter*.json` for independent two-method diameter receipts of the targeted two.

### Exact proof mechanism

Here S is the ordinary support used in the [January 1 grid proof](../2027-01-01-grid-residual/README.md), contained in both classical ternary spectra by the established finite-defect closure and repetition argument. The ordinary language uses the same five reversal-invariant bans `131,2132,2312,2313,3132`, with invariant tail interval J=[5/19,19/24]. The exact noncentral ordinary upper height bound G=139957/34155 follows by checking the 60 legal radius-two centered windows and arbitrary J exteriors. Each entrance starts with two binary digits on each arm; every noncentral 3 therefore sees a radius-two window entirely inside its own arm. All independent entrance stem rectangles have exact lower bound strictly above G and upper bound below 4.52173. All literal seams are independently checked by both finite first/last-three interface tests and suffix-state transition identities; every complete return (and entrance stem) has a legal finite pad followed by all 2s, so every finite-defect approximation lies in the common ordinary support argument. This gives membership in S and L as in the earlier verified literal grid and hole packages.

For reduced t=p/n define H_t=[[0,n],[n,3n-p]], C_w the product of the digit Möbius matrices. If u,v are fixed stems, H=C_u^T H_t C_v. Every paired return (a,b) in a literal certificate satisfies C_a^T H C_b=±H. Finite repeated return words preserve the residual; the actual physical denominators grow without bound on both arms, so arbitrary matched infinite return codes have exact sum t. The left and right projection sets are consequently related by R=t−3−K. Arbitrary independent left and right paths, mixed at the marker, remain genuine strict heights by the checked full entrance rectangle and guard. For every literal IFS, left word images in J are pairwise separated; the exact weights z_i/Q>0 satisfy (z_i/Q)^q < m_i^p where s=p/q and m_i=576/(19c_i+24d_i)^2 is the left return's minimum absolute derivative. Their sum exceeds one. The usual stopping product probability argument gives dim_H K>s, with strictness by finite slack. The physical stem is bi-Lipschitz. Each extreme full loop interval contains actual points by infinitely repeating its loop, so the distance between extreme cylinders is a proven physical diameter lower bound. All these claims are checked with exact rational arithmetic in both `literal/audit_hole.py` and `literal/audit_hole_matrix.py` (different direct digit/bilinear and reverse-matrix/suffix algorithms).

## Graph pressure without literal first-return enumeration

The [direct graph-pressure theorem](graph/README.md) converts a finite exact asynchronous matched-state graph with a positive integer pressure vector into a strict dimension bound, without extracting thousands of literal loops. It is crucial not to claim disjointness of the entire projected hulls of right-only arrows. Instead at every raw branch the selected arm is the same for all arrows; first-digit intervals are disjoint. On a right branch the invertible residual gives a quantitative lower bound on separation of the corresponding *left* feasible values. A finite-state uniform positive separation, exact lower edge derivatives, and a stopping-product mass-distribution argument establish the dimension theorem. Both arms grow on every infinite path because an invertible residual cannot return unchanged after a nonempty one-arm positive-digit word. Full ordinary cap, entrance guard and padding are separately checked, including at all raw suffix states.

For 525/128 and 808/197 the direct graph theorem improves the strict dimension lower bound to >1/5 using 3,007 and 3,661 compressed vertices respectively. Their literal physical-diameter subfamilies are retained separately. The graph theorem also improves the literal bounds at 22 of the 25 other new levels after enlarging the weakest core. At ten of these levels the graph lower bound is >1/4. For each of the 25 choose the larger of the independently verified literal and graph bounds (`graph/index.json`). The 25 best lower-bound distribution is: ten at 1/4, four at 2/9, three at 1/5, four at 2/11, one at 1/6, three at 1/7. The largest full SCC was then used instead of the ≤30,000-state core at three weak literal levels, improving 845/206, 775/189 and 857/209 all to >1/4 (independently replayed closures have raw/retained counts 199,846/39,478, 175,601/35,278 and 164,103/33,052 respectively). This proves the stated uniform >1/7 across all 30 known small-denominator levels. The graph data are exact finite receipts; numerical sparse eigenvector discovery is not part of the verification. These improved exponents refer to graph-projected compact sets, not necessarily the same smaller literal IFS used in the mesh.

## Rigidity of literal paired-return reuse

[Separate elementary rigidity lemma](rigidity/README.md): two separated literal paired returns preserving an invertible form H force any other form H' preserved by the same paired words, with independent ± signs, to be proportional to H. The proof uses commuting with the two right return squares and a common-centralizer argument. Applied to primitive rational residuals, exact reuse of two separated literal pairs across distinct reduced denominators is impossible (same-residual transfer and its transpose variant remain valid). Exact linear equation rank checks at every new literal certificate are in `rigidity/audit.json`. No assertion is made about reuse of different pairs, shared subwords or interval methods.

## 40-family cross mesh and explicit point-only controls

Use the 13 earlier families, two newly enriched targeted literal families, and the 25 additional literal families above. Every one is orientated with its smaller physical fractional tail as K_i, so the matched right set is t_i−3−K_i. For any ordered pair whose full independent stem rectangle lies strictly between G and 4.52173, independently mixing them gives actual points `t_j+K_i−K_j` by the strict ordinary support proof. There are 1,372 safe ordered pairs out of 1,600.

For each family sample up to 32 complete repeated-loop periodic codes spread over its sorted left cylinders. Repeating a loop forever gives actual exact-height matched arms. Computing nested rational enclosures to width <10^-22 and rounding each sample outward at 10^18 produces integer endpoint enclosures of every safe cross witness. Include all 30 pre-existing denominator≤220 rational points and all 10 other grid centers in *every* baseline, even when their upgraded fiber families are not used. This is a stronger point-only control than only adding the two targeted rationals.

| families used for cross witnesses | actual witness enclosures within window | certified distinct points (disjoint enclosures) | maximum possible chain step |
|---|---:|---:|---:|
| previous 13 families + all 40 known points | 10,230 | 9,235 | 9.0637179370979e-5 |
| 15 families + all 40 known points | 16,612 | 15,563 | 5.7708293381251e-5 |
| all 40 families + all 40 known points | 457,933 | 450,198 | 3.426226109676e-6 |

The last chain step is exactly `856556527419/250000000000000000`. Consecutive enclosure endpoints bound the distance of the corresponding actual witnesses, regardless of their order inside overlapping enclosures. The chain includes both endpoints of [4.1,4.102], so any actual S/L/M gap wholly within that window has width bounded above by that step. This is a scoped explicit-witness mesh improvement over these small-family controls, **not** an improvement to the stronger previously verified global gap bound or an inclusion proof.

The first complete loop cylinder hulls rounded outward at 10^10 give a restricted finite-model outer cross cover, with 428,148 open holes even allowing all 1,600 cross products; its largest hole is `(640646871/156250000,41001433331/10000000000)` (approximately 4.1001399744–4.1001433331). These are holes of this extended finite-family model only, not gaps in either classical spectrum. Their existence explains why merely refining the same restricted families cannot yield complete coverage of the window. New representations are required to enter such outer holes.

`mesh/mesh.py` calculates the enclosures using forward Möbius products and integer rounded intervals; `mesh/audit_mesh.py` independently uses reverse digit recurrences for the entire word and periodic code, bilinear recurrence of all return identities, and event-sweep union instead of sorted incremental merges. Both use exact arithmetic; the ordered pair tests, all point-only baselines, exact witness chain step and distinct lower counts, and both outer unions are replayed independently. A third independent exact outer audit uses reverse matrix products and integer open-cell coverage on all 20,000,000 grid cells (1,081,117 raw rounded intervals), verifying that no interior zero-length interval can split an open-cell run. It reproduces both 428,148-hole counts and the exact largest-hole endpoints. See `mesh/outer-integer.json` and `mesh/audit_outer_integer.py` (NumPy int64 arrays only, no floating point). `mesh/geometry-new.json` and `audit-new.json` retain the intermediate independent 15-family comparison from the previous limited two-point control for provenance.

## Replay and scope

All verification commands use standard-library Python. Numerical graph pressure eigenvector discovery and the C++ graph-search driver are optional and not required to trust the certificate. From the bundle directory:

```
for p in 525 808; do
  for s in audit_hole audit_hole_matrix diameter diameter_matrix; do
    python3 -BS literal/$s.py literal/$p.json | diff -u literal/$p-$s.json -
  done
  python3 -BS literal/diameter_matrix.py literal/$p-prior.json | diff -u literal/$p-prior-diameter.json -
  python3 -BS graph/audit_core.py graph/$p-base.json graph/$p-core.txt graph/$p-1_5.json | diff -u graph/$p-1_5-audit.json -
done
for d in literal/bulk/*; do
  tag=$(python3 -c 'import json, sys; print(json.load(open(sys.argv[1]))["s"].replace("/", "_"))' "$d/accepted.json")
  for s in audit_hole audit_hole_matrix diameter diameter_matrix; do
    python3 -BS literal/$s.py "$d/accepted.json" | diff -u "$d/$s-$tag.json" -
  done
done
for p in 775 845 857; do
  python3 -BS graph/audit_core.py graph/$p-full-base.json graph/$p-full-core.txt graph/$p-full-1_4.json | diff -u graph/$p-full-audit.json -
done
for d in graph/bulk/*; do
  python3 -BS graph/audit_core.py "$d/base.json" "$d/core0.txt" "$d/accepted.json" | diff -u "$d/audit.json" -
done
python3 -BS literal/check_rational_list.py | diff -u literal/rational-list-audit.json -
python3 -BS rigidity/audit_rigidity.py literal/525.json literal/808.json literal/bulk/*/accepted.json extra/certs/2866.json extra/certs/2907.json | diff -u rigidity/audit.json -
(cd mesh; python3 -BS mesh.py manifest.json 32 | diff -u geometry32.json -)
(cd mesh; python3 -BS audit_mesh.py manifest.json geometry32.json | diff -u audit32.json -)
(cd mesh; python3 -BS hole_geometry.py manifest15.json | diff -u geometry-new.json -)
(cd mesh; python3 -BS audit_hole_geometry.py manifest15.json geometry-new.json | diff -u audit-new.json -)
```

All old family literal certificates copied into this archive are unchanged from the previous main grid/restricted-hole packages (except the two new literal files appended at indices 13 and 14 and the 25 new files thereafter). Their literal seam/guard proof receipts are already in those main packages. New literal discovery uses the exact residual-state C++ graph, a ≤30,000-state out-and-back distance core and prioritized first-return extraction. The recorded initial denominator list was complete by exact finite enumeration of the old file; the new 25 discovery runs all succeeded. No claim of optimizing the family, dimensions or gap-width bound is made here.

## Two smallest-denominator levels in the new restricted-model hole

The 40-family outer model's largest hole is witnessed by two **additional** rational centers beyond the previous denominator≤220 list. Exact integer enumeration shows its two smallest reduced denominators are 699 and 709, giving `2866/699` and `2907/709`, both lying strictly in the open restricted hole. Both are constructed by the same five-ban ordinary guard and independently audited literal returns, not inferred from the outer-model hole. Their stems are `2111/12112` and `12112/2111`, respectively, with 318 and 1319 paired returns, strict dimension lower >1/10 and >1/8, and diameter lower bounds approximately 0.00076815974 and 0.00075473205. The corresponding small graph pressure certificates independently give the same strict dimension bounds. Both meet the padding and exact stem rectangle obligations.

This is an explicit demonstration that the 40-family restricted-model hole is not a gap of the full spectra. The two rational levels are outside the prior 220-denominator certificate, and we do not assume novelty relative to every other possible method or literature result. Their actual representations are in `extra/certs/`.

A witness-only 42-family comparison retains the original 40 families and all known points, and includes the two new rational centers in the middle point-only control. For the full [4.1,4.102] window the new maximum step is 3.267246316783e-6 (the same as adding the two points alone); no global improvement from the new fibers is credited beyond that point-only effect. However **inside the former largest restricted opening** the new families give 686 exact enclosures / at least 684 distinct actual heights, with maximum possible local chain step ≤1.37782317989e-7, compared with 2.017792897774e-6 for the point-only control. This is an approximately 14.6-fold local improvement beyond adding the two rational centers alone, not a proof of any interval or absence of all smaller gaps. Both independent exact witness-only implementations use the same integer enclosures, with forward matrix products versus reverse digit recurrence. See `extra/result.json` and independent `extra/audit.json`. No 42-family outer-geometry census is claimed.

Replay:

```
for p in 2866 2907; do
  for s in audit_hole audit_hole_matrix diameter diameter_matrix; do
    python3 -BS literal/$s.py extra/certs/$p.json | diff -u extra/audits/$p-$s.json -
  done
done
python3 -BS graph/audit_core.py graph/2866-base.json graph/2866-core.txt graph/2866-1_10.json | diff -u graph/2866-audit.json -
python3 -BS graph/audit_core.py graph/2907-base.json graph/2907-core.txt graph/2907-1_8.json | diff -u graph/2907-audit.json -
(cd extra; python3 -BS witness42.py manifest.json | diff -u result.json -)
(cd extra; python3 -BS audit42.py manifest.json | diff -u audit.json -)
```
