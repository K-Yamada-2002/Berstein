# Kf lower proximity chain (not interval inclusion)
For every t in [4.216371,4.242642], dist(t,L3∩M3) <= 1e-8.
The entire chain is partitioned into 13 guarded bands, using only the
forbidden word 131. At tolerance 1e-8 there are 234 finite outer
complement windows. Alternate guarded roots in the same language
and a second reflection-closed language CP28 cover 219 of these.
All remaining 15 are covered by adding 11111 or 1113111 to CP26.
No claim is made that any restricted-root window is a spectral gap.
Replay: python3 -B research/2026-12-22-cp26-net/replay_kf.py
All 13 original bands and 234 repair windows were independently
validated in a clean replay including exact arithmetic and both guards.
