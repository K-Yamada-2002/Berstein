# Merge side states only when the exact chart and all moves agree

The outward overlay has one state for each combination of a geometric
side and an outward suffix context. Different suffixes can present
the same actual successor problem. Partition sides by their exact
serialized coordinate and tail data. Refine the partition by every
labeled move: legality, all other edge fields, and the equivalence
class of the destination. Stop at stability.

Thus a quotient transition can be lifted using its same label from
**either** source side of a merged class, not simply from some chosen
representative. Each pair of side states therefore has the same chart,
ratio mesh, and normalized child-band rules as its quotient pair.
The independent auditor compares the headers and ordered labeled rows;
it does not rerun the partition-refinement algorithm.

| Input | Original sides | Quotient sides | Geometry pairs eliminated |
|---|---:|---:|---:|
| B20 (#56) | 134 | 102 | 7,552 |
| B19 | 130 | 100 | 6,900 |
| B9 | 88 | 64 | 3,648 |
| B8 | 82 | 62 | 2,880 |
| Add 3121212131 | 104 | 88 | 3,072 |
| Add 1213111312 | 132 | 92 | 8,960 |

## Two uses, with different mask operations

**Search starting below the old mask:** intersect the source bits
sharing each quotient row, then do a new fixed-point search. A
successful quotient mask lifts to a submask of the original seed.
It is still necessary to keep the required physical entry. The second
implementation verifies all 29,010 edges for B9 and 35,566 for the
3121212131 cut, checks every bit of the AND fold and checks that the
image of the entry demands survives. These are seed checks, not
closed covers.

**Transport already established rows:** if at least one source row
had an established cover, its quotient row inherits that cover when
the child mask is the OR of all the source children. The source
normalized endpoints are identical and enlarging the available child
bands cannot destroy a valid cover. On the B19 candidate the frozen
raw partition contains 4,677,241 rows requiring direct verification.
The quotient has 6,597,868 selected rows; 4,612,793 inherit a cover
from at least one portable source row, and 1,985,075 still need
direct checks. The separate auditor verifies all 44,164 labeled
transitions and every OR/partition bit. This is a **measured reduction
in the work required by an alternative independent replay**, not a
claim that the latter rows have passed or that the candidate interval
was verified through this route at the time of the census (see below for the later complete replay).

## Reproduce on your input

    python3 quotient-screen.py /path/to/candidate
    python3 make-quotient.py /path/to/candidate mask.bin demand.bin quot
    node independent-quotient.mjs candidate.dat quot/candidate.dat quot/source-map.json mask.bin quot/projected.bin demand.bin quot/demand.bin

To obtain the second partition, provide a source proof directory with
`candidate.dat`, `closed.bin`, and the existing Boolean
`affected.bin ≤ closed.bin`; the unaffected selected bits must
have a previous valid proof. Use the same quotient side mapping:

    python3 quotient-portability.py source_dir quotient_dir
    node independent-quotient-partition.mjs source_dir/candidate.dat quotient_dir/candidate.dat quotient_dir/source-map.json source_dir/closed.bin quotient_dir/stock-quotient.bin source_dir/affected.bin quotient_dir/affected-quotient.bin

Feed the quotient selected mask as children and the quotient affected
mask as parents to the independent stock checker. Neither the
reconstruction of the coordinate graph nor any all-position guard
has been weakened. The exact original chart still supplies the
physical entry and the Lagrange separator proof.

## Completed B19 cross-check

After the original, full proof landed in [#57](https://github.com/K-Yamada-2002/Berstein/pull/57),
we also replayed its quotient route. All **1,985,075** direct quotient
rows passed the same unmodified stock C++ verifier on the frozen
quotient mask. The **4,612,793** other selected quotient rows inherit a
validated source witness as above. The completed geometry prefixes
were counted against the frozen affected mask in disjoint ranges;
work in a geometry without a completed zero-failure receipt was not
credited. The shape/edge congruence was independently checked before
applying the partition.

This reproduces the B19 result with **57.6% fewer direct parent rows**
than the 4,677,241 direct rows in the unmodified original proof
pipeline. It measures proof workload, not a controlled wall-time
benchmark. The original #57 data and commands remain unchanged.
