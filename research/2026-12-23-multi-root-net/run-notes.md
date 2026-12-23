# Exploration record

13 target caps between 4.105 and 4.165, plus 4.09999, were screened
with maximal forbidden lengths 7–9 using the existing symmetric
greedy language constructor. For each viable chart we considered
unordered legal roots of lengths 1–4, keeping the largest intersected
hulls. These are heuristic selections. The raw radius-24 guard rejected
many short roots with a competing 3; hull width alone was not sufficient.

At 1e-6 the initial greedy order tried 240 roots and left five small
windows. Favoring roots with at least two digits on each side and no
3, and retrying the upper half if the first guard failed, found
23 useful roots, reaching [4.10005,4.1699999] at the coarse tolerance.
The final proof selects five broad roots at 1e-8, then restricts
each alternate exploration to the exact complement of previous
verified leaves. This reduces the missing measure from
0.011545486133604458 after the broad roots to about 0.000050000069614
after nine targeted replays. The lowest window is not covered by
a fixed language root in this certificate. At this lower window
the direct finite-mark search produced 3,338 witnesses (user CPU
35.85 s; elapsed 75.2 s); one additional witness covers the upper
residual. The independent matrix check of all 3,339 witnesses passed.

The full new net uses no closed-table certificate and makes no
interval inclusion assertion. The original checker independently
replayed all 14 entries during their respective searches. The
standalone composition-only checker passed on 2026-12-23 at 15:19 JST.

Optional discovery scripts: generate.py creates candidate data;
scan.py and scan_guarded.py search the coarse nets. The fixed
coarse snapshots used by fine.py and fine_repair.py are retained.
For mathematical replay use reproduce.py, not the exploratory scripts.
