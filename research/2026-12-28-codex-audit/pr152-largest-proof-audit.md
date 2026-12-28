# Independent proof audit: four largest classical gaps, PR #152

Audited fixed PR head `1c682d82749c0498c274cea23d71f9a8bb4a432a` (28 December 2026 JST), directory `research/2026-12-28-largest`. No modifications to the PR, no GitHub writes. This audit by itself certifies **[4.52,4.528]**, and in particular the question on **[4.521,ν_F]**. Extending down to 4.1 requires a separately established gap-width bound there.

## Citation and scope

Harold Erazo, Carlos Matheus, and Carlos Gustavo Moreira, *Boundary of the Lagrange and Markov spectra near Hall's ray*, arXiv:2611.27731v1 [math.DS], submitted 20 November 2026 (manuscript dated 23 November). [Section 1.1, pp. 3–4](https://arxiv.org/pdf/2611.27731#page=4) explicitly asks whether Berstein's second gap `(ν**, μ**)` is the largest gap of the **Markov** spectrum in [4.521,ν_F]. The paper's displayed endpoints identify both this gap and rank 3, and its p. 2 gives ν_F < c_F < 4.528. The independently verified ranking proves uniqueness and also the analogous statement for the Lagrange spectrum. This is not a claim that Erazo et al. separately made the conjecture for L. I make no literature-priority claim for the additional ranks 2 and 4.

## Replay

All four existing commands succeeded, with the actual fixed file data (stdout log `pr152-largest-replay.txt`):

    python3 -BS research/2026-12-28-largest/largest.py
    python3 -BS research/2026-12-28-largest/ends.py
    python3 -BS research/2026-12-28-largest/order.py
    node research/2026-12-28-largest/direct.mjs

Third independent implementation (no PR imports):

    python3 -BS audit_pr152_largest.py /absolute/path/to/Berstein/research/2026-12-28-largest
    # Compare stdout to pr152-largest-independent.json (byte-exact).

The additional checker uses rational matrix hulls with the exact invariant alphabet-4 interval [1/5,5/6], all oriented central windows and explicit first-deviation exclusions. It independently computes all 878 periodic witnesses using two positive quadratic fixed points at **every** marked phase (not the trace/minimum-rotation formula). It uses outward rational square-root brackets with denominator 2^180. It derives exact equality of all eight radical endpoint formulas by substituting the literal table's periodic fixed points and rationalizing the heads. No floating comparisons certify statements.

## Soundness notes

1. Any Markov value <= 4.528 uses digits <= 4. Compactness of the alphabet-4 bilateral shift and continuity of Perron height allow translating a sequence of positions approaching its supremum, extracting a convergent subsequence, and obtaining a maximizing central position. It must be 3 or 4, since a center <=2 is strictly below 4 even with tail bound [0,1]. This captures **all** classical points, not just a chosen background language. L is a subset of M.
2. Exact hulls of every finite word use a rational containing interval; extensions are exhaustive and pruning only uses necessary comparisons. The third checker applies both the target inclusion and each noncentral lower bound <= min(central upper, target upper). For all four target gaps, after depth 17 every surviving oriented row has a centered radius-12 word equal to an endpoint pair or its reversal. Closure of the short core [4.521041,4.521263] is independently found at radius 8.
3. At the left-endpoint prefix, to move above the candidate at least one full fractional arm must increase; at the right-endpoint prefix, to move below it at least one arm must decrease. At the first differing digit, alternating continued-fraction lexicographic order identifies the required change: index even (starting 0) a smaller digit increases the arm, index odd reverses it. For each possible first deviation at n>=12, local height exclusions use the previous at most 16 digits, changed digit and up to two future digits, with free exterior tails. Every such deviation gives a local lower height strictly above the candidate gap's right endpoint (we even use its rational upper enclosure). Once n >= head length + 16, the context and parity repeat because the stated periods have even length. Thus checking n < head length +16+period length suffices for all n. No assumption on eventual periodicity of arbitrary witnesses; only endpoint tails are periodic. These local exclusions independently suffice without the PR's greedy forbidden-language proof.
4. The first left endpoint is the actual maximum of pure period 31312121; every phase is checked independently by exact Q(sqrt(103037)) signs (not approximate overlap). At each of the remaining seven endpoints, the third audit bounds every noncentral height for the finite isolated marker+heads+periods as well as the possible junction between repeated periods and all-2 padding. Radius 18 windows through sufficiently many complete periods include every phase; away from them all-2 windows have height <4. The resulting strict lower margin from the target proves the specified sequence attains its Markov maximum at the mark. Concatenating copies with increasingly many complete periods to either side and increasingly many 2 separators makes all noncentral windows either original periodic/marker windows or the verified joins. Uniform continuity gives target limsup: each copied mark agrees with the endpoint on increasing radii, all other sufficiently late heights are uniformly lower. It gives endpoint attainment in L, hence maximal open gaps in both spectra. This uses the explicit bounds, not mere Markov membership or finite-escape assumptions.
5. Once all four excluded open intervals have attained endpoints, the 847 periodic witnesses, sorted between them, give a strict upper bound on every remaining possible gap width, including portions adjacent to segment cuts. Exact outward witness enclosures suffice for spacing; the third audit checks actual ordering and that all points are consumed, with no unaccounted segment. Width ranking is separately strict by exact rational brackets of all eight endpoints. The closed-window comparison with 31 periodic witnesses proves the largest claim with no mesh or general endpoint calculations. Even if a candidate gap runs to the boundary of a restricted comparison range, segment cuts bound its length.

## What is verified

All 4 open intervals are maximal common gaps in classical L and M:
- rank 1: (4.5210390057737648078320588..., 4.5212652356170763811789458...), width 0.0002262298433115733468869...
- rank 2: (4.5213382764066977735798488..., 4.5213741093759239539925716...), width 0.0000358329692261804127228...
- rank 3: (4.5217154404845067739837738..., 4.5217316675757949708788458...), width 0.0000162270912881968950720...
- rank 4: (4.5212947429831802983684558..., 4.5213105133206180111918038...), width 0.0000157703374377128233480...

All other widths in [4.52,4.528] are <= 0.0000099799 (the original 0.00000999 bound is valid). The independent segment spacing ceilings in units 10^-10 are 99796, 96314, 99256, 98833, 99799, with 112,3,2,44,686 periodic witnesses respectively. The upper bound at the lower and upper cuts is a bound on holes contained in this comparison window. Main already establishes 4.52 ∈ L∩M. Freiman's Hall ray gives [4.528,∞) ⊂ L∩M.

The short comparison alone gives all other gap lengths <= 21995/10^8 by direct periodic value bounds, while the core excluded length is 22200/10^8. It is sufficient to answer the EMM conjecture without the new lower-range mesh; the full [4.1,∞) classification requires a gap-width control on [4.1,4.52] (the prior verified width bound <10^-11 already suffices for that classification, independently of the new sharp mesh).

No new interval claim here, no Lean formalization, and no inference that smaller gaps have been enumerated. All four gap results can be preserved independently of unresolved PR #152 sections. No reason to tie this result to new left-endpoint proofs or other tentative theory.
