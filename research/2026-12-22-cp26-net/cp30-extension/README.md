# CP30 lower proximity and local finer mesh
The guarded root 11/11 in the CP30 shift has an independently
verified proximity mesh at accuracy 1e-8 on [4.19,4.216371].
The finer mesh of the same root on [4.199,4.201] has accuracy 1e-9.
Both guards pass at threshold 4.169999, strictly below all mesh
values. The ordinary-state chart uses the 20 CP30 forbidden words.
Replay: python3 -B research/2026-12-22-cp26-net/replay_cp30.py
The validation includes 8,682,568 coarse leaves and 6,624,816 finer
leaves; the independent raw-language checker replays both and the
whole target coverage. No closure or interval inclusion is claimed.

# Asymmetric repair extending the full proximity mesh
CP31 root 11/11, interval [4.1699999,4.19], has 217 finite outer
complement windows. CP34 root 22/133, interval [4.175458,4.19],
has 1036 complement windows. Every CP31 gap is strictly inside
the CP34 target and the two exact complement lists are disjoint
(even as closed intervals). Thus their mesh union covers the full
[4.1699999,4.19] to 1e-8. Both independent replays passed; finite
guards at cap 4.169999 and 4.175457 respectively. No interval
inclusion is asserted.
Replay: python3 -B research/2026-12-22-cp26-net/replay_cp31_cp34.py
