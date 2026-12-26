# 26 December afternoon: controlled short-word frontier and mixed arms

Exploratory work only unless explicitly linked to accepted main results.
The current connected component's independently proved left reach is
the exact quadratic number B* (inward ledger 4.311801590503168319).
No later interval or global gap is asserted in this record.

Pinned main at start: 76e42c68d2debc3cc8383e43cac62212666246c5.
Upstream fixed at 3d149dc34f94e67fee0bd2a9a51642a9ba8fd537.
The reviewed theoretical and method outcomes are separately incorporated
in [#141](https://github.com/K-Yamada-2002/Berstein/pull/141) and
[#142](https://github.com/K-Yamada-2002/Berstein/pull/142). See the
[method log on main](https://github.com/K-Yamada-2002/Berstein/blob/248cac3abf3c38da8c025a7d2d8cf5f4bccd92ae/docs/method-changes.md).
The broader analytical proposals #128--134 remain under review.

## 1. Short3211, rooted closure, and donor-demand accounting

The restored candidate chart, original geometry and root 60729:81--82
are unchanged from the previous evening. The starting checkpoint
has SHA-256 dc7155b53c5e02c9c04cef59b442ccd0df1e2ec4e7e6e0bde2437462a2b668d1.
Its missing count was 1,298,352. In six disjoint fixed-wanted shards,
three alternative traversal orders, and a two-atom donor halo sample,
we captured proposals and chose nonoverlapping target pieces by a
greedy preference for lower unproved donor volume. Every chosen
target was independently replayed on its own captured donor runs.
53,513/53,513 blocks passed; 482,417 previously missing target atoms
were gained while adding exactly seven distinct demanded atoms.
Missing fell to 815,942 (37.16%), but the greatest closed core was empty.
No simultaneous interval was proved.

The subsequent 16,384-pop continuation (133,162 checks, 27,359
deletions, measured 355.712 s) grew the frontier to 1,676,227 missing,
2,037,617 locally supported atoms, no closed core. This is worse than
the starting number despite the locally successful saturation.
It confirms that local demand reduction and progress toward a closed
invariant family are different.

Second controlled saturation **from the pre-continuation graft**:
raw W-only, exact shape-supported W-only, atom halos and adjacent
ratio-bin halos, with or without proved/wanted/allowed donor tiering.
531/531 selected blocks independently pass; 1,465 additional target
atoms and 107 additional wanted atoms reduce 815,942 to 814,584,
still no closure. Gains in matched first 512 rows under the same
fixed W: 401 raw, 424 S16 supported, 1,706 S32 supported.
All 568 S32 blocks independently passed on their exact S32 support
and captured donors; no new demand. This is a local refinement,
not proof of interval inclusion or a speedup at equal wall time.
Total depth 12 capture accepted 11/11 blocks and 29 atoms on the first
19 rows (vs six at depth 8), but spent 602 seconds on these 19.
The S16 supported depth-8 run covered 1,376 rows in 600 seconds.
Thus deeper or finer geometry can help some local demands, but on
this snapshot it did not remotely establish closure.

## 2. Other short-language roots

The three-extra-word alternate root 119833:51--52 near 4.308881:
8,917/8,917 captures independently replayed, 91,378 new locally
supported atoms, zero added obligations. Missing 2,956,341 -> 2,864,963.
A 16,384-pop continuation (48,968 checks, 7,307 deletions, 216.568 s)
ends at 3,625,250 missing, no core. The archived shape-support mask
contains independently regenerated exact support for this alternate root.

For the alternative short21123 language of the same cap, two fresh
cold-start searches for root 26371:81--82 were launched (raw candidate
and exact supported/old-preferred). No prior deletion or proof block
was taken as accepted. See final table below.

## 3. Mixed arms

The novel idea of placing A = Hazel+3211 on one arm and
B = Hazel+21123,31123 on the other was checked independently in #142.
Both orders have the same strict rational noncentral bound
4.311667686668, including the fixed central crossing. Cross-tag
84-state charts preserve the arm languages when physical widths swap.
Root rows AB 131959 and BA 60729, atom 81, correspond to the same
small band near 4.311755. Actual fresh raw searches run independently.
In addition, project the locally captured masks of the symmetric A
and B searches through the unique old Hazel state labels: union
3,311,863 normalized atoms (6,623,726 in the two cross orientations),
intersection 128,983 (257,966 in the two orientations). These are
hints, not transferable proofs. The exact local root check passes
for union and broad masks on both orderings, fails on the intersection.
A further restricted-candidate search uses the union, exact support
and the AB root. All actual global closure tests remain necessary.

## 4. All-path gap attempts and fixed-root outer sets

The finite rank/GMP sieve in #142 independently reproduced two known
gap samples. At 4.31179, 4.3117, 4.30888, the large graph runs were
stopped when concurrent state growth approached memory limits; exact
strike sets (79,503 / 63,645 / 83,505 words) are retained separately.
At 4.311755, inside the proposed narrow short-root band, a capped
run reached 1,294,920 viable states after 79,025 distinct bans.
The last completed round still has lower graph maximum > target.
No new gap certificate resulted. The earlier Python direct route
timed out; its finite-rank counterpart was stopped after the faster
compiled method replicated the small control. The new C++ implementation
fixes long checkpoint integer overflow and is independently checked
on 60 automata, 1,896 prefix comparisons, and known-gap certificates.
The unbounded mathematical theorem is separate.

Independent exact rational outer-coverage searches for the literal
short3211, short21123, and shortboth alternate roots, each capped
at 300,000 pair visits, found no uncovered open interval in the tested
atom windows; the unresolved frontiers are large (580,167 / 574,079 /
552,253). Narrow point-neighborhood tests also retained 371,251 /
326,988 / 483,449 unresolved branches. This neither proves root
realizability nor excludes a smaller hole. The exact outer algorithm
retains unprocessed frontier boxes, so no failure is interpreted
as a spectral or local gap.

## 5. Reproducibility boundary

Source scripts and small actual receipts are retained here, and full
input/checkpoint/deletion and proposal records are archived separately.
The reconstructed public chart and height proof are independently
replayable from #142, but the large *exploratory* restart inputs are
not all committed here. The masks in the logs are not globally
closed certificates. Local replay uses an independent product proof
with only recorded donor intervals and the actual geometry/support;
root, height, and infinite continuation still need global closure.

Final run table and clock will be added after actual jobs finish.

### Cold-search results

| Language and initialization | Pops | Checks | Deleted atoms | Locally proved atoms | Missing atoms | Closed core |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 21123/31123, raw | 32,768 | 263,881 | 57,472 | 1,352,765 | 1,520,801 | 0 |
| 21123/31123, shape supported + preferred | 32,768 | 37,257 | 842 | 1,518,578 | 2,478,551 | 0 |
| Mixed AB, raw | 32,768 | 290,880 | 67,386 | 1,437,003 | 1,853,909 | 0 |
| Mixed BA, raw | 32,768 | 287,575 | 66,347 | 1,629,573 | 1,722,519 | 0 |
| Mixed AB, restricted projected union | 536 | 13,939 | 3,514 | 33,853 | 666,728 | 0 |

Measured capped search seconds respectively 1,039.9, 291.372, 992.843,
1,009.96, and 486.46. These results do not give a clean win for local
coverability of the mixed geometry. The geometry remains admissible,
the full accepted closure remains absent, and the restricted projected
union can have a deceptively smaller demand count after much less
traversal. We do not compare that number as if the search budgets were
equal.

The exact checkpoint SHA-256s (before final neutral saturation) are in
`receipts/checkpoint-sha256.txt`. A final neutral saturation on
the 21123/31123 raw and mixed BA raw frontiers will be recorded below.

### Final neutral saturation

A further bounded fixed-wanted capture and independent audit on the
raw short21123 and mixed BA results gives:

| Language | Passing local blocks | Gained target atoms | New demanded atoms | Missing before → after | Core |
| --- | ---: | ---: | ---: | ---: | ---: |
| 21123/31123 raw | 31,923 / 31,923 | 434,651 | 0 | 1,520,801 → 1,086,150 | 0 |
| Mixed BA raw | 18,632 / 18,632 | 303,502 | 0 | 1,722,519 → 1,419,017 | 0 |

Each used three fixed-wanted capture shards for approximately 480
seconds each; the elapsed period includes subsequent independent
local replay. The mixed replay initially stopped because the old
blank-mask fixture had 42-state rather than 84-state dimensions;
after generating the exact empty mask from the checkpoint header,
all mixed local blocks passed. Neither graft is globally closed.
These stable grafts are preferable restart points to the mass
continuation that expanded the frontier in §1; retain both branches.

Actual run timing: 15:02:59–16:08:13 JST, about 65 minutes of
research and active computation/verification, excluding the later
archival and publication steps. The individual measured search
seconds are reported above and in the actual logs (parallel worker
times overlap; their sum is not the wall duration). No waiting to
inflate the research duration. No ledger, figure, or upstream change.

The scripts are the actual discovery variants, not a streamlined
public proof harness. In particular the cycle scripts expect the
corresponding per-language archived chart/candidate/geometry and
checkpoint names; compile the C++ sources with C++17, using the
`ordered/` and `pool-audit/` files provided. The independent
split replay source now generates the empty candidate mask of the
correct row count at runtime. The shape support script for S32 uses
the same radius-eight past paths and rooted early prefixes.
