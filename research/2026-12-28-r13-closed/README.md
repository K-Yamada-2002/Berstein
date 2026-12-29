# R13 auxiliary-hull table, round 34

The 13 reversal-invariant forbidden words are in language.json. This table uses W=419 width-ratio bins, D=208 normalized height atoms, T=64 elementary ratio subdivisions, Q=2^40, 46 ordinary states and 10 terminal restrictions. It retains 468,046,689 atoms across 2,627,968 rows. The candidate became stable in round 34: 17 final affected rows, 935 selected atoms, no removals; a conservative dependency scan then reported zero affected rows and zero unseen rows. The independent full local-cover replay against the frozen final mask is the certificate, not the discovery cache. All 14 contiguous batches accepted exactly 2,627,968 rows and 468,046,689 retained atoms, with zero bad atoms and zero singleton fallback queries; sum of reported kernel wall times 547.764 seconds. See independent-summary.json and the complete range logs.

The seven root entries in roots.json have exact rational inward physical endpoints and overlap consecutively. The last lower endpoint is

6387484662967454785632635825902981316068795293015801404785 / 1481441004934879503872427113905335924932839901360150318556.

The inward 18-decimal-place union is [4.311669949522041799, 4.311815649256002567], with the upper endpoint overlapping the already verified component. The raw 13-ban background height upper bound is 1303121611172689818277341 / 302231454903657293676544 (about 4.311667730243656). No assertion is made that either the background cap or the chain lower endpoint is the true component endpoint. This is an independently checked computer-assisted proof; Lean formalization of this table is not claimed.

## Exact replay

Run from this directory. The frozen mask is a single zstd stream split into 19 ordered pieces.

    cat mask-parts/rows.round34.zst.part-{00..18} > rows.round34.zst
    echo 'c933fe267178304b8153b7d993528af666cfa51e665986c115a6b0f322d65b55  rows.round34.zst' | sha256sum -c -
    zstd -dc rows.round34.zst > rows.round34
    echo '3a2dcb1528e362fafa0f4057c33f26e8331d7a9bbaa1a7d35e214bb5d0e0fb15  rows.round34' | sha256sum -c -
    python3 audit-table-roots.py rows.round34
    python3 audit-geometry.py
    python3 audit-greedy.py
    PYTHONPATH=. python3 audit-band.py data/aligned
    g++ -O3 -std=c++20 -fopenmp independent-range.cpp -o independent-range
    export HAZEL_GEOMETRY_MASK="$PWD/data/aux/geometry" OMP_NUM_THREADS=4
    mkdir -p independent-replay
    for ((a=0;a<2627968;a+=200000)); do
      b=$((a+200000)); ((b>2627968)) && b=2627968
      FULL_START=$a FULL_END=$b ./independent-range data/aux/chart rows.round34 16 8 1 0 2627968 > independent-replay/$a-$b.out 2> independent-replay/$a-$b.log || exit 1
    done

The interval of row indices for each invocation is [FULL_START,FULL_END), and the range-only wrapper does not change the local arithmetic checker. A successful full replay requires all rows (including all terminal restriction states and both orientations), with exact final atom count and zero bad atoms; no row is omitted using the earlier inherited-safe heuristic. The checker uses S16 parameter shape mesh, adaptive splitting of both shape coordinates and the full ratio cell, at most eight total positive digits per local move, and both ordinary and conditioned donor projection tests. The latter intersects guaranteed parent-space unions for every feasible child width-ratio bin. No floating arithmetic is used in accepted cover comparisons.

## Why auxiliary hull closure implies an actual interval

For each new state i, map it to the old Hazel state phi(i) from data/aux/map.json. The old hull endpoints are exact extrema of the old language, independently enclosed and checked in audit-geometry.py. That audit proves transition equivalence to a full literal old suffix automaton, checks all 34 ordinary and 8 partial old states, exact shape preservation, and verifies all 135 positive edges and 30 zero restrictions of the new chart map to the old graph. The new language is a restriction of the old language. Its actual hull need not attain the old auxiliary endpoints. The old positive digit cylinders are nested in old parent cylinders; retaining only legal new transitions preserves nesting. One old-but-now-prohibited digit must remain in the geometry mask so the checker does not incorrectly normalize another digit branch to an old extreme; it is never traversed as a legal transition. The old exact extremal identity for each ordinary edge follows from the old digit-first greedy characterization: an active digit is an old extreme only if it is the first or last permitted old digit, and the remaining extremum is the child extremum with parity reversed. The verifier sets endpoint-normalizing at_min/at_max flags using the old geometry first/last digits but skips all missing new edges. Zero-digit restrictions preserve such a flag only when the restriction retains digit 1 or 3 as appropriate, a sufficient extremality condition; otherwise the endpoint is evaluated outward rather than set to 0 or Q. This accounts for the single removed ghost digit without admitting it as a move.

