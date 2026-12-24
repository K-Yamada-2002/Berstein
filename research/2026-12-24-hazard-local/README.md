# Rare hazard context filters without replicating chart geometry

24 December 2026. The new single-window hazard pairs U_k (k=7..10)
are from the exact Hazel cap chain. Keep the old Hazel 42-state
chart, old envelope endpoints, old shape boxes and old fixed table.
Only omit a successor move if appending its word could complete
the rare newly forbidden window (or reverse). This is not the
shape-refined product chart; it checks a simpler sufficient condition
on the original fixed table. The old table is not assumed closed
under the new condition.

For each physical root history (111111 and 1231), track the old chart
state and the longest suffix that is a proper prefix of either new
forbidden word. The product BFS follows legal old digits, rejects
completion of the new ban, and follows allowed zero-digit restrictions
with unchanged suffix. This includes all reachable histories of each
arm independently, hence also any canonical left/right swap. A separate
implementation tracks the entire active-prefix set, performs its own
BFS and checks equality of all reachable suffix contexts. For every
state it independently enumerates every legal continuation of at
most eight digits by the literal chart transitions. A partial restriction
adds no digits and does not affect whether the appended word contains
a ban. Future words can be checked using the longest suffix because any
shorter matching prefix is a suffix of it.

**Finite structural fact:** for all four specified hazard pairs, in
every old state the union of the forbidden-donor sets over all reachable
contexts is actually attained by at least one of those contexts.
There are 15, 13, 11 and 9 affected old states for k=7,8,9,10,
respectively. Thus for the condition requiring the same fixed row
to be covered for every pair of independently reachable histories,
the conservative universal word filter is not stronger than individual
context-by-context acceptance: choose a realizing context for each
arm. This does not prove that every pair of independent histories is
jointly realized by a physical construction. It also does not apply
to methods with different child row bands for different histories,
more refined shape domains, or longer successor depth.

## Exact local sample

The original fixed integer coverage kernel is changed only to discard
moves completing the new word under the specified history filters.
All geometric calculations and donated normalized child bands are
unchanged. Each case selects an independently fixed PRNG sample
(5,000 full rows, seed 24122026) of the old nonempty rows with at
least one affected state. First check the universal filter. If that
fails, test distinct actual history filter pairs until the first failure
or all pass.

| k | Affected nonempty rows | Tested | Universal pass | All history pairs pass |
|---:|---:|---:|---:|---:|
|7|867,330|5,000|4,650|4,650|
|8|773,474|5,000|4,410|4,410|

The exact row receipts and active-prefix verification records are
included. In accordance with the realized union result, no sample
row passed all actual context filters but failed the universal filter.
This is a failed sufficient cover on some rows of an unmodified
table, **not** proof of geometric noncoverage, much less a gap in L
or M. A root-specific smaller table or distinct context-dependent
child bands may still close.

The old chart and compressed old rows are pinned in the earlier
2026-12-20-width repository files. Run

    bash replay.sh /path/to/Berstein /fresh/output

It regenerates old chart, contexts, independent complete active-prefix
audit and exact local samples. The original 8-digit total successor
limit is fixed. Neither interval ledger nor background cap is altered.
