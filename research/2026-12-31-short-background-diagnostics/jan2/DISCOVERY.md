# Complementary discovery pilots: moving-height grids and adaptive subboxes

All models use the same verified ordinary 222-block background unless otherwise stated. **No new interval, spectral gap or stronger exact obstruction is asserted by the floating exploratory runs.** The independently replayed exact fixed-cell obstruction is in the separate axis-bundle.

## 1. A genuinely different representation

The exact axis-specific obstruction motivates replacing horizontal fixed height cells by moving cells. A moving grid is specified by strictly increasing rational knots at both ends of every ratio bin. Interpolate linearly in q within the bin, and linearly in logical cell coordinate z between adjacent knots. Thus every cell endpoint moves piecewise-affinely with q; the grid agrees at shared bin boundaries. The target cell is not a fixed horizontal band.

The exact endpoint cancellation, proof obligations and possible parameter-cut refinement are in `affine-bands.md`. In particular, composing an affine child endpoint with the normalized height map eliminates the q' denominator, leaving two shape-dependent arm endpoints affine in the same parent q. This is an algebraic identity, not a closed table.

For discovery only, choose 64 interior grid segments (K=64) from regularized finite-sum quantiles. For each sign and q-bin boundary, evaluate every two-loop tail word on the midpoint tail, use the midpoint source past shape, and sort the pairwise projected sums. Blend the empirical quantiles with the identity grid using λ. The final grid is rounded to a **literal dyadic integer** grid with denominator 2^24 and checked for strictly increasing knots. The exploratory verifier samples only q-bin endpoint ratios and midpoint shapes, uses the exact shape of the moving representation but floating arithmetic and permissive 1e-13 comparisons (not a formal outer enclosure). It optimistically unions all incident donor ratio bins, and deletes a moving cell if not covered at one of the samples.

All four Q32/Z8192 initial masks had 524,288 logical moving cells. Final discovery trajectories:

| quantile weight λ | rounds to empty |
|---:|---:|
| 0 (identity) | 22 |
| .25 | 21 |
| .5 | 20 |
| .75 | 19 |

The identity grid control matches the earlier exact ratio-only fixed-cell count trajectory. Simply aligning the grids to these empirical quantiles did not rescue this model. A different moving-grid design, piecewise bands on shape/ratio, or an actual same-parameter chain proof remains open. Do not infer impossibility from the three nonzero λ **floating** runs.

The cached version `moving_necessary_fast.cpp` precomputes each source sample's physical parent grid and each projected donor knot array and uses sorted overlapping intervals plus binary searches. It is the actual floating pilot used for the table.

## 2. Exact moving-grid regression

`moving_exact_input.py` computes rational normalized endpoints, exact child ratio and bin memberships, then projects each literal child knot using both the original normalized formula O + D f(q') and the affine cancellation identity. Every resulting Fraction pair is checked equal before outward rounding to 2^-56. `moving_exact.cpp` carries projected endpoints and source moving-grid boundaries in scaled signed 128-bit integers, so it verifies whole parent moving cells exactly in the selected-sample necessary replay. It supports any literal monotone rational knot grid supplied by the discovery generator or elsewhere.

The K=1 identity-grid test verifies 29,280 exact projected knot identities. Its full 22-round retained-count trajectory matches the independently audited fixed-cell ratio-only test exactly, terminal zero. This is a regression and exact local arithmetic check on the new representation; it does not establish global closure for moving bands.

## 3. Other bounded floating sufficient controls

`uniform.cpp` forms whole-parameter-box guaranteed intersections of projected donor bands using corner endpoint extrema, then requires child masks common across all enclosing shape/ratio bins. This was a floating sufficient discovery routine only. For the original 12-loop language, S4/Q32/Z1024 lost all cells after 7 rounds; S8/Q64/Z4096 lost all after 8 rounds. Enlarging the first-return menu to length <=7 (21 loops, `alt222-L7-0.graph`, regenerated from the exact prior induced_graph.py) with S4/Q32/Z2048 lost all after 7 rounds.

`adaptive.cpp` instead subdivides each source parameter box into a 2x2x2 submesh and allows different move choices in every subbox, while sharing the same coarse donor table. The S4/Q32/Z4096 coarse grid with submesh2 on the original 12-loop language also lost all cells after 7 rounds. This is another incomplete exploratory negative result, not a necessary obstruction to adaptive tables or any actual mathematical sum set.

The source and logs are preserved to separate algorithmic attempts from exact obstructions. Reproduce in a scratch copy:

```sh
g++ -O2 -std=c++17 moving_necessary_fast.cpp -o moving_necessary_fast
for lambda in 0 .25 .5 .75; do
  python3 -BS moving_grid.py alt222-0.graph 32 64 "$lambda" "moving-$lambda.grid"
  ./moving_necessary_fast alt222-0.graph "moving-$lambda.grid" 8192 70 ratio "moving-$lambda.sparse" >"moving-$lambda.log"
done
g++ -O2 -std=c++17 moving_exact.cpp -o moving_exact
python3 -BS moving_grid.py alt222-0.graph 32 1 0 moving-ident.grid
python3 -BS moving_exact_input.py alt222-0.graph moving-ident.grid ratio >moving-ident.input
./moving_exact 8192 100 moving-ident.sparse <moving-ident.input >moving-ident.log
```

The uniform/adaptive control commands are
```sh
g++ -O3 -std=c++17 uniform.cpp -o uniform
g++ -O3 -std=c++17 adaptive.cpp -o adaptive
./uniform alt222-0.graph 4 32 1024 100 .05 trial4.sparse
./uniform alt222-0.graph 8 64 4096 100 .05 trial8.sparse
./uniform alt222-L7-0.graph 4 32 2048 100 .05 trial-L7-S4.sparse
./adaptive alt222-0.graph 4 32 4096 100 .05 adaptive-S4-sub2.sparse 2
```

## 4. Exact bounded moving-grid follow-up

To avoid spending the shared compute budget on 64-knot rational regeneration, take every eighth knot of the λ=.25 grid to form an eight-segment literal moving grid. This is a distinct grid, not the exact replay of the K64 floating pilot. With the same Q32/Z8192 and ratio-endpoint samples, the exact Fraction generator verifies **131,760** identities comparing direct normalized projection against the affine cancellation formula. The single exact moving-grid implementation then loses all logical cells after 21 rounds. This is an exact exploratory receipt on that one representation; it has **not** been independently reimplemented, so is not promoted to the independently verified core theorem. It does not rule out other moving grids. The source and literal knots are preserved.

```sh
python3 -BS moving_exact_input.py alt222-0.graph moving-quarter-K8.grid ratio >moving-quarter-K8.input
./moving_exact 8192 100 moving-quarter-K8.sparse <moving-quarter-K8.input >moving-quarter-K8.log
```

The full K64 rational geometry pilot was stopped before completion; none of its partial output is credited. The complete K8 receipt and floating K64 results are separate.
