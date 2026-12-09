# 4.2 to 4.25: an exhaustive negative result for a bounded Hall shortcut

We screened symmetric short languages with at most four length-two or
length-three forbidden words at **seven specified targets** (4.198, 4.2,
4.21, 4.22, 4.23, 4.24, 4.25). A language enters this list when the
screened pure-arm cap is below at least one target and the outer hull of
a length-three marked root pair reaches that target. There are 71
distinct languages in the union. These criteria are a finite choice of
test families, not a characterization of witnesses in the full
spectra. They do not by themselves check rivals that cross the mark.

For each of the 71 starting automata, every branching strongly connected
subgraph obtained by deleting directed edges was enumerated (up to
17 directed edges initially). For each such subgraph, we found two
genuine cylinder gaps with the distance between them smaller than the
shorter gap, uniformly after arbitrary continued-fraction prefix
shape c/d in [0,1]. Whichever gap is removed second in a presentation,
the bridge on the side facing the first is at most that distance,
while its gap denominator is at least the smaller gap. This gives
actual thickness <1, not merely failure of a particular Hall split
ordering. Strong connectivity makes that obstruction applicable
at every root of the selected SCC by passing into a cylinder
of the witness state; it also permits including a finite prefix.

There were **83,927 graph–family pairs**, not necessarily 83,927
distinct Cantor sets. Ten did not have a certificate by depth six
in the initial run; a focused depth-eight search produced the missing
gap pairs. An independent BigInt implementation rebuilt the edge
sets, exhaustively counted the SCCs, checked that the witness graphs
are legal/distinct within each family, and checked the directed
endpoint enclosures, adjacency and strict comparison for every pair.
All 83,927 passed. See [machine counts](receipts/combined.audit.jsonl)
and [deep exceptions](receipts/extensions.jsonl).

Thus no pair of rooted systems from **these stationary edge-deletion
families** can supply the usual thickness-product >1 shortcut. This
does not rule out a Hall argument with a different symbolic
presentation/more memory, arithmetic-sum interior without large
thickness, or a different witness construction. It says nothing
about a gap of either spectrum.

Reproduction: `bash run-hall.sh PREVIOUS_HALL_STAGE EMPTY_OUTPUT_DIR`.
The tools required in PREVIOUS_HALL_STAGE are the four files from
the private [Dec 7 Hall analysis](../2026-12-07-2200/). This run
only extends the exact search envelope from 16 to 17 allowed arcs;
the independent checker uses its existing enumeration on each
actual directed graph. Committed hashes describe the regenerated
full witnesses, not just the report.
