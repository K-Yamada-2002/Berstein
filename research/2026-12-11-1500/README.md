# 2026-12-11 15 JST: derive rarer B18 cuts from the competing positions

This directory is exploratory. The initial certified left reach is
`g = 4.373473241262008878706334…` from #58. None of the point nets is a continuous interval proof. No global gap bound is inferred from these restricted models.

## What changes

Rather than taking substrings of only one old maximizing orbit, traverse
all potentially competing unmarked 3-edges in the one-mark B18 graph
(root `11133/12132`). Directed integer continued-fraction enclosures
discard a branch once its upper bound is below the chosen height. Split
the wider exterior first, and record decisive and unresolved contexts
separately at finite radius. Test minimal subsets of proposed exclusions
by actually rebuilding the graph. The path-relative decisive bound
does **not** make the text of the context a necessary forbidden word.
For necessity in an ordinary right-going arm, independently check every
possible compatible initial state and the same nominated center position.
A longer suffix which passes that test in the outward orientation is
needed on both outward arms, not in the reverse orientation as well.
No completeness claim is made for the necessary-cut lists.

The independent exact cap uses the earlier two-parser rational/BigInt
replay: it reconstructs the graph and all of its edges, bounds each
candidate, and verifies period polynomials for the extremal tails.
The retained cut sets from the two radius tests differ materially even
at identical target 4.37347. Short `31113121` lowers the cap to
4.373346040036779…; `21311131212` to 4.373438343944290…;
`323121212131113121212` to 4.373472917116576….
These are caps in the specified restricted graph only. A separate
factor screen tests 1,064 candidate words from the cut and extremal
contexts; 181 singleton restrictions pass the screening cap
4.3734732. Keep both the cap and the exact count of legal 72-digit words
when ranking. Retention is a finite grammar statistic, not a spectral
measure or a predictor of actual verifier closure.

## Six positive point controls, separate from table closure

Every window in chart-config.tsv has one accepted point in each of
50,000 strict equal bins up to 4.37347324127. The six witness sets may
overlap, so this is 300,000 **records**, not necessarily distinct points.
Each word uses the same marked root and two eventually constant-2
outward arms. Sample with a directed-cylinder tree; independently replay
strict bin membership and padding legality using Fraction and
continuant matrices. Independently of all automata and caps, the C++
GMP replay computes both tails at every 3 in every padded word, and
checks that the unique marked center is strictly largest. Positions
centered at 1 or 2 give at most 3.6. A changed bin and an inserted distant competing 3 were rejected.
The six generator/replay pairs and the exact cap digests are in
`receipts/central-points.json`.

These finite points lie in classical M. They also lie in L: for the
fixed finite block W, concatenate `W 2 W 22 W 222 W …`. At each fixed
3-offset inside a copy, both tails converge to those of the isolated
2-padded block by continued-fraction cylinder convergence. The finite
maximum over these offsets tends to the certified value; all other
locations are at most 3.6. A finite net does not certify even one
complete nondegenerate interval or determine a true component endpoint.

## Reproduce

Run `bash replay-points.sh EMPTY_OUTPUT_DIR` (Python 3, Node.js, jq,
C++17 and GMP). It regenerates the six nets instead of downloading
point files. Recheck the JSON receipts with the archived manifest.
For the finder, run `python3 src/guard_frontier.py TARGET RADIUS`,
e.g. 4.37347 with 10 and 13, and run `src/state_frontier.py` +
`src/context_words.py` to attach state suffixes and independently reject
nonuniform cut words. The filenames `raw/TARGET-RADIUS.json` and
`base18/marked-input.json` are inputs for the subset and factor scans.
The base witness is archived in the receipts, and `run-discovery.sh`
regenerates the fixed source matrix and shortlist.

For the table stage, place `src/` in a working directory as sibling of
`replay/research/` and `base18/`. Copy the pinned main source directories
under `replay/research/`. Run the #59
`verify.sh --prepare-only` with `AUDIT_WORKDIR` pointing at `base18/`;
this independently reconstructs and pins the inherited table/guard/entry
but is **not** a fresh full B18 closure run. The preparation and stock
sources are in pins.txt; compile scope.cpp with
`g++ -O3 -std=c++20 -pthread`. Run `prepare-chart.sh` for each configuration;
then `physical-deeper.sh` for the exact closer-to-cap entries.
`run-scope.sh LABEL CAP` is a *finder*; if it closes, replay the actual
chosen mask with the unmodified stock checker before claiming inclusion.
A successful physical entry does not establish its successors.
## Fixed atlas and directed scope controls

