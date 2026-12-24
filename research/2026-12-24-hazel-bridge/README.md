# Geometry-preserving safe bridge expansion of a product chart

2026-12-24 evening. **Discovery and structural result, not a closed
proof or interval.** Preserve the previous 53-state Hazel product
P (raw chart, geometry.mask, shape.mask, state-map in
research/2026-12-24-hazel-ratio-support) with the old Hazel11
normalization. The 13-ban P has additional short bans 13121123 and
32112131. In P's ordinary product states exactly two digit
transitions legal in the old Hazel geometry were suppressed:
state18's digit3 and state35's digit1. The larger X language from
contextual relaxation replaces these two short bans by the rare
longer pair 32112131123/32113121123, with exact safe cap
4.311667730243656....

Simply enabling state18's digit3 would violate X (one of its six
possible literal length-10 source histories immediately completes
the new forbidden word). For state35, all 26 possible source
histories admit its missing digit1 in X. Look for short legal
continuations back to old geometric state boxes; the successful
paths after the newly admitted digit are exactly the selected
three bridges:

    1122 → old state20
    1132 → old state37
    1133 → old state33

Use a deterministic common-prefix trie, adding only four states:

| new state | prefix since escape | old geometry state | successor digits |
|---|---|---:|---|
|53|1|28|1→54|
|54|11|29|2→55,3→56|
|55|112|15|2→20|
|56|113|13|2→37,3→33|

Old state35 now has the single extra edge 1→53; all other old
131 legal digit transitions, all old partial restrictions, every
old shape interval and old extreme endpoint, all old geometry
flags and width-ratio cuts are unchanged. Shapes of the new
states are exact outward dyadic images of their predecessor
shape intervals, with every return shape contained in its
original destination interval. The new states use endpoints
and digit-extremal flags of the corresponding old Hazel11 geometry
state. They have no zero-digit restrictions.

**Safety independent of the discovery history:** direct labeled
path acceptance on the entire 57-state augmented graph checks
that no X forbidden word occurs at all (including overlapping
excursions). The old P forbidden word 32112131 does occur,
so P ⊊ augmented-language ⊆ X. Reversal is not required for
the augmented graph: X is reversal symmetric, and the two
outward arms both obey X. The physical prefix paths 111111 and
1231 lead to their original states 1 and 34, so they obey X
together with all allowed continuations. The already verified
X noncentral guards and padding for that entrance apply.

The new S16/K6 shape support contains every requisite new path:
27,756 length-six paths, 638 entry paths of length less than six,
138 shape-invariant digit edges and all zero restrictions. No
old shape support cell changes. A separate rational path-image
audit certifies these facts. The new root row is 76651, remapped
from 73299; every height atom has exactly its old normalized
physical meaning.

## Why this admits old proof-block reuse

The fixed-table coverage verifier evaluates a legal pair of
finite moves by the two old normalized CF axes, ratio knot
bounds and parent parameter box. The old axes and all old
digit/restriction moves remain exactly the same in this graph;
in particular at-min/at-max shortcuts must use the old Hazel
geometry flags, not the available new transition menus.
Every old captured proof block remains a possible local proof
when its row and donor IDs are changed to the new numbering
and its target/donor atoms are retained. Added moves can only
supply additional coverage. The parameter shape support of all
old rows is unchanged by the exact path audit above.

This differs from blindly remapping blocks into a differently
normalized product: here every old parameter box, physical
coordinate map and actual donor transition is preserved. It
does not itself close the previous unresolved donor frontier.
Restore verifies target/donor presence in the new candidate,
and full independent fixed-table replay of all rows is still
mandatory before any interval assertion.

transport.cpp reads the HGZ1 active proof-block stream, checks
all target and donor ranges and old row IDs, and remaps the
target and dependency row IDs exactly. Height mesh, S and depth
are not changed. transport_rows.py accepts a frozen old chart
with different height mesh D but identical other contents,
copies old rows verbatim (or unions explicitly provided other
candidate/wanted masks), and supplies candidate outer hull masks
for the new bridge states. The latter enclose the allowed
new axis tail set by finite exact rational CF recursion over the
bridge to old envelopes; outward Q=2^40 rounding and exact
ratio endpoint projections bound uniform height atoms. These
new masks are exploratory, not accepted proofs. remap_text.py
maps root requests and deletion pairs/ranges; --reopen 35
skips old exploratory deletions involving source state35, which
may become suppliable through the new edge. Further reopening
is also a search heuristic, not a spectral assertion.

For example old root 73299 1450 1451 at D3328 becomes
76651 1450 1451; D208 root 73299 90 91 becomes 76651 90 91.
Checkpoint migration controls cover both height grids. A focused
root is obtained by giving only that remapped root run to the
existing restore/GC search (the checkpoint may contain a much
larger graph).

Reproduce static findings, all shape and graph audits and
synthetic exact remapping controls with

    bash replay.sh /path/to/Berstein /fresh/output-dir

Requires C++17, Python3 and xz. Base main 5aaf163. The discovery
source and receipts do not contain large active checkpoints.
The physical guard and interval ledger remain separate; none
of the static checks establishes a new interval.
