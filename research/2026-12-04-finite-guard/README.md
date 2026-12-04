# Finite all-position guards for W13 and R7 (2026-12-04)

The certified intervals, concrete entry bands, fixed masks, and successor closure checks are unchanged. The guard proof no longer assumes that an unknown tail in the far-position check avoids the forbidden words indefinitely. A far center has a finite window lying in one arm; at a greater distance the tail can eventually cross the exceptional mark. The former shortcut with infinite legal extrema did not account for that distinction.

For every ternary continued fraction use the invariant tail enclosure [1/4, 4/5]. Apply each finite prefix by the exact fractional-linear continued-fraction maps with outward orientation. At a 3-centered candidate stop only when the sum of the two rational upper bounds plus 3 is at most the claimed interval endpoint. If needed, extend the wider side, up to 20 known digits per arm. Enumerate every permitted extension at every split. For a center more than 20 positions from a mark this entire inspected window lies in one legal arm. For each of the 40 other noncentral positions use the fixed marked root and apply the avoidance restrictions separately on each side of the mark. Digits 1 and 2 are directly below both thresholds. At an unknown tail beyond the finite window only the invariant enclosure is used.

A standalone Node.js implementation uses directed integers on a 2^60 grid, with balanced-depth rather than width-based splitting, and reproduces the bounds for both constructions. The rational replay separately checks every ordered legal-suffix padding pair. For the periodic or successively longer padded words used for the Lagrange realization, take consecutive marked positions farther apart than twice the radius plus the fixed-prefix length. Then a window can encounter at most one marked defect, and exactly the same local bounds apply. The marked heights converge to the chosen height by cylinder shrinking.

| Certificate | Noncentral bound | Radius | Rational bulk nodes | Rational near-mark nodes | Independent integer bulk / near | Ordered padding pairs |
|---|---:|---:|---:|---:|---:|---:|
| R7 | 4.373476835167 | 20 | 202 | 2,163 | 208 / 2,247 | 841 |
| W13 | 4.373637185009 | 20 | 182 | 2,045 | 931 / 2,679 | 1,444 |

Replay the checks through either original verify.sh. The --local-only option checks the exact graph, physical entry, new guard and padding without repeating the prior independent successor-table replay. To replay only the guard, run:

    bash research/2026-12-04-finite-guard/verify-guards.sh

See the exact receipts in this directory. The earlier guard receipts remain in the certificate JSON as historical records, not as necessary premises. No Lean result or true left endpoint is claimed.
