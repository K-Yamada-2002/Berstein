# Independent replay of the four-word rank-and-substitution proof

Fixed original contribution: PR #127, head
`971a7eadc8f2f807ddc4b129a3702bfc1c98f720`, tree
`a7252afa8420cf78b08a5fcaa3c547032eb68b84`. The source
proof and code are preserved. All further verification used a
fresh cloud checkout and the pinned original mathematical input,
not the contributor's claimed receipt as an acceptance substitute.

## Verification obligations and implemented controls

- The original width table was independently replayed in full
  (1,478,232 rows, 617,323,516 nodes, 1,894,203,058 donor uses,
  zero failures). The independently measured old width result and
  complete attachment replay are included, with the latter
  exceeding 4.52005.
- All 19 initial ranked layers were regenerated. The first two
  were checked with the original unmodified serial program; the
  first layer was additionally repeated by a fork-based runner,
  and an independently implemented resume loader repeated the
  second layer byte for byte. Later layers used the same exact
  cover routine, read-only earlier-rank data, disjoint workers,
  sorted row/interval reconstruction, and checked arithmetic
  counters. The exact complete early and later rank data hashes
  match the original receipt; every independently measured layer
  is included in rank-reports.json.
- The original branch guard/reach calculation and flag generator
  were independently replayed on those actual regenerated files,
  including the exact rank-conditioned flag input SHA.
- The first inverse-preimage pass is parallelized across flags.
  With no outstanding protection duty, the fixed table, rank
  data and flagged cells are immutable; all geometric and
  recursive box predicates are the original ones. Memoization
  changes the time only. Workers return disjoint sorted failed
  flag indices and measured counters; the parent recombines them
  in the original order and checks the counts. The complete
  first-pass receipt is recorded separately. With actual final
  rank data, seven flags from the two hardest later passes were
  tested serially, in four workers, and by resuming a binary
  first-pass receipt. All counts and failed flag identities
  coincide (377,519 boxes; two refused flags in one cell).
  The remaining six phases use the original serial proof.
- The full inverse-preimage first-pass execution accepted the same
  flag outcomes and exact counts as the original, including
  106,158 flags, 964,620,563 boxes, and 4,807 refused flags in
  4,577 cells. This first-pass result alone is not closure.
- Independently, the rank-free guard (#136) and literal digit
  language / finite-tree guard in
  [the accompanying note](../../2026-12-25-digit-four-guard/README.md)
  establish the strict noncentral height cap and the infinite
  splice once actual rooted avoidance is proved. They do not
  substitute for any failed local closure.

## Reproduce

The fully serial published commands remain valid, notably:

    python3 -BS research/2026-12-25-revisable/local/four.py | diff -u research/2026-12-25-revisable/local/four.json -
    python3 -BS research/2026-12-20-width/span.py hazel

For the independent parallel acceleration, the four generator /
driver scripts are included here and use the original source
files; they are not new mathematical verifiers. At the repository
root, generate the resume and parallel rank source files beside
the original branch.cpp by running make-resume.py then
make-parallel.py. Compile branch-parallel.cpp and generate
local-parallel.cpp beside original local.cpp with
make-local-parallel.py SOURCE OUTPUT, then compile that with
C++17 -O3. Prepare fresh chart and rows via the original
branch/replay.py's departure.data function (no acceptance implied).
Start rank with empty lowres/bres/prefix files and restore count
zero; later stages load only complete previous-rank files:

    BRANCH_WORKERS=8 ./branch-parallel chart rows 1 4 bres lowres 0 empty-prefix > rank1.json

A deliberate stop before rank19 exits with status 2. Verify
each actual measured layer against the fixed layer receipt,
then concatenate lowres and bres into the next complete prefix
(no sorting across layers). Repeat with stage limit 2 and restore
count 1, until stage19 exits 0. Independently execute the old
width checker to create old-verified.json. Use the final driver
from the pinned checkout with its root path, compiled parallel
local checker, and actual JSON reports covering all 19 layers.
It regenerates the original branch check and flag plan, verifies
the hashes, executes the full parallel inverse pass, and checks
all remaining original substitution phases against four.json.
The first receipt may be resumed only with the externally hash-bound
metadata emitted by a complete matching execution. No missing layer,
flag, or later-phase record may be supplied from the published claim.

## Completed independent result

At 22:49:13 JST, all six subsequent closure phases completed:
remaining cells 401, 335, 90, 21, 5, 0. The compact independently
recomputed four-word result is byte-identical to the pinned
`local/four.json` (SHA-256
`f534219d0655530a170044c5f8ac45e5084512f40eafb2941842032be49547cf`);
the raw expanded receipt is also retained. All measured rank layer
outputs, full initial rank data SHA digests, flag data digest,
old width, root, original height graph, upper attachment, inverse
box counts, and local repairs match. Thus the complete four-word
claim [4.31180159050316831821970,4.52005] is independently verified
by exact executed checkers plus its analytic/infinite-continuation
argument. No optimality, new spectral gap or new Lean verification
is implied.

The actual first-phase parallel worker CPU times were approximately
251–268 seconds, and the later six serial phases took roughly
four minutes wall time. The full later rank replay started from the
independently saved rank-three prefix, with rank4 beginning at
22:05 JST; all 19 layers completed 22:38:15. Full closure completed
22:49:13. The separate earlier rank1–3 and old-width executions were
from this afternoon's independently measured run. No claimed author
outcomes filled any missing stage. The full final theorem is accepted;
we did not independently execute every intermediate variant's separate
checker or the other #128–134 analytical proposals.

The original analytic method was also independently scrutinized:
a monitored run loses rank at each continuing hand (including a
zero-digit restriction); every possible crossing of a specified
forbidden word through an interior cut is bounded by rank and
width, and the regenerated flags cover its compatible landing
atoms. A flagged old donation is either replaced before entering
its landing, or evaluated against all simultaneous outstanding
directives on the whole landing or the outward-rounded actual
preimage. New moves obey the same physical rank decrease and refuse
every flag on their landing. An individual arm attaches at most eight
digits, so a forbidden word of length at least eleven cannot be
completed without a boundary cut. The zero-count flags and the
all-flags condition are essential. Both arms grow without bound by
the width balance and finite zero-digit restrictions. The independently
checked literal-language reformulation, radius-35 height manifest,
and arbitrary-prefix padding yield the same L/M continuation
obligation without requiring the rank-conditioned height graph.
