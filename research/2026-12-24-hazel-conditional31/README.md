# Conditional 31 bridge (Y70)

A strict language improvement over Y58, preserving the same Y13 safe
background and geometric coordinates of every cloned base node. No
interval, closed table or proof of a new spectral endpoint is claimed.

The word 131211231 is legal in Y13 but absent in Y58. A breadth-first
search of the forbidden-prefix detector and the subset of all Y58
nodes finds it as the first shortest missing word. In the old physical
graph it reaches state18, then digit3 reaches state57, which has no
digit1 edge. The edge to old base34 would geometrically be valid,
but adding it unconditionally produces the banned word 1321131211231.
Track precisely the longest suffix that is also a proper prefix of this
forbidden word. Permit digit1 from state57 exactly when it would not
complete that word, and send it to the corresponding clone of base34.
All other transitions retain the previous target base and update the
suffix state. Zero-digit restrictions preserve the suffix.

The initial all-base finite history product has 116 pairs, including
those related by zero-digit restrictions. Keep configurations with
arbitrarily long digit histories, add the two exact expanded physical
root entries, close under digit and zero-digit moves, and minimize
only among equivalent states of identical base geometry. The 74 retained
pairs give 70 states, with all 58 original base geometries represented
and 12 extra clones. The previous Y58 finite path language is contained
in the new graph by exhaustive paired-subset search (103 states), and
131211231 witnesses strictness. Every Y13 forbidden word is absent from
every start state of the new graph. Hence the prior exact background
cap is unchanged; the same guard remains valid.

All geometry flags, shape boxes, height cuts, and endpoint outer envelopes
are copied from the base state. Only transition and partial-state targets
change. Independently replay all 171 digit-edge shape inclusions and
34,841 six-digit path support checks plus 638 earlier physical-root
paths. No base shape-support cell has to be added. The new root index
is 87545, the physical root coordinates remain base states 1 and 34.

This package is static. Because an old state may have multiple clones
and successor IDs depend on history, an old closed or partial table
cannot be transferred simply by changing indices. Future exploration
must recheck each affected donor proof in the refined graph.

Replay with the frozen Y58 chart/shape/state-map/root-bindings directory
(e.g. the receipts directory of the previous Y58 bridge package):
    bash replay.sh /path/to/Y58/receipts /fresh/output-dir
