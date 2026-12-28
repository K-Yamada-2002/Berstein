# Finite proximity to the pressure support, not only to the spectra

This is a direct synthesis of the independently reviewed finite-component support characterization and the finite proximity certificates. It uses the [old main connected inclusion](../../../research/2026-12-25-digit-four-guard/endpoint-corollary.md) [4.31180159050316831821970,4.52]⊂L∩M, so **no new rank/interval theorem of PR #152 enters**. Let d(t) be classical Markov-sublevel arm dimension, I=(4.082,4.52173), S its relative support (the set where d(t−ε)<d(t+ε) for every sufficiently small positive ε). By the elementary principal-component theorem, S⊂L∩M, and by the all-2-padding argument in the accompanying proof S is exactly the relative closure of maxima of finite digit words padded by infinite 2s on both ends. This characterization needs only the basic component bound, not the refined numerical exponents.

**Theorem.** With B=2·10^13+1, for every real z∈[4.1,4.52],

    dist(z,S) ≤ 1/B.

For g=2+√5 and ν=2·10^11+1, on [4.217,4.52] we also have

    dist(z,S) ≤ |z−g|/ν.

In particular any open constant interval of d contained in [4.1,4.52] has length <10^-13. For an open constant interval contained in [4.217,4.52], its width w and its distance Δ from g satisfy w≤10^-11·Δ. Thus even plateaus of the arm dimension, not just gaps of either spectrum, are severely constrained. Neither assertion is a zero-error inclusion, a proof of strict increase of d, nor an exclusion of arbitrarily small plateaus or spectral gaps.

## 1. Every relevant certified marker height belongs to S

Use the standard Perron height h_i of a bilateral sequence on digits 1,2,3. The finite proximity proof first constructs pairs of infinite tails in one or five banned-word safety graphs, preceded by specified finite entrance words around a central 3. Its geometric chain certifies existence of such *actual infinite* tail pairs with a central marked value inside the prescribed error. A separate exact guard checks that the central height Q is a global maximum: the ordinary positions (all 1/2 positions and all sufficiently far 3s with a legal radius-R window) have height <=C where C=139957/34155 or 165907/39346 as appropriate; finitely many stem competitors are checked either by the same bound or by the exact shared-digit comparison. In each use for the proximity result the actual accepted central height Q exceeds C because the smallest target minus the certified error still exceeds C. For shell entries the bounds/guards are instead computed for each scaled job and have strict margin over every ordinary or stem competitor. Thus Q is a true bilateral maximum, not a hull-optimization estimate.

Truncate the two actual outward arms at increasing radii n beyond the entrance words. We may choose the cut places arbitrarily far out: their suffixes of length equal to max forbidden length minus 1 are legally reached by the graph's actual edges, as the literal suffix-product audit checks, and for sufficiently long prefixes these suffixes have no internal forbidden factor. The finite connector check in the proximity proof associates each such legal suffix w to a finite word v with w v followed by enough 2s containing no forbidden factor. Continuing indefinitely by 2 adds no forbidden word because each forbidden word contains 3 and the initial padding is at least as long as the longest ban. Use the connector in each outward direction independently; the ban sets are reversal symmetric. In the one-ban shell proof each legal cut suffix admits a direct continuation by 222 (verified by the corresponding literal suffix-pair test), so the same argument applies. The new word obtained by retaining the central finite segment, adding these two finite connectors and then infinite 2s on both sides is a genuine finite padded bilateral sequence. It is not required to preserve all old row certificates or the exact maximizing site.

All noncentral sites outside a fixed finite exceptional neighborhood of the original marker obey the ordinary bound C in these padded words for sufficiently late cuts. Indeed all radius-R windows wholly within the legal continuation region, including those near the new cuts, are free of the stated banned words; the checked ordinary height bound is unconditional on the exterior of that finite window. The two newly inserted ends are entirely outside the entrance/stem exception region. The finite number of exceptional positions (the central mark and the finitely many stem positions or neighboring sites not covered by ordinary windows) approach their original heights by uniform continuity, since both cut distances tend to infinity and every fixed centered window is eventually unchanged. Their original heights are all <=Q and the central one equals Q. Hence if H_n is the maximum of the new finite padded word, then limsup H_n<=max(C,Q)=Q and liminf H_n>=Q from the central site's heights. Thus H_n→Q, with no claim that Q is attained by a finite word. Since Q is in the open range I, eventually H_n∈I; by the support characterization each H_n is in S, and relative closedness gives Q∈S.

