# Restore both suppressed product transitions: Y58 bridge

2026-12-24 evening. **A structural and exact local-check improvement,
not a closed interval.** Keep all the 57-state X bridge variant and
add just one extra state. The 13-local Y background has exact cap
(89720−2900√10)/18681≈4.311835275708565 and avoids a shorter list
of contexts than X11. In Y, the previously dangerous P state18
missing digit3 is now allowed for every relevant source suffix
provided its continuation returns via digit2 or3. Add state57 after
state18 digit3, normalized by old Hazel geometry state30, shape
[324514585334,324515087979]/2^40, with successors 2→old37 and
3→old33. Thus the extra legal excursions are 32 and 33, only two
digits long. Preserve the existing X bridge excursions 1122,
1132,1133 from P state35.

The **entire** N58 labeled graph admits none of Y's banned words
(direct word acceptance from all states, including overlapping
excursions). Both previously suppressed P words 13121123 and
32112131 occur. The 53 old states plus the four X bridge states
all keep their exact shape intervals, old envelope endpoints,
geometry flags, zero restrictions, old legal digit transitions
and S16/K6 parameter support cells. The new support check covers
141 exact shape edges, 28,578 six-digit paths and 638 earlier
physical-root paths with no old support-cell expansion.
The root 111111/1231 is row77489; its physical entry remains
the old P one. Both independent guard programs pass at radius24
and threshold4.31184 for the entire Y background. This threshold
is below the physical lower bound of root atom90.

## Matched exact local check, fixed old P wanted mask

Input: the frozen 2,253 initially unresolved distinct atoms of
the prior P checkpoint (D208,W419,T64,S16,depth8) and a query-preserving projection of its
42,232,078-atom wanted table (see below). The same old table is remapped
without coordinate change from N53 to N57/N58. There are two
controls in each added graph: new-state rows empty (any success
uses only old donor rows despite new legal moves), or the new
bridge rows supplied with broad finite outer hull candidate
masks. The existing original fixed verifier, not the exploratory
capture kernel, checks each individual atom against the fixed
supplied candidate table. No timing comparison is intended.

| legal graph / new-state donors | accepted of 2253 |
|---|---:|
|P53, old wanted|397|
|X57, only identical old wanted|400|
|X57, new bridge outer candidates also allowed|477|
|Y58, only identical old wanted|492|
|Y58, new bridge outer candidates also allowed|729|

All acceptance arrays have inclusion in the indicated old/new
graph and donor-mask comparisons, checked per atom. Thus Y repairs
95 formerly failing local checks using only old donors, or 332
when new candidate donor bands are admitted. This isolates a
real mechanism of improvement, not a general closure claim:
the old wanted mask itself is not closed, and new candidate rows
need their own exact successor proofs. These numbers are one-step
local checks, not accepted spectral height atoms.

The old wanted row input is projected onto all donor rows actually
consulted by the original verifier during the five frozen comparisons.
Both ordinary and ratio-conditioned donor table accesses were traced,
and new-state indices were mapped back to the old graph. The union is
54,774 old rows (39,526 nonempty); all other rows are set empty.
This projection does not claim to preserve any query beyond the frozen
2,253 probes; the five full arrays are independently replayed against
the resulting projected mask using the original uninstrumented verifier.
The projected input is stored as wanted.rows.xz.* with its SHA256;
the original larger mask was the initial wanted checkpoint input.
The fixed old missing-atom list is included. Replay reconstructs
all three graphs from the public base 5aaf163, independently
rebuilds shape masks and validates the guard, constructs both
mapped candidate variants, and executes the original verifier on
all five matched cases. It compares the complete output arrays
with timing fields omitted. The input mask is an exploratory
frozen dataset, not proof evidence.

    bash replay.sh /path/to/Berstein /fresh/output-dir

Requires C++17, Python3, Node and xz.
