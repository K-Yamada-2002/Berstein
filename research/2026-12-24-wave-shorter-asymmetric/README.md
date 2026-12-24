# Two larger short-background languages preserving the earlier exact cap

2026-12-24. The asymmetric hazard-window formula extends to m=0
for either old-Hazel stem. At m=0 the largest arm differing within
that stem is its last-digit next-best branch, followed by the
greedy legal tail. The exact words are 112213112(3132)^∞ (left
stem 1123) and 12112213112(3132)^∞ (right stem 121123). All four
stem alternatives on the two old central extremal edges, and
absence of any second old core in their bi-infinite candidate,
are checked. The cap formula and finite-window proof are otherwise
unchanged: retain one unchanged arm, optimize over changing either
left or right. The maximum is above the other 80 old-edge bounds
even at mL=mR=0 (the old X11 cap).

With this boundary case, two convenient thresholds give:

| threshold | mL,mR | extra pair | exact cap |
|---|---|---|---|
|4.31168|1,0|132113121123 / 321121311231|(8535013−(1094661/4)√10)/1778803|
|4.31184|2,1|13211213112313 / 31321131211231|(89720−2900√10)/18681|

The first strictly enlarges X11 without increasing its cap; the
second strictly enlarges Y13 without increasing its cap. New
suffix state/edge counts 54/130 and 56/136 respectively.
The two longer words replace the previous extra pair, not add
restrictions to it: the total forbidden words remain 13 in each
case. Both are the maximal asymmetric window lengths at the
indicated thresholds, separately choosing the left and right
matched prefix length. Independent active-prefix-set DP
(Q=2^160, 96 iterations) checks both all-position maxima and
strict containment, and all length-11 / length-13 windows of
the dangerous old Hazel extremal witness occur in the respective
new language, giving memory-length necessity 12 / 14 for safe
SFTs containing them. The earlier formula proof covers all
positive m; this script also verifies the boundary alternative.

Reproduce with `bash replay.sh /path/to/Berstein /fresh/output-dir`
(Python3). These are structural background results only, no new
spectral interval.
