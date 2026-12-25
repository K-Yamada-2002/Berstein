# Enlarged lower-window safe backgrounds and exact maxima
Berstein main 688bf3a709898625e204203ef38fb0f0be33118f; 2026-12-25 JST.
This is a background language classification, **not a spectral interval**.

## Simple strict enlargement near 4.237
- The 11-ban 4.235-radius5 background is strictly enlarged by a nine-ban
  background consisting of CP26 plus just the palindrome 11111311111.
- Independent live-language inclusion in both directions gives a *periodic*
  witness 111111111311112 allowed by the larger family but rejected by the
  smaller one. It has 29 live DFA states, vs 35 previously.
- The direct independent rational maximum upper bound is 305/72 < 4.2369.
- The exact sharp Perron maximum is (758080-2949 sqrt(10))/176790,
  about 4.2352759951364. The radius6 form (14 bans/42 states) is **the same
  live language**, despite the longer presentation. Do not mistake raw
  syntactic differences for actual extra sequences.
- The enlarged language admits complete branch clock 48 states, then
  exact feedback clock 20 states (7 hubs, 485 mandatory moves), down
  from 971 previous mandatory moves for the smaller language.
  Optional two-return variants have 3263 moves. Both graphs preserve the
  entire live future language, exact outer tail and shape invariants.

## Strict expansions near 4.25
- 4.2498 radius5 (27 bans, 70 live states) strictly contains the prior
  4.249 radius5 (29 bans,67 states), witnessed by periodic
  111113111131113322.
- 4.2498 radius6 (51 bans,172 live states) strictly contains its radius5
  version, witnessed by periodic 111111111113111222.
- Exact maxima are (1976425-1868 sqrt(10))/463755 and
  (33001-1155 sqrt(10))/6906 respectively. Rational independent bounds
  50713/11935 and 67537/15892 are both strictly <4.2498.

## Independent exact sharp-maximum audit
Use symmetric bans and raw DFA trimmed of dead futures. For any centered
3, branch over the two arms until both have length maxForbiddenLength-1,
enforcing explicit forbidden windows. The lexicographically alternating
greedy live future is the greatest CF tail given the chosen prefix.
A rational 160-digit CF outer enclosure bounds each such greedy tail.
Prune only if the sum is strictly below a rational lower enclosure of
the proposed maximum. At remaining terminal nodes, cross-center
admissibility is already settled, and the two eventually-periodic greedy
CF tails (each in Q(sqrt(10))) give an exact upper bound. The exact
comparison checks equality or strict inequality to the declared
algebraic max. Every equality witness is independently raw-window
checked with sufficient full periodic repetitions; all other Perron
centers with digit <=2 are < 18/5. This proves exact sharpness without
using floating arithmetic or relying on the discovery program.

Replay:
    python3 -B live_audit.py safe-4.2369-r5.json safe-4.2369-r6.json safe-4.2498-r5.json safe-4.2498-r6.json | cmp - enlarged-live.audit.json
    python3 -B inclusion_audit.py | cmp - enlarged-inclusions.audit.json
    python3 -B sharp_cap_audit.py | cmp - sharp-cap.audit.json
    python3 -B full_clock_language_audit.py safe-4.2369-r5.json max2369-r5.graph | cmp - max2369-r5.audit.json
    for i in fvs0 fvs1d6; do
      python3 -B feedback_audit.py max2369-r5.graph max2369-$i.graph max2369-$i.graph.json safe-4.2369-r5.json | cmp - max2369-$i.audit.json
    done

No recursive band closure is implied.
