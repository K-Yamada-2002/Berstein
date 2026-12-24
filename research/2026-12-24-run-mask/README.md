# Run-compressed discovery masks and partial dependency rewiring

24 December 2026 JST, base main 5aaf16351a3c661e103a6278c2b1597583d5cc92.
These changes affect the **discovery machinery only**. Independent
fixed-table verification, root coverage, guard and the infinite
continued-fraction argument remain required. No new spectrum interval
is claimed.

## Changes

1. The old repair engine stores wanted, locally proved and reachable
   height atoms in dense bitmaps. Store each finite set as sorted disjoint
   half-open integer runs instead. For a 53-state, 419-width-bin chart
   with D=3328, there are 2,353,942 rows; a dense mask needs
   2,353,942 × ceil(3328/64) × 8 = 979,239,872 bytes before other state.
   Run storage avoids this dependence on D for bands with few endpoints.
   Operations are exact union, difference, intersection, subset, overlap
   and missing-count, not approximate compression. 150,000 randomized
   operations on six mesh sizes compare to independent boolean arrays.
2. A failed whole-block rewire to already proved donors no longer
   discards all possible improvement: split its targets and recheck
   subbands independently. Retry the hard residual against the proved
   plus frozen preferred mask (no unrelated broad candidate donors).
   A failed alternative retains the original dependencies. When
   replacing, preserve the exact owned target set and recapture each
   proof; donor-volume comparisons refer to normalized runs.
3. Whole-owner garbage collection used to request every target atom
   once any was demanded. Instead, keep the actual root/dependency
   reachable target subset in each block, with its original donor list.
   Any subset of a captured band is covered by the same donor set.
   Then optionally recapture trimmed subtargets while preferring
   proved/old wanted donor runs, accepting only a smaller capture whose
   missing volume is not greater. This is discovery; no untested proof
   is treated as a closing certificate.
4. For refined meshes, scale checkpoint target and donor interval
   endpoints by the exact positive integer factor; preserve all row
   IDs and graph structure. A separate streaming audit walks every
   field and verifies the transformed bytes. Range-form deletion
   input avoids materializing each removed subatom. Optional deeper
   local fallback on failed terminal atoms still requires final
   verification at that maximum total depth.

## Matched, independently verified controls

Use the same deterministic 1,000-row-pop seed checkpoint for each
configuration. Dense partial and sparse partial give byte-identical
tables and independent acceptance receipts for both controls.
Enabling actual-target trimming changes the discovery path and yields:

| Existing verified control | No trim final atoms | Trim final atoms |
|---|---:|---:|
| Bud | 86,599 | 86,526 |
| Petal | 57,162 | 57,044 |

In Bud, a local trimmed recapture reduces donor volume 9,837→6,717
across 88 successes; Petal 13,748→8,636 across 101 successes. All six
tables were replayed by the pre-existing independent fixed verifier
with zero failures and the original full roots. These are not timing
claims or guarantees of smaller tables for arbitrary charts.

An additional focused Bud control uses a 16-fold height-grid refinement
of the same 1,000-block checkpoint and asks for a single subatom of the
old root. Every one of 1,707 target runs and 37,282 donor runs is
independently verified to be the exact scaled counterpart. The new
search engine produces a table of 1,339,723 fine atoms, which the
unchanged independent verifier accepts, including the exact chosen
root. This is a control of transport and search, not a new interval.

Reproduce all seven fixed tables, root checks, independent receipts and
the randomized mask test:

    bash replay.sh /path/to/Berstein /fresh/work

The original fixed verifier is not patched by this package.
