# Sparse sub-bin experiments and selective cache closure

The independent closed uniform-table result is in the R13 round-34 main proof package. The extra sparse sub-bin experiments here are not used in that proof and are not an additional spectral interval. This folder records the actual structural diagnostics and candidate checks so that future extensions can avoid deleting a full atom for a failure confined to one ratio half.

## Uniform-table closure

The frozen-round selective rechecks continued from round 12 through round 34, reusing captured parent-labelled donor spans if all required donor atoms survived. A compacted cache keeps only the latest record per old parent row, preserving old whole-row records where no fine record has yet been produced. On round 13's fixed mask, the full old/new cache scan yielded byte-identical round-14 targets. Memory-mapped merge and selection separately reproduce the exact original round-14 merged capture and target bytes (receipt logs and hashes below). The proof algorithm and arithmetic were unchanged.

The cache is a discovery accelerator: each pass verifies against the previous frozen mask and outputs a narrowed candidate. The completed round-34 mask has 468,046,689 atoms and no remaining invalidated targets. The separate full independent replay in the main proof package verifies closure without dependency-cache assumptions.

## Concrete local obstruction

On frozen round 14, row 1697159 atom 33 has a failed leaf at states 36 and 9, orientation 0, S16 shape index boxes [0,1] on both arms, elementary ratio indices -13432:-13431, residual [36458428310359,36459248305629] in Q-scaled atom coordinates. Alternate move order and S16/S32 with total depth 12 fail; T128 and T256 interpolated checking cuts also fail. S64/depth12 was killed by memory, not a failed proof. At each of the eight concrete parameter corners an independent rational finite outer search retains a possible prefix pair at depth 20 for the residual midpoint. This is not an exact membership or non-gap theorem. The exact checker accepts all four shape subcells in the upper base-ratio half and rejects all four in the lower half; 4×4×4 subdivision gives 32/64 accepted, precisely the two upper ratio quarters independent of both shape coordinates.

## Actual deletion waves and matched controls

- Uniform round 22 deleted 4,353 atoms. Every deletion is linked by at least one previously selected proof capture to a round-21 removed donor atom (1,907 through fine parent-labelled captures, 2,446 through conservative whole-row captures). This is a dependence of recorded proofs, NOT proof of causal necessity or absence of alternate donors. There are 1,198 distinct linked donor atoms; maximum observed fan-out is 745 from 2230875:118.
- Deterministic sample (seed 1228) of 512 actual round-22 deletions: exact checks on two ratio halves against frozen round 21 yield 224 lower-only, 247 upper-only, 41 neither, 0 both. Thus 471/512 (91.99%) of uniformly deleted atoms have a surviving sufficient sub-bin proof.
- Of the top 50 linked round-21 donor seeds, against already narrowed round 21, 46 admit exactly one half (19 lower, 27 upper; 4 neither). Sparse F2 owner mapping splits those base rows and restores only the 46 proved half-atoms. The matched control uses the identical partition without additions. On 2,211 linked round-22 parent deletions, control accepts zero; added variant accepts 11 whole atoms, each capture consumes a restored half (six use 2230875:118 lower, five 2171624:61 upper). An independently implemented arithmetic verifier matches all 50 half classifications (including negatives) and accepts all 11 local whole-atom proofs.
- In the later actual round-27 wave, check all 857 removed atoms against already narrowed round 27: 322 lower-only, 363 upper-only, 172 neither, 0 both. Restore all 685 valid half-atoms (676 split rows). Full round-28 selected demand: 4,376 original rows and 327,458 atoms, both halves 654,916 half-atom obligations. Control split layout identical, no additions, 729 removed half-atoms (=435 one-half losses and 147 two-half losses); the affected whole-atom set equals precisely the original 582 deleted atoms. Added candidate removes 707 half-atoms (=435 one-half losses and 136 two-half losses), i.e. 22 rescued half-atoms / 11 whole atoms and zero regression. These newly added half-atoms still require future global closure in a sparse-product approach; checks were made against the frozen candidate, not the narrowed output.

The F2 ordinary donation intersects child masks for all possible child bins; conditioned donation checks each feasible child bin's projected union and intersects those guarantees. The sparse layout does not treat half-cell geometry at a single point as sufficient. split-trim.cpp translates owner IDs back into stable base-row and exact donor-half masks in captures (1 lower, 2 upper, 3 both); captures from different layouts must not be reused by raw owner ID. An unchanged old whole-bin proof can conservatively require both halves of every donor row it referenced. A retained half proof must preserve all exact half dependencies. The full global sparse-product closure is a separate unresolved experiment.

## Reproduction

Use the same R13 auxiliary chart, geometry and exact old frozen masks. Compile with C++20/OpenMP. lazy-base.cpp is the old exact trim kernel. Set HAZEL_GEOMETRY_MASK to aux/geometry and OMP_NUM_THREADS=1. Earlier frozen masks can be regenerated from the original candidate and exact round delta receipts. Example selected R28 pilot:

    ./ratio-halves aux/chart rows.round27 16 8 r27-deleted.targets > r27-seed-half.out
    python make-split-mask.py rows.round27 r27-seed-half.out - rows27-split-control --control
    python make-split-mask.py rows.round27 r27-seed-half.out - rows27-split-added
    mkdir r28-split-control-captures r28-split-captures
    ./split-trim aux/chart rows27-split-control 16 8 r28-selective.targets r28-split-control-captures >r28-split-control.out
    ./split-trim aux/chart rows27-split-added 16 8 r28-selective.targets r28-split-captures >r28-split-trim.out
    python make-split-mask.py rows.round27 r27-seed-half.out r28-split-trim.out rows28-split-candidate

Each replay uses the same frozen donors throughout. The output sparse-product masks are candidate tables, not independent closure proofs.

## Archived reproduction files

The source files, small receipts and frozen input subsets of this
exploration are supplied as the public experiment.tar.zst file in this
directory. Verify archive.sha256, then extract the archive in this
directory (zstd -dc experiment.tar.zst | tar -xf -).
The original source README and internal SHA256SUMS are included.
Use the exact pinned checkout and replay instructions therein.