The same fixed-finite-exception argument covers the n-ones prefixes and allowed shell stems at any *fixed* shell parameter n (n'≥38 are treated uniformly for geometry but each resulting witness has a finite prefix of length n'). The ordinary bound applies beyond those finite prefixes and cuts; each shell job’s exact accepted entrance guard ensures its Q exceeds C. At the special number g=2+√5, use a single central 3 with longer and longer finite all-1 runs on either side followed by all 2s: noncentral digits are only 1/2 and hence their heights <4, while the central values tend to g. Thus g itself lies in S without needing to divide by zero in a relative estimate.

## 2. Proximity and plateau consequences

By the [fine/one proximity certificates](../../../research/2026-12-28-mesh/README.md) and [additional bridge](../../../research/2026-12-28-mesh/bridge.py) to 4.311802 (the latter checks 79 original entries, 645 advances and 63,494 visits; exact [receipt](../../../research/2026-12-28-mesh/bridge.json)), every target z in [4.1,4.311802] is within 1/B of a generated marked Q of the kind just discussed. Q belongs to I because the targets and the tiny error collar are strictly inside I. By Section 1, every such Q belongs to S, so the same proximity result holds with S in place of L∩M. On [4.311802,4.52] the old connected interval on main implies membership in S by the basic dichotomy: otherwise some open neighborhood where d is flat would have L intersection of packing dimension <1, incompatible with the known interval. The endpoints are included as well by one-sided approach from within the interval and closure of S. Thus all of [4.1,4.52] has the stated absolute distance bound.

The [shell theorem](../../../research/2026-12-28-mesh/shell.md), whose graph/relative error construction has been replayed over all 110 windows (34,597,219 advances), similarly gives a marked Q within |z−g|/ν on the two overlapping shell chains. Section 1 promotes each Q to S. At z=g there is exact membership. Outside those chains in [4.217,4.52], the original shell arithmetic verifies |z−g|/ν≥1/B, so the absolute bound suffices (using the additional one-window continuation and old interval as just described). This proves the relative estimate for S with exactly the same constants.

Finally, suppose d is constant on an open interval (a,b) of width w>0 within J. By definition its entire interior is disjoint from S, so at its midpoint z=(a+b)/2 the absolute distance to S is at least w/2. The absolute bound gives w≤2/B<10^-13. If the interval is in the relative range, it cannot contain g (because g∈S). Write Δ=dist(g,(a,b)), allowing Δ=0 for an endpoint. Then |z−g|=Δ+w/2. The relative bound yields

    w/2 ≤ (Δ+w/2)/ν,
    (ν−1)w ≤ 2Δ,
    w ≤ Δ/10^11.

In particular a nonzero open plateau cannot have g as its endpoint. These are precise **flat-interval width bounds**, stronger than just bounds for gaps of L or M. They do not assert any interval of strict monotonicity. S may contain gaps of arbitrarily small widths consistent with these inequalities. The proof is independent of the new rank or escape interval in PR #152; it uses the verified proximity extents and the older main inclusion only.

## Replay boundary

From the repository root, these are the exact finite inputs (all independently replayed in the parent review; bridge.py also supports checking the original kernel stdout against its recorded receipt):

    python3 -BS research/2026-12-28-mesh/verify.py --only fine
    python3 -BS research/2026-12-28-mesh/verify.py --only one
    python3 -BS research/2026-12-28-mesh/bridge.py
    python3 -BS research/2026-12-28-mesh/shell.py

The first two prove absolute mesh through 4.311783; the bridge covers [4.311783,4.311802]; the shell gives uniform relative error, including the infinite tail of scales beyond n=38. These computations do not directly check membership in S; Section 1 provides the exact analytic promotion.
