# 2026-11-25 15 JST: local shape and width-ratio diagnostics

No new interval. Trial masks in this directory are neither certificates nor
negative statements about either spectrum. The exact centered-fiber result
has its own verified method entry and [separate record](../2026-11-24-near-4p1/complete-fiber.md).

## Strategy and controls

Compared at the same 4.1 target without restarting the old nine-word V1
mask: use exact last-K-digit shapes, the **ratio of cylinder widths**
(rather than the derivative-anchor ratio), and unions of positively long
normalized tiles. Width ratio updates multiply by the ratio of the two
child width fractions. Parent bands are tested with separate shape boxes;
for each possible destination ratio bin require the destination support.
The C++ programs use long doubles and are **only search diagnostics**.
The rational Python prototype reconstructs the formulae and checks a
proposed post-fixed list without trusting search output. The isolated
root row in negative-control.json must be rejected; it is not a proof.
A separate exact binding of any future physical root to a surviving set
of positively long bands is still required.

At W8 with K=4 and length <=3, the numerical graph with 48 tiles and
pitch 1.08 was empty in round 14 (108 s). At length <=4, same setting,
also empty in round 14 (636 s with concurrent jobs). At length <=3,
pitch 1.04, empty at round 16 (530 s). Splitting each parent ratio bin
into three local sub-bins before intersecting its coverage was empty
at round 15 (918 s with concurrent jobs). Replacing 48 separate tiles
by the largest one interval on a 32768 grid was empty at round 17
(171 s). K=8 sparse restriction to the exact 4.1 orbit exhausted at
round 6; the larger near-window restriction at round 8. With W9,
K=4, 64 tiles, pitch 1.06, and length <=3, the original long root kept
its target tile until round 12 and the whole graph was empty at 16
(217 s). Losing a numerical tile is not a certified exclusion for that
geometry.

Control: the same prototype at K=2, W={313}, 48 tiles and pitch 1.06
died at rounds 21 and 22 for length 3 and 4 respectively, although
the certified V1 length-4 approach succeeds. Thus closure failure in
this new approximation cannot be read as a statement that a grammar
or move menu mathematically cannot prove an interval. Compare against a
known-good row and retain exact shared endpoint equalities in a future
port.

In the targeted shape experiment, for the original long 4.1 root the
guard [4.1 ± 2e-10] occupies normalized coordinates approximately
[0.1508184873, 0.3353906586]. The rational one-step calculation with
three total digits sees 36 intersecting physical branches with one
ratio bin each. With last-four shape boxes and ratio pitch 1.08 there
are 29 branches, of which 27 need two bins and two need three. These
initial covers assume the computed child ranges; they do not establish
a post-fixed family.

## What the tests found about the third branch

The longer pair A/B = 12123121231211 / 2123313312111 cannot realize any
Markov value in the closed band [4.0999999998206449862,4.09999999982064518]
even with **no** forbidden words in either continuation. Use ternary
digits (forced by the height), append all digits on the currently wider
arm, use cylinder hulls with tail box J and reject when a specified
competitor's lower height already exceeds the top of the band. Exact
integer and independent rational frontiers both go empty at step 31.
Neither the overall spectrum nor the entire short third branch is
excluded.

The alternate fixed core A′/B′ = 1212312123122 / 2123313312121, in the same
short 1212/2123 branch, restores a concrete point inside that band:
append all 2s forever to 12123121231223211111111 / 21233133121212311112.
The height starts 4.099999999820645063277…, and the fixed competitors
are below 4.095 for all legal tails of the alternate shorter core.
Both last-five collars are legal under W8 and W9. This supplies a
different physical root and not a new closed interval. Very slightly
longer 14-digit seeds can be useful for numerical projection but
must not silently replace these audited 13-digit cores.

A genuinely broader third-root language is W17 in safe-rule-5-8.json.
It replaces 23121/12132 in W9 by ten selective patterns of lengths
7–8. These all contain one of the old banned patterns. They were
selected to hit the dangerous length-11 windows without banning
short factors that can occur in the exact centered chart's bulk
projection. Independent Fraction enumeration: 29,937 legal
radius-five 3-centered windows, uniform upper 4.099616371, 54
suffix contexts and every context caps to a 2-loop with <=5 digits.
Both checked cores work because the boundary window meets at most
five fixed digits, a safe collar, and the remaining part obeys the
terminal grammar. Thus the same long capped-copy argument applies
to these roots. One example at 4.0999999998206451379378… from A′/B′
uses an actual variable-tail occurrence denied by W9. This proves
a language gain; it does not show that W9 could not represent the
same height through other allowed tails.

K=8 sparse W9 and W17, matched branch selection 2+3, initial guard
radius 1e-13, two parent ratio sub-bins and two bins of padding,
both lost all rows at round 8 (11.1/12.6 s respectively). The
whitelist itself is not exhaustive. Do not repeat these cold runs.

## Rerun selected experiments

