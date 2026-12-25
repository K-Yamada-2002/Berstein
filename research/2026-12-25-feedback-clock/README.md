# Feedback vertex return-clock compression

2026-12-25 JST, Berstein main pin 688bf3a709898625e204203ef38fb0f0be33118f.
An exact compact full-future-language graph construction; no new spectral
interval, closure or improved cap is claimed.

Published branch clocks contract forced one-successor stretches but can
retain many ordinary branching states. Take a feedback vertex set H
in the ordinary labelled branch graph, with the all-2 root in H, such
that the graph obtained by deleting H is acyclic. Every infinite legal
branch path starting in H returns to H after positive bounded length;
all first-return words form a finite prefix-free path alphabet at
each hub. Replace the original graph by those macro return moves.
Retain the optional two-choice restriction states attached to hubs,
with first return paths interpreted from the restricted initial node.
Zero-digit restrictions can only enter the partial layer, which cannot
make another zero-digit move. Also retain optional compositions of up
to two returns, with total length <=6 for new compositions; individual
first returns remain mandatory even if longer. This is neither a
truncation of the infinite language nor a new forbidden-word set.

The independent audit reconstructs shortest ordinary branch paths from
the old graph (not generator labels), proves the complement acyclic
by topological layers, enumerates **all** first-return suffixes by
dynamic programming on that DAG and checks the complete set of mandatory
new edges. Every extra positive word is independently parsed into
original shortest labelled blocks ending at a hub (plus permitted
terminal zero restriction). All zero edges are checked as old permitted
restrictions. An independent raw forbidden-prefix audit verifies legal
paths, exact CF matrices and rational outer tail/past-shape inclusions
for every new edge, all states reachable, zero cycles absent.
The original graphs' complete future-language equivalence was already
audited in the companion packages. Every original infinite path from a
hub has a first return, and this can be iterated; conversely every macro
path parses to original blocks. Thus the entire live future language
is unchanged, not just a selected return subset.

Exact outcomes (first returns only / plus two-return length<=6 moves):
- golden F5 (44 total, 16 ordinary): 18 total, 6 hubs, 654 / 6435 moves.
- CP26 (40 total, 17 ordinary): 18 total, 6 hubs, 390 / 2937 moves.
- new cap 4.235 radius5 (58 total,26 ordinary): 19 total,7 hubs, 971 / 4487 moves.
- new cap 4.249 radius5 (57 total,26 ordinary): 19 total,7 hubs, 953 / 4610 moves.

Longest mandatory positive first return lengths respectively 6,7,11,14
digits. Past-shape boxes for kept states are the original invariant
ones, no approximation or enlargement. Fewer pair states need not mean
faster closure: long jumps may reduce relative-width balancing choices.
Candidates are exploratory only.

Replay from this directory (Python 3.10+, stdlib):
    for s in max235-r5 max249-r5 cp26-m3 full-m3; do
      case "$s" in max235-r5) b=safe-4.235-r5.json;; max249-r5) b=safe-4.249-r5.json;; cp26-m3) b=cp26.json;; full-m3) b=bans.json;; esac
      for v in fvs0 fvs1d6; do
        python3 -B feedback_audit.py "$s.graph" "$s-$v.graph" "$s-$v.graph.json" "$b" | cmp - "$s-$v.audit.json"
      done
    done
The greedy multi-seed feedback chooser is included for discovery but
no minimality of the hub sets is asserted.
