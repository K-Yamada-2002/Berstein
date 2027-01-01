# Enriched return graph and literal prefix-free family at 4.1001

1 January 2027 JST. This separate result strengthens the companion
five-loop bound without changing the spectral interval ledger.

## Exact theorem

At (t=41001/10000), there is a compact Cantor set K such that

    dim_H K > 1/12
    t + (K-K) ⊂ S ⊂ L₃ ∩ M₃.

The certificate `many-returns-1_12.json.gz` contains initial outward
stems of lengths **166 and 157** and **7,413 paired first-return
words**. On both sides the loop lengths are 26 through 88.
The left loop cylinders are pairwise separated, and the
exact rational weights have total

    100001132 / 100000000 > 1.

Two independent exact checkers verify the literal words and all
required arithmetic. This improves the previous 1/11388 fixed-level
constructive lower bound by a factor of 949. It is **not**
a claim that the true dimension is close to 1/12, and it is not a
nondegenerate interval in either spectrum.
The physical cylinder scale remains very small.

An earlier control `many-returns-1_16.json.gz` uses 1,326 loops
with left lengths 22 through 102, right lengths 22 through 98,
and the shorter stems of length 153 and145. Its independent
strict dimension lower bound exceeds 1/16. Both values exceed
the previous five-loop bound of 1/34.

## Exact geometric proof (finite family, not a graph pressure assumption)

The stronger literal certificate has residual matrix

    H = [[-3708,6854],[-18146,6573]], det H = -100000000.

Every paired loop identity (C_{p_i}^T H C_{q_i}=±H) is
checked separately; the stems give this H from the original
height equation, exactly as in the companion short-fiber theorem.
Each outward stem begins with two binary digits, and the
five ordinary bans are unchanged:
131, 2132, 2312, 2313, 3132.
All loops return to the same initial suffix state. The literal
checker compresses the crossing seam checks into just four
distinct first/last-three interface pairs, which cover **all**
stem/loop and loop/loop combinations since the maximal ban length
is four. All cut interfaces admit immediate all-2 padding.

The noncentral 3 height bound remains exactly (139957/34155).
Both audits independently prove that the entire mixed entrance
rectangle, even with arbitrary independent tails in
(J=[5/19,19/24]), is above that ordinary bound by more than
0.00239 and lies below 4.52173. Thus every mixed independent
pair is a genuine strict marked maximum; the same finite-defect
approximation and all-2 padding argument yields membership in S,
as in the companion proof. Matched loop sequences have exact
height t because both arms grow unboundedly and the transformed
residual remains ±H.

For the dimension estimate, compute
(m_i=576/(19c_i+24d_i)^2) for each left Möbius loop; its
derivative on J is bounded below by m_i. The literal audit sorts
all 7,413 complete left loop intervals on J and proves their
minimum adjacent gap is the strictly positive rational

    11509861985 / 1811327442982558026821189704911637006972907685313604253524.

The independent matrix audit instead verifies the left words
are prefix-free in lexicographic order, with longest adjacent
common prefix length 75. The first-digit cylinder gap is positive,
so the full cylinders separate by the uniform lower derivative
bound on any common prefix. This is a distinct proof of separation.

For the weights (z_i) stored as positive integers divided by
100000000, both auditors check every exact strict inequality
(z_i^{12}(19c_i+24d_i)^2<576), and the sum exceeds one.
Thus (z_i<m_i^{1/12}), strictly. The stopping-cylinder
mass-distribution proof in the short-fiber package applies
unchanged to this finite branch family, with Bernoulli probabilities
(z_i/sum z_j) and a slightly higher exponent by continuity.
The fixed entrance stem is bi-Lipschitz on J. This proves
the strict lower bound >1/12 without relying on a numerical
spectral-radius approximation or unverified graph pressure.
For the earlier control the same arguments use exponent 1/16.

## Discovery: not merely independent searches for one loop

Start with the five literal loop paths, interleaving their two
outward digit words according to the deterministic residual-first
read policy from the previous rational-fiber theorem. The union is
a strongly connected core of 253 residual/suffix states. Each
state has unused legal outgoing digit choices. Reverse-expand
from **all** current core states, checking the inverse digit
transform and predecessor read decision. Forward-expand from
up to 300 unused departure choices (reproducibly shuffled),
bounded at 80,000 states per departure, and connect any path
meeting the reverse search back to the existing core. Every
new path has its two ends inside the current SCC and preserves
its reachability in both directions.

Six bounded enrichment passes, each with 2.5 million reverse
states, grow the core to 481, 822, 1175, 1690, 2489 and 3558
states. The final raw graph, exact finite matrix pressure receipt
and independent audited transitions are included as a **discovery
diagnostic**. They are not required by the theorem, which uses
only the finite extracted literal loops.

To extract a simple finite disjoint IFS, compress deterministic
chains between branching states, and search first returns to
each promising branch with A* using additive derivative costs.
Collect left-prefix-free paired returns, calculate the exact
weight of each loop by integer inequalities on its full left
Möbius matrix, and stop only after their sum exceeds one.
This recombines many internal branch paths rather than selecting
a single shortest return at each initial branch. At exponent 1/16
the initial branch succeeds with 1326 loops. At exponent 1/12
a branch reached by short prefixes succeeds with 7413 loops.
The exact weight test has no numerical rounding risk; the priority
order uses approximate logarithms only for discovery.
No exhaustion, pressure upper bound, or optimality is asserted.

## Replay

Both exact checks accept the compressed JSON directly:

    python3 -BS audit_many.py many-returns-1_12.json.gz | diff -u audit-many-1_12.json -
    python3 -BS audit_many_matrix.py many-returns-1_12.json.gz | diff -u audit-many-1_12-matrix.json -
    python3 -BS audit_many.py many-returns-1_16.json.gz | diff -u audit-many-1_16.json -
    python3 -BS audit_many_matrix.py many-returns-1_16.json.gz | diff -u audit-many-1_16-matrix.json -

Optional discovery reproduction using single-thread C++20 source:

    g++ -O3 -std=c++20 scc.cpp -o scc
    ./scc 41001 10000 6 2500000 80000 300
    python3 -BS return_extract.py core6.txt 1/12
    python3 -BS return_extract.py core6.txt 1/16

The source uses the included `scc-seed.txt`, `hulls.txt`,
and `multi-tiny.json`. The independent diagnostic graph
audit is

    python3 -BS audit_core.py multi-tiny.json core6.txt core6-pressure-1_12.json | diff -u audit-core6.json -

The literal proof replay needs only the corresponding compressed
certificate and its two exact audit scripts.
