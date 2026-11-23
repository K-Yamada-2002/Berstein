# Right component of 4.52 and two neighbouring maximal gaps

## Verified results

Let `P = 311131312131`, `pL = 121213321312131`, and
`pR = 131212331312131`. With both tails read outward, define

```text
α = 3 + [0; pL, overline(P)] + [0; pR, overline(P)]
  = 4.5207942258920013776969847505…
```

Then **[4.52, α] ⊂ L ∩ M**, and **α is the exact right endpoint** of
the common nondegenerate component containing 4.52. The earlier
maximal gap below is immediately on its right. These results neither
determine the component's left endpoint nor solve the full Berstein
conjecture.

The finite advances preceding the infinite step are cumulative and
rigorously rounded **inward**:

| Certificate | Connected endpoint reached from 4.52 |
| --- | ---: |
| Two-word tail table attachment | 4.52074150999311 |
| Length-four bridge (nine concrete bands) | 4.52074679392250 |
| Length-four table with fixed exceptions (36 band groups) | 4.52079422585702 |
| Same table, finite seed extension (57 band groups) | 4.5207942258920013776966 |
| Periodic-insertion annuli, for every positive number of periods | α (exact) |

The following intervals are maximal components of the complement of **both**
spectra. The decimals locate the endpoints; the exact definitions are the
marked Perron heights of the finite-prefix, periodic-tail pairs emitted by the
respective checkers (both tails are read outward).

| Checker | Left endpoint, approximately | Right endpoint, approximately |
| --- | ---: | ---: |
| `earlier-maximal-gap.mjs` | 4.520794225892001377696984 | 4.520794225970451307456617 |
| `maximal-gap.mjs` | 4.520794233099151214041974 | 4.520794331854238755924387 |

All four gap endpoints belong to Q(√49321). The earlier-gap checker
and the annulus checker identify α by exact equality of their infinite
continued-fraction words (a cyclic rotation of the period after extending
each prefix), not by matching decimals.
This is an upper-end research record outside the registry's [4.1, 4.52]
target. The target registry and its overview figure remain unchanged. The
[separate right-side figure](../../docs/right-end.svg) shows the proved interval
and both gaps on three linear scales; gray means not classified here.

## Proof structure

**Positive bands.** The pinned upstream two-word proof furnishes the base
interval from 4.52 and the closed family for the first attachment. Check the
archived donor rows and bounds on the newly instantiated roots; an initially
detached donor is separately checked, not used to infer a gap. Each of the nine
length-four bands then inherits the old ancestor's noncentral bound and extends
the connected interval by a strict rationally certified overlap. The final two chains
(36 groups and an additional 57 groups) use the same already audited length-four closed family, but allow
forbidden occurrences wholly inside a finite fixed physical prefix. Appending
a tail is legal exactly when it avoids new forbidden windows, including those
crossing the seam. Since the forbidden words have length five, the last four
digits determine all such boundary tests. For each concrete root, check
continuant shape, exact state and derivative-ratio bin, adopted bands,
physical interval, off-centre near/far bounds and strict overlaps. The
already-certified successor closure and infinite descent realize every
interior value of the resulting closed bands; the centre is the Markov
maximum. For any interval in M, equality of the interiors of L and M and
closedness of L give the same closed interval in L (Matheus–Moreira,
*Comment. Math. Helv.* 95 (2020), Cor. 1.5). This also shows the
nondegenerate connected components containing 4.52 agree.

**Periodic annuli.** The first 45 groups of the additional chain scale
toward α when the same 12-digit outward period is inserted on both sides.
Writing the period map's dominant eigenvalue as λ and ρ = λ⁻², normalize
all deviations from α by ρⁿ when inserting n periods. The exact
fractional-linear formulas reduce the uniform inequalities to rational
interval bounds on `u = ρⁿ ∈ [0, ρ]`: keep the continuant shapes and
derivative-ratio bins, check every neighbouring band overlap within a
scale, and check the last band against the first of the next scale. The
grammar reads four suffix digits and the inserted period has even
length, so the insertion preserves the relevant state and parity.
The finite seed chain overlaps the first annulus strictly.

For all noncentral positions, check fixed-core and near-tail windows
for one through five repeats. At five repeats the 60-digit insertion
already contains all 12 interior phases of radius-20 windows, and
longer insertions cannot put both junctions of one insert in the same
such window. The resulting finite window types, including the outer
seams, bound every larger n; the verifier additionally checks the
template inclusion for six and seven. The remaining far positions
have the same radius-7 comparison as the finite chain. The uniform
noncentral upper bound is below every interval used. Thus the
overlapping annuli reach α from below, and closedness includes α.
The first gap on the other side proves it is the exact component
endpoint.


**Global gaps.** For a value below 5 only digits 1–4 can occur; pass to a
shift-limit attaining the Markov value at the centre. Exact finite prefix
enclosures reject a root if its central band misses the test window or a
noncentral lower bound exceeds its permitted maximum. Each of the 24
additional forbidden blocks used by the extremum check has a local height
lower bound above the window; its exclusion is certified separately. On
remaining roots the live finite suffix transitions select genuine
parity-extremal tails and certify the ordering of the competing extrema.
Thus the open interval between the selected bordering extrema has no Markov
value, without a restriction to the positive-witness tail languages.
The attaining two-sided sequences pass a finite noncentral check covering
all preperiod positions and all periodic phases. Equal-period phase-compatible
tails can be joined in periodic approximants; once the join lies far into
the periods, every bounded seam window is an existing periodic phase. The
marked maxima converge to the exact endpoints, so both belong to L
(and M), making each empty open interval maximal. `outer.mjs` separately
replays two narrow rational exclusion windows; these are not substitutes
for endpoint realization.

## Reproduce from this private repository

With Node.js, Python 3, Bash, `sha256sum`, and the pinned submodule present:

```sh
git submodule update --init upstream
bash research/2026-11-23-right-of-452/verify.sh
```

This regenerates the existing length-four DAT and metadata from
[the archived generator](../2026-11-22-length4/prepare.cjs), unpacks its
archived Boolean mask, and checks their SHA-256 values. The older input,
metadata, roots and bitmap are fixed to upstream commit
`3d149dc34f94e67fee0bd2a9a51642a9ba8fd537` and hash-checked too.
The quick replay verifies root arithmetic, periodic annuli, and global gaps, **not** dense
successor closure again. To audit that dependency from scratch run
`bash research/2026-11-22-length4/verify.sh` and the pinned upstream
`sage -python -B Markov_interior/old/verify.py --independent` from the
submodule. No Sage is needed for the quick replay. No changes to the upstream
proof or its bitmap are made.
