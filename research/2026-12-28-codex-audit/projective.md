# Independent review of the strict projective package

Reviewed the owner-submitted [PR #152](https://github.com/K-Yamada-2002/Berstein/pull/152), pinned to `1c682d82749c0498c274cea23d71f9a8bb4a432a`, against main `b922bc5e1be9303d075ba8d838f1e4eaf8cde0d9`. The upstream gitlink remains `3d149dc34f94e67fee0bd2a9a51642a9ba8fd537`. This note covers the projective package only, not the unrelated other proposals in that PR.

## Exact finite replays

On the cloud Linux machine, Python standard-library integer/Fraction arithmetic, no optimized assertions:

```sh
r=research/2026-12-28-projective
python3 -BS "$r/replay.py"
python3 -BS "$r/planes.py"
```

Both completed with exit code 0. The first exactly matched the saved result (2,400 rows, 4,324 bands, 21,046 proposals, 65,335 used transitions; 34 ordinary and 35 further entries, 326 and 427 competitor checks, 36 insertion-polynomial tests, 288 cascade-corner tests), and all four mutation controls refused. The separate halfspace/three-plane algorithm processed all 2,400 rows, 21,046 steps, 770,512 cut fragments, peak 99. CPU 11.6 s and 113.1 s respectively; wall 13.1 s and 130.9 s with concurrent work. Both algorithms use the same input table.

## Mathematical scope and independent review

- The local equation recurs by invertible fractional substitutions, so the six homogeneous target inequalities are linear in parent coefficients. Nonzero determinant plus (P,Q>1/6) gives positive projective scale and a diagonal solution within the physical chart. Each clipped polytope retains full-dimensional closed pieces; tangent pieces are covered by an adjacent closed piece. The two implementations use genuinely distinct intersection rules (labeled vertices versus halfspaces and integer minors). We inspected the coordinate signs, swap convention and the deterministic suffix legal transitions separately.
- Iterating legal steps gives initial exact zeros in nested cylinder pairs. The partial-derivative ratio bound follows from invertibility at a zero and compactness, and the finite positive-step repertoire plus contraction forces both accumulated lengths to diverge. This is why a table of projective equations, rather than sampling targets or assuming convergence, proves an interval.
- In ordinary entries, physical root membership reduces to six affine inequalities in (T); noncentral positions use the independent greedy extremum of each arm, including the possible crossing of the fixed central stem. One exceptional periodic pair yields exactly (6\sqrt{1495}/53). Legal padding to the all-2 cycle preserves the noncentral guard; increasing separation yields the same forward limsup even at equality. The insertion tests provide exact bounds on polynomial forms throughout each continuous scale interval.
- The perturbation argument normalizes and recomputes the approximate rational equation after every step. Uniform derivative distortion follows by summing the Hölder tails of the contracting prefix, so the error is (o(|D|+|E|)) uniformly over prefixes. Determinant comparability forces the two derivatives to remain comparable; the finite strict-enlargement surplus absorbs projective error at each step. Small Lipschitz observable perturbations, not arbitrary (C^0) perturbations, are essential. A compact interior subinterval gives a finite set of entrances with strict noncentral guard margins. This verifies the stated robust inclusion without claiming the boundary survives perturbation.
- The additional exact endpoint and infinitely many components are of the restricted marked witness set (mathcal P). The cascade exclusions rely on the three arm bans; they are not unrestricted gaps. The countable IFS dimension estimate is a Hausdorff-dimension estimate of that marked boundary, with finite-alphabet-separated sub-IFS lower and summable cylinder upper bounds. Some of those restricted boundary points are already in the ordinary interior. The separate first-window exclusion is for (M_3), not for the whole four-letter spectrum without further proof.

This package gives the compact independent three-ban proof of ([6\sqrt{1495}/53,5/2+7\sqrt3/6]\subset L_3\cap M_3), a second ternary interval ([4.521750950322,24933355/5508074-20117\sqrt3/16524222]\), and stability of compact interior subintervals under the stated perturbations. Neither changes the connected left reach in Berstein's target. The table is not Lean-formalized. No literature priority is asserted by this integration.
