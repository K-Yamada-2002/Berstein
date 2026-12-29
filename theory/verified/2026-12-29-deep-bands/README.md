# Long-period separators in the previously unresolved range

This extends the verified [ordered exits](../2026-12-28-ordered-bands/proof.md) by 27 disjoint additional closed bands, total width 0.000058895056. The same conclusions hold: S=L' and M'=M'' locally on each band, including the finite fixed-arm description and the off-support local dimension statement. **This adds no new spectral interval or actual gap.**

The more useful observation concerns the previous separator search limits. In its largest unresolved band (4.13335525,4.134048875), the narrow interval [4.133699999,4.133700001] admits both adjacent-digit separators with periods up to 76. The original finite-period cap 42 and horizon 128 fail in both splits, even allowing a larger past-context depth 24. A separate ablation with long periods but the old type of purely periodic exit works; allowing arbitrary guarded final exits instead while retaining the old period cap does not. These are failures of the stated algorithm, not a proof that no alternative shorter separator exists. The new receipts show that at least this particular hole is correctable without a genuinely new separator mechanism.

## Certificate proof

The ordered-exit proof in the referenced package applies without modifying its finite-to-infinite argument. At a candidate band [a,b], the checker takes every left-context suffix over the ternary alphabet, starting from the empty suffix. Each internal S node has all three children; an N leaf excludes the entire context or one outgoing digit through a finite necessary test; a Y leaf gives one outgoing branch and a periodic candidate with finite stem, even period, and finite ending before the all-2 tail. Strict height bounds on the new sites make that candidate approximable by genuine all-2 exits. The three necessary/sufficient checks are:

1. Maintain outward rectangles for the backward fraction and allowed next fraction via the same recurrence as the earlier proof. At cap b+2e-18, exhaust all earlier preferred digit choices in alternating continued-fraction order down to the stated finite horizon, plus 32 extra digits. No feasible candidate is discarded. A greedy search's failure or timeout does not imply a valid exclusion; only the resulting exhaustive certificate is accepted.
2. For a candidate with even period, take every phase of its period following a free-state 48-digit periodic history. Exhaust all earlier preferred digits and 32 further digits. This covers all first improvements beyond the finite prefix, because the suffix before each such improvement agrees with at least this much periodic history; the parity is constant on each phase because the period is even. The candidate is on the required weak side of the admissible branch, and the opposite adjacent digit is strictly on the other side.
3. Check three strict upper bounds on heights: the initial stem followed by sufficiently many periods, every internal periodic phase, and sufficiently many periods followed by the finite ending and an infinite all-2 tail. The repeated contexts are at least 48 digits long. All earlier and later omitted arms start from the invariant hull [.263,.792]; interval arithmetic therefore encloses all actual values. Binary heights are <4. In particular finite repetitions followed by the ending are valid with a uniform strict cap below a. All exact inequalities are checked with dyadic 2^126 outward rounding, independently of the generator's decimal-1e18 scale and heuristic search.

The upper margin is strict and the lower margin is established by the least of finitely many strict height guards. Thus both endpoint bands are legitimate in the ordered-exit theorem, which only needs these margins at each fixed parameter. The earlier overlap-graph proof handles equality of the limiting separator with an actual branch by arbitrarily long matching prefixes; it does not require a strict inequality on both branch tails. The same proof obtains all-2 connections for transient splits as well, so its fixed-arm and derived-set consequences apply.

## Reproduction

From this directory (no external writes):

    set -eo pipefail
    w=$(mktemp -d)
    for name in cuts_deep adaptive_bands old_control cuts_control_period cuts_control_ending; do
      c++ -std=c++17 -O3 "$name.cpp" -o "$w/$name"
    done
    printf '2000 4133699999000 4133700001000\n' | "$w/cuts_deep" 1 0 24 0 | diff -u center-wide.cells -
    "$w/adaptive_bands" 100 120 < initial-gaps.txt | diff -u adaptive120.cells -
    python3 -BS inspect_deep.py center-wide.cells | diff -u center-wide-inspection.txt -
    python3 -BS inspect_deep.py adaptive120.cells | diff -u adaptive120-inspection.txt -
    python3 -BS check-union.py ../2026-12-28-ordered-bands/bands.txt

The exact proof does not rely on deterministic regeneration of the adaptive heuristic: replaying `inspect_deep.py` on the two fixed certificate files is sufficient, together with the analytic ordered-exit argument. The independent inspection covers all 54 split certificates, comprising 295,566 necessary visits, 234,739 prefix comparisons, 31,872 periodic phase comparisons and 4,629 strict height guards. `check-union.py` checks that all are disjoint inside the earlier complement and that each has both splits. New total V width intersect [4.1,4.52] is 0.367935645056 (87.603725%).
