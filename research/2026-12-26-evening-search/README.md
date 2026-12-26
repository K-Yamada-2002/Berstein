# 26 December evening research: shape-dependent covering, union languages, recurrent searches

Exploratory summary. The certified connected component's exact left
reach remains B* = 4.3118015905031683182196874739754... and its right
endpoint is the exact alpha. No new included interval or unrestricted
gap has been established in this run.

The independently checked theory and portable method results are
separately integrated on main:
- [#143](https://github.com/K-Yamada-2002/Berstein/pull/143) genuine gap
  endpoint fibers, zero entropy and uniform pressure bounds.
- [#144](https://github.com/K-Yamada-2002/Berstein/pull/144) full 4.1
  fiber reconstruction / sharp two-sided dimension variation, exact
  recurrent-gap criterion and three independent periodic witnesses.
- [#145](https://github.com/K-Yamada-2002/Berstein/pull/145) short-window
  pressure and paired-fiber counts near 4.1 using the external Naud
  theorem on the independently checked synchronous graph.
- [#146](https://github.com/K-Yamada-2002/Berstein/pull/146) short safe
  languages, strict union envelopes, guard and local-candidate checks,
  source-specific state split and shape-dependent row method.
- [#147](https://github.com/K-Yamada-2002/Berstein/pull/147) symmetric
  length-eleven envelope of the short Hazel languages, 62 conditional
  root atoms. Exact independent audit complete; numerical root still
  unclosed.

These proofs are not evidence of a larger Lean-verified range.
The main index now links the separate unmerged Lean draft's completed
ranked Hazel and distinguishes the unfinished Astra replay.

## Independent island and gap searches

See [local islands](island/README.md) and [recurrent gap searches](global-gap/EXPERIMENTS.md)
for the independent pathways. The same physical entry on a wider
19-ban union background reduced missing donor atoms 88,919 to 83,479
in matched 4,096-pop midpoint-pruned runs; a fixed-W capture reduced it
to 81,421 but no closed core. Source cloning recovered 749 conditional
local checks corresponding to 58 earlier abstract atoms, not a root
closure. Three fresh global necessary-ban searches independently
certified a nearby periodic L∩M value each, with no global gap.

## OR alternatives and root-specific shape support

In the symmetric short21123 and mixed BA checkpoints, retain alternative
local sufficient blocks instead of discarding all except one proof per
target. All 71,525 and 55,740 small-block recaptures independently
replayed, as did the additional layer-targeted blocks. The first
erosion stage retained 823,060 / 750,965 target atoms instead of
375,892 / 362,766, but the full OR fixed point is still empty.
The alternatives contributed real local proof information without a
closed root proof.

The exact fine shape graph (8,192 and 65,536 subdivisions) was built
by forward reachability of literal rooted denominator shapes and
verified by independent Fraction image-containment tests. The trimmed
S16 search on the same 512 missing rows captured 1,671 atoms versus
1,395 untrimmed, with no new donor demand. The independently executed
uniform S128 checker accepted 483 of 486 blocks, covering 1,658 atoms;
all 405 untrimmed blocks (1,395 atoms) were accepted. The three
remaining blocks are *not* counted as verified: an S256 replay was
terminated by resource pressure.

## Shape-product experiments

All conditional blocks in the following frozen runs were independently
checked using only their recorded virtual donor runs and an independent
exact child-shape intersection. Missing is in the virtual grid; a
larger product representation may produce many more obligations even
when projected base rows are fewer. No row failure is a global gap.

| short21123 test | pops | locally proved | missing | closed core |
| --- | ---: | ---: | ---: | --- |
| G=1 control | 65536 | 3815073 | 3433560 | 0 |
| G=2 both axes | 65536 | 4549756 | 6285490 | 0 |
| G=4 both axes | 65536 | 5365646 | 11783595 | 0 |
| G=8 both axes | 65536 | 5311074 | 15038120 | 0 |
| G=4, refine top 512 G=1 deleted rows | 65536 | 3571264 | 3291461 | 0 |
| G=4, refine top 2048 | 65536 | 3579706 | 3462864 | 0 |
| G=4, refine top 8192 | 65536 | 2864981 | 3461867 | 0 |
| G=4, wide axis only | 65536 | 4463163 | 5887218 | 0 |
| G=4, narrow axis only | 65536 | 4687247 | 7140669 | 0 |

The fixed top-512-row partition slightly reduces total demand relative
to the control. Uniform refinement reduces local deletions but increases
the dependency state space markedly. Tiered proof/demand/raw donors and
fixed-W comparison runs are also preserved in the receipts. These
measure a representation tradeoff, not a convergence claim. Exact
physical-shape-key checks for both charts, the root support invariant
and the portable frozen fixture are in #146.

## Exact midpoint-pruned large rooted trials

A lazy outer sample before local proof exploits necessary obstructions
at a fixed uniform row parameter; it prunes only the proposed table.
The midpoint+corner version is an exploratory search refinement.

| language / actual root | shape grid / method | pops | locally proved | missing | core |
| --- | --- | ---: | ---: | ---: | --- |
| old 4.30, 1121122/12112111 atom64 | G1 midpoint | 65536 | 490316 | 622060 | 0 |
| strict U9 same physical atom | G1 midpoint | 65536 | 356498 | 491364 | 0 |
| old 4.30 | G4 wide-only midpoint | 65536 | 468314 | 905439 | 0 |
| U9 | G4 wide-only midpoint | 65536 | 563748 | 1054595 | 0 |
| high union 1122121/1211122 atom64 | G1 9 samples | 65536 | 456013 | 646967 | 0 |
| symmetric Hazel L11, same literal pair/atom64 (slightly different hull) | G1 9 samples | 65536 | 409964 | 669131 | 0 |
| high union same pair atom63 | G4 wide-only tiered midpoint | 7840 | 97838 | 246413 | 0 |

On U9 G1, both fixed-W shards captured 8,026 disjoint blocks and were
independently accepted, recovering 73,021 atoms, zero new demand,
missing 491,364 to 418,343. The OR/sparse core is still empty.
Thus a favorable local demand reduction does not yet establish any
self-sustaining proof. The matched old/new 65,536-pop run gives a
smaller deficit for the U9 union, not an interval. On larger shape
products the gains do not offset expanded dependencies.

Sources including sparse capture and neutral grafting, exact audit
terminal receipts, fixed checkpoint digests, and component log
summaries are included. Large binary checkpoints and full per-block
audit logs are preserved separately for restart; use the same pinned
chart and shape grid, physical root, axis mode, and partition. A final
claim requires independent exact acceptance, complete donor closure,
root binding and infinite-tail/noncentral proofs.

Final R11 G1 fixed-W saturation: 5,609/5,609 independent local
blocks accepted, 47,185 new target atoms with zero new demand;
missing 669,131 to 621,946, still empty core. Both shards were
actually run for 240 seconds. This and the high-union attempts
confirm that a modest improvement to a safe background is not by
itself enough to force a closed cover.

Independent exact depth-three diagnostic sampled 512 deleted uniform
atoms in each of the two high-language cold runs. Necessary sample
holes were confirmed in 382/512 (R11) and 381/512 (higher CP union);
the midpoint alone explained 367 and 358 respectively. The other
130/131 were unresolved by these finite samples, not certified
feasible. This is evidence of local chart obstructions only. It neither
excludes the actual physical roots nor shows an unrestricted gap.
