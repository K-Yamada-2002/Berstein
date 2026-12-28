# A periodic-only marker and a longer simple-component range

2026-12-28 UTC. Independent experiment on main `d5e72329918810d1e5167b3db1b202c044108632`, motivated by the existing [short-past separator theorem](../2026-12-28-crossings/separators.md). Upstream pin unchanged. This concerns actual classical bilateral words but the separation theorem below is conditional on a **marker occurrence**, not a classical spectral gap.

Put $T=4.1273712733$. Every bilateral word of positive integer digits containing `21323` or `32312` and with Markov height at most $T$ is, up to translation and reversal, the periodic orbit `(21323313)^infty`. Its height is
$$
  C=\frac{5\sqrt{10309}}{123}=4.1273677149100205\ldots.
$$
Thus $C$ is the exact minimum among all words with that marker, and excluding the orbit every such word has height strictly greater than $T$. The midpoint and endpoints of $(C,T]$ may still be attained by words without the marker.

As a consequence, with the earlier verified $d(t)$, $S$, and $L'$ notation, the lower simple-component range extends:
$$
 S=L' \quad\text{on }(4.082,4.1273712733).
$$
This improves the previous endpoint $4.127328$ by $0.0000432733$ without changing the classical inclusion registry. The upper range remains as before. We do not assert that any new interval belongs to either spectrum, or that $C$ is isolated in the unconstrained spectrum.

## Proof

Every word of height at most $T<4.4$ is ternary: digits 5 and above are impossible, and if 4 occurs then its height is greater than $4+2/5$ since all digits are at most 4. The interval $J=[.263,.792]$ is invariant under $F_a(x)=1/(a+x)$, $a=1,2,3$, and these images are disjoint and strictly ordered. Uniform contraction then places every infinite fractional tail inside $J$.

Begin with the core `21323`. For an arbitrary finite word $w$, enclose the outward arms at each 3 by applying the exact fractional maps corresponding to its known prefixes to $J$. If the maximum of the lower bounds of these heights exceeds $T$, then $w$ cannot occur in a word of height at most $T$. Starting with the core and extending by every pair of ternary digits, one at each end, retain every word passing this **necessary** test. By induction every actual occurrence survives at every stage. After 12 steps the single surviving word is
```
33132132331321323313213233132
```
which is exactly a subword of the stated period, containing the same marker at displacement $+8$ and $-8$. The census therefore applies around both neighboring occurrences. Iteration fixes the entire bilateral word, not just the inspected window. Reversal fixes the other case. To compute the height at a periodic digit, the positive root (eta) of the fixed-point equation of the regular complete-quotient matrix product $\begin{pmatrix}a&b\\c&d\end{pmatrix}=\prod \begin{pmatrix}k&1\\1&0\end{pmatrix}$ is the complete forward quotient, and its negative conjugate is minus the backwards fractional tail (by transposing and reversing the digit matrices). Their difference is $\sqrt{(a-d)^2+4bc}/c$, the Perron height. All eight rotations have discriminant 2319525 and the least denominator $c=369$, giving the displayed $C<T$. This also proves attainment.

For the second assertion use precisely the outer overlap graphs and two-cut lemma of the verified component dichotomy and separator theorem. Choose $4.082<u<T$, radius large enough that all bilateral paths in the outer graph have height strictly below $T$, and if $u\le4.12519$ also strictly below $4.1255$. In any nonsimple strongly connected component every path can be continued at a later split in two distinct ways; if it contained either marker, our classification would force the entire bilateral periodic orbit, which would forbid that split. Thus all paths in such components avoid both markers. Keep the previous low menu, replacing the cap $4.127328$ by $T$ in the comparisons, and treat the two markers as necessary forbidden words *only* in this nonsimple-component argument. The comparison using cap $4.1255$ still requires no new bans. The old `1312` and `1313` exclusions and all first-improvement tests then pass: the new verifier propagates the old necessary fractional intervals in outward dyadic arithmetic along every extension of length 12 and prunes any extension containing one of the marked words. No viable extension is lost by this necessary test. Phase/suffix repetition establishes the infinite alternating lexicographic comparisons.

The candidate separators are unchanged, and their inserted-site height guards are strict below the same old safe thresholds, independently checked by rational radius-31 windows. Taking at least 32 repetitions visits every window type at both boundaries and every internal phase; the infinite versions follow by convergence. Therefore both cuts at every nonsimple split connect to all-2, as in the previous proof. Outside $S$ within the enlarged range the neighborhood argument for nonprincipal SCCs therefore gives locally finitely many isolated $L$ points. Conversely $S\subset L$ and continuity of $d$ on $(4,4.4)$ excludes isolated points of $S$. This gives the asserted equality, on an **open** range only.

## Reproduction

Run the exact checker directly (Python 3, standard library only):
```sh
p=theory/verified/2026-12-28-mark-21323
python3 -BS "$p/check.py" | diff -u "$p/results.json" -
```

The unique-radius-12 census uses fractions and independently enumerates all 495 candidate windows tested over the levels. The separator implementation uses independent dyadic arithmetic as in the previous verified audit, including chronological forbidden-word suffixes and exact matrix hulls. The original exact rational separator implementation was also modified in a scratch copy to exclude the marks in finite lookahead and passed at the same cap. The negative controls check that the excluded word `32312` cannot be dropped in the arithmetic-only argument, and that the all-2 continuation is not rejected. No new theorem depends on an approximate exploratory beam or the owner PR's proposed analytical results.