Use a scratch directory if running alongside other work. Outputs are
small except generated local whitelists and optional masks.

    python3 residual-audit.py
    python3 audit-guard.py
    python3 exact-transfer.py
    python3 sparse-audit.py negative-control.json  # expected rejection
    c++ -O3 -std=c++17 -fopenmp tile-correlated.cpp -o tile
    OMP_NUM_THREADS=4 ./tile 4 3 48 1.08 24 3.5 0 1
    WORDS=9 OMP_NUM_THREADS=4 ./tile 4 3 64 1.06 28 3.5 0 1
    WORDS=313 TARGET=4.5 OMP_NUM_THREADS=3 ./tile 2 4 48 1.06 50 4.8 0 1
    c++ -O3 -std=c++17 -fopenmp tile-sparse-flex.cpp -o tile-sparse
    WORDS=9 PRECISION=48 node local-cover-flex.mjs 100000000000000000000000000000000000 19 20000 23 0 stats 8 1.04 w9.tsv
    RULES_FILE=safe-rule-5-8.json PRECISION=48 node local-cover-flex.mjs 100000000000000000000000000000000000 19 20000 23 0 stats 8 1.04 w17.tsv
    WORDS=9 OMP_NUM_THREADS=2 ./tile-sparse 8 4 64 1.04 40 3.5 0 2 w9.tsv 2 w9-mask.json
    WORDS=17 OMP_NUM_THREADS=2 ./tile-sparse 8 4 64 1.04 40 3.5 0 2 w17.tsv 2 w17-mask.json

Width ratio bins here are not the stock V1 anchors and existing bin
numbers are not interchangeable. With AT MOST one digit appended per
locally balanced outward split, hull divisions supply only outer
tests. Longer guarded moves need independent transfer and a fixed
family. No registry, figure, pinned upstream or solver trust boundary
was changed.

## Follow-up checks

- Chart W17 for the original A/B has 758 states and 592 live, vs W9's 449 and 335. A concrete eventually periodic exact 4.1 witness admitted by W17 and rejected by W9 checks with `python3 verify-w17-anchor.py`. Its conjunction uses the dominance and seam checks in `audit-guard.py`. Both charts for the alternate A′/B′ exclude the exact 4.1 hit (three states all removed), so use A′/B′ deliberately for a negative-side patch rather than a return at the exact height.
- The 39 necessary words compiled by the complete exact-fiber proof are also necessary for arbitrary centered heights ≤4.10001: the smallest checked lower-height excess over 4.1 is 8344459/652091608110 > 1e-5. For reusing this input above 4.1, the auxiliary forbidden-word test itself persists, not the exact Möbius chart at a different height.
- The midpoint-only numerical control `POINT=1 WORDS=9 ./tile 4 3 64 1.06 32 3.5 0 1` still has all three root tiles after round 18, unlike the robust-box approximation (empty round 16). This is not an optimistic *mathematical upper bound*: a midpoint representative can reround the parameters at every transition and need not trace any true path. It shows which abstraction changes the diagnostic, not a closed physical family.
- A correlated-overlap experiment is available with CHAIN=1. After multiplying each normalized endpoint by 1+rho, two child intervals whose robust endpoint enclosures overlap at both rho endpoints overlap at every intermediate rho. The code forms connected chains and takes an interval common to the chain union. This retains some overlaps discarded by intersecting over rho independently for every arc. Calibrate against the certified 313 length-4 case before using it to steer additional 4.1 runs.

At [4.1 ± 2e-10], the 39 necessary words and all specified competitor lower bounds give a complete outer census through 18 digits per arm, not just the exact-height chart. Two exact computations (Node CF recursion, Python independent forward continuant matrices) agree on 135,807 reflected-canonical prefix pairs. In any true centered witness from that band, every other height within distance 11 is below 4.096368; the largest enclosure at a 3 was the exact rational 186534776555757548638/45536626924685218623. Nothing is inferred about competing peaks farther away at perturbed heights. Replay: `node near-isolation.mjs 18` and `python3 verify-near-isolation.py`.

The point-only W9 graph subsequently died at r31 (702 s). The exact shared-ratio chain arithmetic is available in `sparse-audit-chain.py`; `--self-test` checks a two-arc overlap lost in the independent-corner version, and the deliberately nonclosed root remains rejected. This optional overlap test is not a closed certificate in either language.

**End of the matched positive-control trial.** On `{313}`, K=2, 64 tiles, width-ratio pitch 1.04, total move length at most four, decorrelated depletion ended at r28 (223 s) and correlated chaining at r33 (525 s). This is a gain in the prototype's survival time, not recovery of the real V1 certificate. Stop these settings instead of repeating them. First bind a known-positive V1 row to width coordinates while preserving equal endpoints and the shape/ratio correlation. Then choose a narrow off-exact W17 target, not merely a chart at the single height.

## 22 JST follow-up

[Alias-preserving V1 diagnostics](v1-native/README.md): the positive control passed with all 2,131,652 old rows; narrower physical tests distinguish the W8 donor loss from W17 ratio-bin loss. The verified mathematical results are on their own PRs. This branch remains a draft.
