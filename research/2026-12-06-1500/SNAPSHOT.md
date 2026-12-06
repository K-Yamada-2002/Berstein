# Research snapshot and restart

All run times in the work record use UTC or JST explicitly; a collection
of concurrent worker times is not end-to-end wall time.
Substantive run start 2026-12-06 05:56 UTC (14:56 JST; flexible 15 JST slot).
The draft snapshot was assembled at approximately 06:20 UTC. The
fixed-table replay and new guard Lean pilot may continue after this
checkpoint.

The wider `dir-rank` 11-digit search at round 15 can be restored from
a separately kept numerical restart archive (not an accepted mask).
The archive retains the projected original mask, old round-3 mask,
round-15 mask, exact graph and entry data. Verify its digest before
unpacking to a fresh scratch workspace. The original R7 tape binary
files are not part of it. The restart can conservatively mark all
cells affected since round 3, a superset of the last loss set. Check
fully with unchanged stock verifier if a fixed family is ever found.
The whole graph is private; no public release is authorized.
5169b6f67c21097a9f938d69bff4be1c9dcfc1939eda27ce53602812ee62a414
