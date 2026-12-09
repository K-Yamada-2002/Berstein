# Which stationary restrictions are too thin even without a Hall test?

The independent Hall computation checked 83,927 directed SCC–family
pairs from 71 screened short forbidden languages. The previous
conclusion was failure of the sufficient thickness-product criterion
on this family. For some members we can say more.

For each directed edge i —d→ j, let I_j be a directed rational
outer enclosure for all admissible tails beginning at j. The upper
bound for the square root of the absolute derivative of
x ↦ 1/(d+x) on I_j is 1/(d+min I_j). Use those positive weights in
the graph adjacency matrix A, rounding upward. If an exact
directed calculation proves A^k 1 < 1 componentwise, then the
sum of the upper contraction weights of all length-k paths from
each state is <1 at exponent 1/2. By continuity, it is <1 at
some s<1/2. Bounded distortion of continued fraction maps and
first passage to cylinder length at most r give an O(r^-s)
covering-number bound (the finitely many allowed k-digit blocks
give a uniform positive ratio from parent length to child length).
The rooted tail set therefore has upper box dimension <1/2.
A finite starting prefix does not change this conclusion.

The single-digit derivative test succeeds for **55,135** of the 83,927 graph–family
pairs. For 49,398 it suffices to take I_j = [1/4,4/5] for every
j; the sharper state-specific enclosures add 5,737. An independent
BigInt implementation uses a different integer scale and verifies
all 55,135 positive witnesses against the exhaustive Hall graph lists
and checks the invariance of the enclosures. It does not claim the
other 28,792 are of large dimension. For *any pair* of systems
both in this 55,135-member certified subset, their two-tail sum has
upper box dimension strictly below 1 and cannot contain an interval.
This is a genuine absence-of-interior result for those restricted
pairs, not a classical gap or a statement about the larger families.

Using the exact continuant matrix of a block avoids taking incompatible
worst cases at successive digits: if its bottom row is (c,d), the
weight is bounded above by 1/(c min I_j + d). The two-, three- and
four-digit tests add 8,771, 2,131 and 1,509 independently checked
cases respectively. In total, **67,546** pairs are certified to have
rooted upper box dimension strictly below 1/2.

Conversely, taking 1/(c max I_j+d) as a *lower* weight and verifying
that the corresponding matrix power has every row sum >1 gives
dimension strictly above 1/2, via an s>1/2 Perron measure and cylinder
separation. This succeeds for **7,737** disjoint cases despite their
thickness <1. **8,644** remain undecided by these tests. Neither the
positive dimension bound nor failure of the upper test proves an
interval.

There is also a stronger asymmetric exclusion. The complete ternary
continued-fraction Cantor set has upper box dimension <3/4 by the
same proof: the exact three-digit upper-weight sum at s=3/4 is
at most 0.988177479177 (independent integer-square-root replay).
An exact s=1/4 upper bound passes on **11,555** of the screened
graph–family pairs. None of those can produce an interval even
when the other arm is the entire ternary Cantor set. They are
included among the 67,546 cases above. No conclusion is drawn
from the quarter-dimension test failing on other graphs.

After running the Hall workflow, from its output directory:

    mkdir -p half-certs
    python3 PATH/src/half-dimension-upper.py combined > half-dimension.jsonl
    node PATH/src/audit-half-dimension.mjs half-certs/*.json > half-dimension.audit.jsonl
    mkdir -p block-half-certs lower-half-certs
    python3 PATH/src/block-half-upper.py > block-half.jsonl
    node PATH/src/audit-block-half.mjs block-half-certs/*.json > block-half.audit.jsonl
    python3 PATH/src/block-half-lower.py > lower-half.jsonl
    node PATH/src/audit-half-lower.mjs lower-half-certs/*.json > lower-half.audit.jsonl
    mkdir -p quarter-certs
    python3 PATH/src/quarter-upper.py > quarter-upper.jsonl
    node PATH/src/audit-quarter-upper.mjs quarter-certs/*.json > quarter-upper.audit.jsonl

The aggregate rows are in `receipts/half-dimension*.jsonl`.
The finite weights are upper bounds; these are not numerical
eigenvalue approximations.

# Memory control

The packed-witness change stores strictly positive child-ID deltas
(after the first absolute ID) as unsigned variable-length bytes.
It preserves the checkpoint format, expands the same IDs on inspection
or audit, and leaves the stock rule verifier unchanged. The optional
paged reverse index avoids reallocating a single large index vector
as the graph grows. The matched 4.2 checkpoint fork from 140,000 to
144,000 cells produced **byte-identical compressed checkpoint and
output masks** with the old layout, packed witnesses alone, and the
paged reverse index added. In that particular control peak child RSS
was 94,128 / 76,608 / 77,116 KiB respectively. This small exact control
does not guarantee equal timing or memory gains on every large run.
