# Recheck parent blocks of a deleted donor; prefer the demanded frontier
2026-12-25 JST. Base main 688bf3a709898625e204203ef38fb0f0be33118f.
Discovery improvements only: no new spectral interval and no impossibility
claim. All eight positive-control closed outputs were accepted from their
fixed rows by the unchanged original width verifier.

A local proof block owns one target band and records donor atom intervals.
The earlier algorithm invalidates the entire proof when a single donor
atom is removed. The new optional `HAZEL_REPAIR_INVALIDATION=30` tries
instead to reprove the affected target immediately in the new candidate
table. First remove old ownership, then use the unchanged exact local
geometry and recapture all dependencies. If a target fails, split its
height atoms and try each half under the same quota. Reinstall only those
parts that pass; the remainder stays pending. The budget affects search
only, not final acceptance. The rechecking is limited to directly affected
blocks and does not assert failure is a necessary obstruction.
This preserves many existing local proofs even when heuristic pruning
removes a donor.

A separate optional `HAZEL_DEMAND_TIER=1` uses the current transitive
demand mask after locally proved donors and before the static preferred
mask and broad candidate. Every currently demanded donor is allowed by
the candidate table; deletion removes it from the demand view before
recapture. The ordinary capture checks and independent verifier remain
unchanged. Since a donor already demanded needs no new obligation, this
can reduce graph expansion. It is not necessarily a speedup.

## Matched controls

The prior deterministic 1,000-pop seeds for Bud and Petal are regenerated.
Force deletion of one pending, unproved, nonroot donor that many live
blocks directly use (Bud 1669:30, 19 consumers; Petal 979:30, 15). This is
a controlled discovery perturbation, not a theorem about which atoms
must be removed. Same seed/candidate/root and original checker for all
four variants. Full required root is checked and forced atom absent from
each final table. 30-query recheck immediately preserves 410 Bud and
312 Petal target atoms (all 34 direct local reproofs succeed). After
garbage collection, baseline versus selective live local atoms are
18,558 vs 18,975 for Bud and 15,833 vs 16,175 for Petal.

| configuration | Bud closed atoms | Petal closed atoms |
|---|---:|---:|
| baseline | 89,891 | 62,559 |
| selective invalidation | 89,470 | 62,463 |
| demanded frontier | 76,821 | 54,750 |
| both | 77,033 | 54,975 |

The demand tier alone reduces the table size in these two controls by
14.5% and 12.5%; combining both is slightly larger than the demand tier
alone, so they are not universally complementary. Do not infer runtime
or full frontier closure from these controls. All target and donor
checks are exact. The source includes a forced-deletion diagnostic
which refuses a root, a locally proved atom or a donor without live
consumers. The path is only for matched testing. Actual failed atoms
are pending and unproved. Complete table and rooted interval semantics
remain independent obligations.

Reproduce from a checkout of the base (or successor retaining the
specified seed/original verifier), using C++17 and Python3:

    bash replay.sh /path/to/Berstein /fresh/control-directory

The canonical receipt compares counts/data digests and all original
verifier results, omitting wall-clock fields. The large unclosed
Y58 comparisons are experimental continuation data, not included here.