A retained atom means a full closed normalized target band for every allowed parameter value in the row. Each local cover supplies a legal descendant (digit extensions and, optionally, terminal two-digit restriction) with the target in the child's retained band. Both shape and ratio updates are checked. Iteration gives nested auxiliary intervals on the two arms. At least one positive digit is appended at every step, except zero-digit restrictions, which are terminal and cannot cycle. If one arm received only finitely many digits while the other received infinitely many, its fixed positive-width auxiliary cylinder would stay bounded below while the other shrank to zero, contradicting the strictly positive lower bound on the admitted width ratio after orientation exchange. Hence both continued fractions extend infinitely, both diameters tend to zero, and the target is the sum of the two actual legal tails. This argument does not require the endpoints of new Cantor sets to equal old hull endpoints.

For each physical root, audit-band.py independently checks the actual literal suffix language, denominator shape and width ratio, orientation, exact inward interval, old/new hull agreement (via audit-geometry.py and audit-greedy.py), and that the binary prefix remains legal after all-2 padding with identical future language. audit-table-roots.py checks each specified full root band lies in the frozen table. All seven intervals overlap in exact rational arithmetic. The exact equality of old and new extrema at each root is not inferred from shared numeric hull bounds: audit-greedy.py compares the two literal automata's greedy digit streams until a paired state and parity repeat, proving equality of their infinite tails for both extrema of both arms at all seven roots.

## Noncentral heights and Lagrange realization

The exact raw 13-ban cap is computed by a literal-word graph and outward continued-fraction enclosures in audit_literal.py. Digits 1 and 2 at noncentral positions give height at most 18/5. For a position beyond the fixed binary root prefix, compare its height with the legal 13-ban sequence obtained by replacing the central exterior with the all-2 tail. The continued-fraction change across the reversed fixed prefix is bounded by the exact delta used in audit-band.py (central residual 1/(3+x), x in [1/4,4/5]). For an even-length prefix the first change has the nonpositive sign, so a positive change begins only after a further digit; across each such digit the contraction is at most 16/25 on that tail range. This proves every noncentral height is below the corresponding exact root lower endpoint; the root central digit is 3 and its height realizes the chosen target. Thus it is a Markov value.

For the Lagrange value use the same marked blocks at increasing lengths. The literal graph audit proves every legal suffix state reaches the all-2 hub, with maximum pad length 12, and all-2 padding preserves the root prefix future language. The forbidden set is reversal invariant, so both arms may be joined to all-2 padding; concatenate growing marked blocks with runs of 2 between them. For each fixed radius, every sufficiently late block window is either a window of the marked witness around its central defect, or a legal 13-ban window away from that defect. Compactness/continuity of the continued-fraction height gives limsup at most the target (the legal-background and noncentral bounds are strictly below it), and the central windows converge to the target, giving equality. This proves the same interval lies in Lagrange and Markov spectra.

The auxiliary graph certificate, full local-cover arithmetic, and exact physical/noncentral/root audits are separate proof obligations; a stable discovery mask alone does not suffice.

## Connected interval

The checked union reaches 4.311815649256002567 from below, which is
strictly inside the [previously independently replayed grouped
interval](../2026-12-28-grouped/README.md), whose recorded lower bound
is 4.311772865443973885. Hence the entire connected interval

$$[4.311669949522041799,4.52]\subset L\cap M.$$

All displayed decimal bounds have been rounded *inward*. This is a
computer-assisted proof using a fresh full independent local-cover
replay on the frozen table, not a Lean formalization.

## Additional ternary root (2026-12-29)

The same frozen table has an additional exact [ternary-stem bridge](ternary-bridge/README.md):
`112121 / 12133`, row 353477 and height atoms [36,194].
It proves [4.311796304737024155, 4.312217420653900640] in both spectra,
overlapping the seven-root R13 band and the lower endpoint of the
previously executed Lean replay at 4.3118997824499431300111733.
It does not change the numerical registry or constitute a Lean proof.
The fixed digit-3 sites are separately checked in the root guard.