One same-root pair in the original chart coordinates reaches all the way
from 4.37334605 in the `31113121` model and from 4.37343835 in the
`21311131212` model. These are exact **physical** entries and are not
yet iterated. For the closest model (the 20-digit blocker), even the
entry at `4.373472917116577` is accepted. The widened exact entry uses
the same single demanded row as the 4.373473 probe. Its upper endpoint
4.37347324127 would overlap g if closure were established.

In the 20-digit model the full projected seed has 6,391,830 adopted
rows. The stock exact-transfer comparison identifies 6,140,255
unchanged parent signatures and 251,575 affected rows. The stock
checker found 8,857 failed rows among the affected roots on the full
projected child mask. An explicit stream comparison at 420,000 scoped
cells found these failures disjoint from the examined and pending
rows at that checkpoint. After reaching those regions, the first
scoped losses (geometry 5687, ratio bin −83, types 9/10) matched a
direct stock rejection on the full projection. Later deletions and
inverse-witness invalidations are not evidence of a gap or a lower
bound on the work needed for another construction.

The alternate physical chart (geometry 5509, bin −28, type 7) covers
the same rational interval when tested against the seed with the 8,857
stock-proven failures removed. These failures cannot be part of a
closed subset of that particular projected atlas: adding child bands
is monotone for the covering rule. Whether the alternate physical
entry survives the later dependency cascade is a separate question.

For the model where the guard was lowered with eight digits, the
corresponding starting transfer partition is 1,617,368 unchanged /
1,109,915 changed. It was substantially less forgiving than the rare
20-digit cut in the tested chart. Its physical entry near the cap is
still a starting point, not a verified interval. Use the exact target,
named mask and two guard bands when attempting a different chart.

The first necessary-cut replay at 4.3734732 validated one literal
across all its compatible states at radius 13. Radius 15 instead
returns eight validated words. After their addition the strict cap
is still approximately 4.37347320929, just above the target,
and a second round at the same radius returns no new words.
At 4.373473 the corresponding count is five, with residual cap
4.373473003334…. These are not cuts in the full classical language.
The separate JavaScript occurrence replay confirms the marked
positions and all starting-state cases at each round. If revisiting
necessary cuts, increase the radius where the remaining rival
still straddles the threshold, not the number of duplicate rounds.

## Exact coordinate quotient: discovery seed, not proof transfer

For the `21311131212` language, freezing geometry and every ordered
labeled transition reduces 138 states to 90. An independent parser
checked all 46,770 labeled transitions and the exact OR image of
the candidate seed and demand. This tests a different discovery
seed from the prior conservative intersection. It may add a
source row back when lifted, so no earlier certificate transfers
merely from the OR calculation. Require stock closure on the
lifted table and an exact physical entry before any inclusion claim.

The independently checked OR fold retained 3,069,265 seed rows;
the AND fold retains 1,501,693, both with the same two demanded
bits. The OR scope reached its 180,000-cell cap without closure;
no apples-to-apples time claim against an AND scope is made.

## Disposition

No new continuous interval, classical gap, or endpoint was proved
by this run. The 20-digit entry's original scope reached 820,000
checks; a late wave of support deletions increased the unresolved
reachable set from 46,800 (650k) to 235,440. The scope did not
eliminate the required entry either. A stock-pruned alternate
ran through 160,000 checks without additional losses, but still
had 380,590 unset reachable rows at the cap. Treat the source
and resume artifacts as discovery data, not a proof certificate.
The shorter eight- and eleven-digit alternatives have verified
caps and physical entries only. Preserve the positive point
checks and exact logs but leave main, interval registry, figure,
upstream pin, and Lean unchanged.

Next: use the smaller coordinate graph for a matched screened
seed comparison, or resume the stock-pruned alternate. Do not
repeat the full B18 guard or re-run the unpruned large primary
scope from scratch. The actual status, exact demand/guard checks
and per-process wall/user/system timings are in receipts.
