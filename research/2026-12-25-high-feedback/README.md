# Bounded first-return clocks for the high safe X language
2026-12-25 JST. Main baseline 688bf3a709898625e204203ef38fb0f0be33118f.
Structural graph and guarded physical candidate only; no new interval
or closed table.

Apply the complete-future branch clock and the feedback vertex set
transformation to the previously proved safe 13-ban X language,
with exact maximum (8535013/1778803)-(1094661/7115212)sqrt(10)
≈4.311667730243656 (wave-context11). The starting graph has
64 states and 33 ordinary branches. Its complete future language,
exact outer tail/shape maps and every shortest block from the all-2
root are independently checked.

A first-return feedback graph with 8 hubs, 22 total states and 616
mandatory edges has some long returns, at most 10 digits. A long
mandatory move may make it hard to balance the two arm widths.
Add a hub where breaking existing long paths most reduces the maximum
first-return length and the number/total excess of long returns.
The first-return enumeration still retains every original infinite
future: the complement is a finite DAG, and the graph audit checks
all mandatory first-return paths and every additional composition.
Exact outer hull and shape inclusions are preserved. This yields:

| max mandatory return | hubs | total states | mandatory edges |
|---|---:|---:|---:|
| 10 digits | 8 | 22 | 616 |
| 8 digits | 9 | 25 | see exact audit |
| 6 digits | 11 | 28 | 577 |

The 8- and 6-digit graphs with optional two-return compositions
of total length <=8 have 4635 and 4142 edges respectively. No
minimality of these hub sets is asserted; this is a controllable
tradeoff between graph size and macro digit length.

The all-2 hub has a physically bound binary-prefix pair
11221222 / 12111222, q16,z192, row12:96, giving a candidate
[4.311692943521973…,4.311693035660891…]. Both exact finite
noncentral guards at 4.31168 radius24 pass; Python also checks
the periodic padding condition. This target is below the
previous proof frontier. A candidate root's entire normalized
atom still needs a closed and independently verified table.
The unadapted and adaptive actual searches did not yet establish
such closure; their raw checkpoints and limits belong to the
exploration record, not this result.

Replay:
    bash replay.sh /fresh/work-directory /path/to/Berstein
The candidate selection uses a float prefilter only; its emitted
physical root bands use exact fractions, and the finite guards use
independent rational/directed integer arithmetic. The graph audits
make no use of the floating search.
