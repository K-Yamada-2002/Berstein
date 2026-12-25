# Demand-neutral import of conditional local captures
2026-12-25 JST, main baseline 688bf3a709898625e204203ef38fb0f0be33118f.
**Verified conditional local proof imports only, not an interval or
closed actual table.**

The 77-state source-specific restriction chart was formed from Y58.
A conservative old captured proof transfer maps each donor to all
possible reachable destination clones (at most 8 positive digits plus
terminal zero restriction, both orientations). An unrestricted transfer
produced a very large exploratory dependency graph: >129 million
donor runs after 100,000 blocks; it was stopped. Limiting the expanded
donor count of each block to min(512, 4×old runs + 32) yielded a finite
unclosed pool of 1,385,485 block captures, 34,060,145 locally supported
atoms, but 98,439,102 demanded atoms and 961,756 pending rows. The very
large difference does not warrant importing that entire pool into an
actual root search. These are exploratory counts and not verification of
all pool blocks.

Instead, import only target atoms already wanted and not yet locally
proved in the active fresh root search. For each proposed block, measure
the number of additional donor atoms not in the current wanted mask.
First take blocks with zero new demands, then allow at most half as
many new demands as the target gain. Trim the target to demanded
unproved atoms, leave the donor list intact, and refuse any deleted
target/donor. Retain all previous live blocks; ownership remains
disjoint. This is independent of the original geometric acceptance
conditions, and only a discovery schedule.

On the captured 8,197-block fresh root snapshot (93411:87), it imported
616 blocks covering 4,951 previously missing target atoms while adding
369 distinct new demanded atoms. Net unmet obligations decreased by
4,582. All 616 exact local captures independently passed the original
fixed verifier when given **only their own recorded donor runs** and
their target bands. The 1,455-row projection stores the initial wanted
and proved masks on every affected row; an independent bit-mask audit
reconstructs every target gain, every new demand and the per-block cost
bound. The full old pool and fresh exploratory inputs are not needed
for this exact local proof replay. They do not form a globally closed
table. The reported total old graph counts are experimental context,
not assumptions of the compact proof.

The original unclosed seed and pool were generated from authorized
prior research checkpoints; the discovery source and exact snapshot
hashes are retained separately. The compact imports.bin SHA256
225fae7d54e15e9f4079069257830fb7b1c7907e215ffeaca204b3b3de162cd5.
All conditional local acceptance and dependency arithmetic is
reproducible without treating the pool as a valid proof.

    bash replay.sh /path/to/Berstein /fresh/work-directory

Requires the rooted-partial-clones package, Python 3.10+, C++17 and xz.
