# Independent fixed-ceiling and tangent-law review

Pinned proposal: [owner PR #152 at d033d083c72163eeab462edecc7afaa7b6a92c3f](https://github.com/K-Yamada-2002/Berstein/tree/d033d083c72163eeab462edecc7afaa7b6a92c3f). Review started 2026-12-29, not a new spectral interval and not a Lean proof.

## Result of this review

The finite-word smoothing, marked-site comparison, total-variation law, exact end-arm law and common tangent at 4.1 are reconstructed below. The separate input package proves the hypotheses listed in [fixed-ceiling.md](fixed-ceiling.md#inputs):
- [(W) uniform word bounds](../2026-12-29-periodic-normalization/foundation.md), especially (F);
- [(P) all-length normalization and marginals](../2026-12-29-periodic-normalization/circular.md#3-the-stationary-law-and-dependence-on-cap), especially (P5)–(P8);
- [(O) open end laws](../2026-12-29-periodic-normalization/operators.md#4-arbitrary-long-unperturbed-end-blocks), especially (O5).

Thus the conclusions have these independent analytic proofs as dependencies, not an assumption about the owner draft. Read as abstract statements, the files also make the conditional input list explicit. The tangent step additionally uses the previously verified [sharp pressure](../sharp-pressure-410.md) and [short-window renewal strip](../short-window-410.md) at 4.1. No analytical inference is accepted merely because a finite source replay passes.

- [Fixed-ceiling proof](fixed-ceiling.md): for $I=(a,b]\subset(A,A+1]$, $A\ge4$, $w=b-a$, the hypothesis package yields
  $$
  \|B(b)\nu|_I-\rho_b|_I\|_{\rm TV}\ll_A w^{2d(b)}\log(e/w).
  $$
  Here $\nu$ is the Stieltjes measure of the dimension function. There is no assumption of an existing density in this derivation. It follows from finite-frequency smoothing that this measure and the site laws have $L^p$ densities and positive power translation moduli for some $p>1$. The proof also gives the exact plateau test $d(a)<d(b)\iff \omega_b\{h_0>a\}>0$.
- [Common tangent proof](tangent.md): under that law, the end-law hypotheses and the verified equality-fiber/chart results, establish the power-rate local $L^p$ limit
  $$
  r^{1-P}d'(4.1+ru)\longrightarrow C|u|^{P-1},\qquad
  P=2d(4.1)-\dim_H D_{4.1}>1,
  $$
  with the same $C>0$ on both sides. The normalized density may have zeroes: the proof does **not** establish interiority.
- [Exact algebra checks](algebra_checks.py) verify pressure-gap elementary inequalities, rational exponent room, matrix identities for the arm/tangent formulas, and the combinatorial rotation count on finite tests. They are supplementary controls, not numerical substitutes for the analytic proof.

**Dependency boundary:** the verified uniform open/periodic theorem is imported from the sibling package; the two files here do not prove it again. The owner draft's proposed equivalence of Berstein with strict increase across the entire interval also requires the global support/dimension classification; it is not needed for the two theorems above. We do not adopt other claims in the owner's large PR.

## Additional independent consequences

By the common tangent theorem, each shell $r/2\le |t-4.1|\le r$ has total Lebesgue measure of the set $d'(t)=0$ at most $O(r^{1+p\xi})$ for some $p>1,\xi>0$, by the lower bound for the limit on the shell and Chebyshev. In particular the sum of widths of dimension plateaus inside that shell is at most this quantity. This is strictly stronger than bounding the width of one plateau, yet leaves arbitrarily thin plateaus open. Statements about actual spectral gaps require $S\subset L\cap M$ on the range in question (not re-established here).

## Reproduction

No paid computation or remote repository changes were made in this review. From this directory execute Python 3 with -BS on algebra_checks.py and compare the JSON. All estimates using unspecified constants are mathematical proofs rather than effective numerical lower limits on $r$.

### Replayed finite inputs

In a separate checkout of the pinned owner commit, without changing the branch, the two original finite checks were also replayed byte-for-byte (exit status zero):
- chart coefficient test: 202 accepted entries, 519 decorated entries, 1,912 reached state/parity combinations, 5,736 rational coefficient pairs;
- arm-law test: 10,920 cross maps, lower continuant 3, 25,488 exact marked trace identities.

To repeat from the root of the pinned checkout, run Python 3 with -BS on research/2026-12-28-tangent/check_coefficients.py and research/2026-12-28-ceiling/check_arms.py; compare with the pinned source's coefficients.json and arms.json. The fresh receipts and measured elapsed/CPU times are in replayed-*.json and replayed-*.log. The new independent algebra check was run twice with identical output: 51,200 pair formulas, 102,400 marked-arm weights, 43,648 cross contraction tests, 15,309 telescope steps, 8,190 rotation masks, and the integer exponent comparisons. Explicit wrong central signs, factors of ten and missing reversal were rejected on nondegenerate examples. These confirm algebra and the chart interface, not the claimed analytic results separately from the proofs.

See the sibling periodic package for its source and independent finite checks. The remaining chart/renewal finite checks were already independently completed for the earlier sharp-pressure/short-window theorems; these are cited proof dependencies rather than fresh replays here.
