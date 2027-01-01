# Quantitative local-cover consequence of the full 4.2 marked fiber pressure bound

Let \(t=21/5\), and let \(D=D_t\) be the left fractional projection of all classical marked witnesses of height exactly t, with every Perron height at most t, as in [the independently checked full-fiber theorem](../2027-01-01-fiber-420/README.md). No restriction to the lower-model ordinary language is imposed on D. At this height the marked digit is necessarily 3 and the right projection is exactly \(R=t-3-D\).

**Corollary.** Put \(s=0.442=221/500\). There is a constant C, independent of the location of the interval and of \(0<h\le r\le1\), such that every interval I of diameter at most r satisfies

\[
N_h(D\cap I)\le C(r/h)^s.
\]

Consequently, for sufficiently small r, the set of real numbers \(x+y+3\in[t-r,t+r]\) with \(\operatorname{dist}(x,D)\le r^5\) and \(\operatorname{dist}(y,R)\le r^5\) has outer Lebesgue measure \(O(r^{1.022})\). This holds without any noncentral guard on the recombined pair. In particular these restricted pairs alone cannot cover a whole neighborhood of t for arbitrarily small r. This statement does not exclude a spectral interval at 4.2 or other representations whose arms leave the exact fiber by more than r^5.

## Proof

The 4.2 upper graph uses the 387 necessary bans, exact finite rational equation residuals and six-digit histories, and has strict upper integer pressure at s=221/500. The two independent receipts give positive smallest integer slacks `2760416731207030022200` and `1370978940591044449680`; hence there is a strictly positive finite vector v and exact upper edge weights w_e dominating the true step multipliers to the power s, with \(\sum_e w_e v_{j(e)}<v_i\) at every vertex. The source theorem’s exact upper graph is a superset of D, and all its live paths meet the equality line. Its uniform finite residual bounds make left and right denominator products comparable on every path prefix. Stopping at the first prefix P=E_LE_R≥1/a gives rectangles with both side lengths between c a and C a, for positive model-dependent constants c,C independent of a and of the path. The overshoot is at most fourfold. Distinct stopped rectangles have disjoint interiors, because the arm selection is deterministic and distinct next digits have disjoint continued-fraction cylinders. Every stopped rectangle admits an exact equality pair in it.

For the global cover, the upper pressure inequality telescopes along a finite stopping antichain. More generally, start from any path prefix ending at state i and product P_0. For its descendants first stopped at product ≥1/h, the true relative product weight is \((P/P_0)^{-s}\). Computed edge-weight products dominate this true relative weight. Telescoping gives a sum of computed weights, multiplied by final vector coordinates, at most v_i. All vector coordinates are between fixed positive v_min,v_max; the overshoot at 1/h is at most 4. For a prefix first stopped at scale r, \(P_0\ge1/r\), so each descendant's true relative weight is at least \((h/(4r))^s\). Therefore at most \((v_{max}/v_{min})(4r/h)^s\) descendants suffice to cover the equality subset of that r-stopped parent at scale h, up to a fixed constant adjusting rectangle widths to the interval definition of N_h. If the prefix already exceeds the finer product threshold, use the parent itself; because h≤r and overshoot is bounded this adjustment is also uniform. In particular the global r-stop count is \(O(r^{-s})\).

If an r-stopped rectangle projects onto an interval I of diameter at most r, its x-interval has width \(O(r)\). An actual equality point in the rectangle then has x within \(O(r)\) of I and y=t−3−x, so the entire rectangle is inside an axis-parallel square of side \(O(r)\), uniformly in the location of I. Rectangles are disjoint in their interiors and each has area at least c²r². Only boundedly many such r-stopped parents can therefore intersect I. Each has a uniform descendant bound \(O((r/h)^s)\), proving the local covering estimate. All constants depend only on the one fixed finite upper graph and its vector, not on a location or scale.

For the outer-length assertion let h=r^5. Write x=u+ε and y=t−3−v+η with u,v∈D and |ε|,|η|≤h (D is compact, so distances are attained; using 2h instead gives the same conclusion). If x+y+3 lies in [t−r,t+r], then |u−v|≤r+2h≤3r. There are O(r^{-s}) r-stopped parents for u, and for each such parent only O(1) r-stopped parents for v whose projections may lie within 3r of u; use the same equality-line area-packing argument with an enlarged O(r)-length interval. Refine each of these parents to h; each needs O((r/h)^s) finer rectangles. Thus there are O(r^{-s}(r/h)^{2s}) relevant pairs of h-scale left intervals. Their differences, enlarged by the errors |ε|,|η|≤h, form intervals of length O(h). The total covering length is

\[
O\big(r^{-s}(r/h)^{2s}h\big)=O\big(r^s h^{1-2s}\big)
=O\big(r^{s+5(1-2s)}\big)=O(r^{1.022}).
\]

Since 1.022>1, this is o(r), proving the neighborhood obstruction. No new numerical calculation or additional pressure assumption is used beyond the independently checked upper certificate; no effectiveness claim for the constants is needed.
