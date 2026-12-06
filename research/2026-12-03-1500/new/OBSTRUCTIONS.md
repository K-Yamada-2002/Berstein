# W13 reached obstructions and a targeted change of coordinates

Exploratory work only. The pinned #46 connected inside reach remains β
approximately 4.3736767880593456. None of these rows imply a classical
gap or a limit of the published proof method.

## Two specific shape-chart obstructions

The first late lost cells in reconstructed ordinary and reflected scopes
were (g2297, ratio bin −111, type 17) and (g2139, bin −16, types 26/27).
The reflected loss is not just the parity-symmetric clipping: both rows
of g2139 fail once on the unsymmetrized seed as well. The fixed points
below were checked independently by Fraction arithmetic, even giving
each move the union of admitted destination atoms across all possibly
hit bins. Denominator here is 2^48.

| chart | ratio numerator | normalized height numerator | legal-word outer DFS nodes |
|---|---:|---:|---:|
| g2139, −16, 26 | 205039268450189 | 234349433269494 | 18 |
| g2297, −111, 17 | 31247892098923 | 158198427987581 | 16 |

Both points use lower endpoints of both original shape boxes. The DFS
searches all legal residual extensions of the actual suffix states,
not candidate moves from the verification table, with invariant
residual hull [1/4,4/5]. Both queues exhaust exactly. Narrower greedy
extremal hulls give the same answer in 7 and 4 nodes, respectively.
The source parameters are synthetic points admitted by the old chart
boxes; do not assert that those shapes are realized by legal prefixes
at the target height on the actual 4.52 component. Adding more moves
cannot solve these particular synthetic points in the same language
without changing which parameters the proof requires.

For g2139, shape/ratio bisection removed several failed subboxes but
left sixteen of thirty-two at level six. Regenerating the longer
depth-5 move menu keeps the old mask identical; locally it still fails
both atoms, including under the more expensive exact Bernstein overlap
comparison. More than one failure mechanism can exist elsewhere.

## Recompute real W13 shapes and endpoints, or keep coordinates and lift shapes only

The old 80-state suffix product copies the base language's shape boxes
and extrema, even when W13 changes the continuation. A direct complete
seven-word generator gives another 80-state table. It changes one or
both endpoint enclosures in 20 states. An independent audit checked
34,326 transitions, 50,063 pair descriptions and exact physical grafts
near the overlap and guard floor. Seed reuse was heuristic, and allowed
all atoms in geometry pairs whose endpoint enclosures changed. That
table is not the same coordinate system and cannot reuse old scopes.

The hybrid an easier matched test: intersect the exact invariant
short-history shape boxes for the original split graph with the direct
seven-word chart's invariant shape boxes. Preserve tail anchors,
endpoint values, ratio grid, atomic bands and bitmap indices; recompute
the variable derivative factors on the smaller shape boxes. Outward
dyadic endpoint rounding can slightly break literal invariance on the
*dyadic halo*. The construction independently checks invariance on
the exact rational shape boxes, including all 28,860 legal transitions,
then checks the exact initial shapes of the original six physical graft
pairs. The dyadic rectangles are only arithmetic enclosures. 42 state
boxes and 14,151 derivative enclosures shrink. The two synthetic points
above are outside the new exact shapes. Both coarse rows still fail
under the hybrid: removing a known counterexample is not enough to
prove universal coverage. On 66 observed late-failure probes in the
same frozen mask, the hybrid recovered four previously rejected atoms
with no newly rejected atom in this sample.

## Partition the diagnostic height atoms

Split five selected cuts in the common chart: 0.548, 0.560, 0.828,
0.835 and 0.851, rounded once to dyadic cuts. This changes 32 atoms
per chart cell into 37; all child atoms inherit the old mask bits.
The three original whole atoms above failed, while four of their
eight finer pieces pass the exact one-step check on the hybrid
shapes. Specifically g2139 passes new types 28 and 32; g2297 passes
new types 17 and 18. The other four remain rejected. These successes
are not recursively closed.

The no-loss 185,000-cell reflected checkpoint was lifted to the finer
partition for continuation. An old verified parent band covers each
sub-band contained in it, and the old trace remains sufficient when all
subatoms of every child band are included in its support. Shape
restriction and narrowed derivative enclosures cannot invalidate a
valid old edge. Migration adopts that entire set of child subatoms as
a conservative support for each new done atom. It checks dimensions,
bitmaps, sorting and the absence of prior failures and does not skip
the final mandatory independent audit of any positive scope. The
source had 2,126,855 checked atoms; the migration expands them to
2,456,803 old-derived done subatoms, not new checks. Atoms checked
after migration must be counted separately.

## Small reproducible controls

- Use bad2139/actual-chart.py with COARSE_HULL=1 and the parameters in
  the table for the grammar obstruction. The standalone lookup uses
  exact suffix labels and the pinned W13 metadata. Use independent
  chart-point projection to check the original finite move menu.
- To restore the hybrid input, generate the old six-word and direct
  seven-word shape metadata with generate-exact.py and the same
  memory 2, depth 4, spine 10, ratio width 140, pitch 51/50,
  shape-steps 10 and grid 32 as the original. Convert with lift-shape.py.
- reband.py and migrate.cpp build an exploratory target from the frozen
  W13 seed and a standard no-loss checkpoint. Retain the original input
  hash and demand; do not try to resume a clipped checkpoint with
  different arithmetic coordinates.
- The thin no-loss replay reproduces projected checkpoints on two
  +1,500-visit controls but stops immediately at a failed row. It
  is not usable for the latest W13 states, which have losses.

No public or main changes. Earlier computed controls and current
numerical state remain separate from Lean formalization.
