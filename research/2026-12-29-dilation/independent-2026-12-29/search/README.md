# Adaptive hull screening and exact independent check

The C++ sweep is for candidate discovery only. It constructs a DFA of
literal forbidden-word suffixes, recursively splits the larger
centered projected width, and marks every mesh bin intersected by a
sufficiently small outer rectangle; marked bins may contain genuine
holes. A union/find structure skips already marked bins. A node cap
is inconclusive. The sweep does not verify floating point errors.

Reproduce the exact results independently with Python fractions:
```sh
python3 -BS exact.py | diff -u baseline.json -
python3 -BS exact.py 209.67 209.69 0.00003192 0.0000322 0.0000001 | diff -u box209.json -
python3 -BS exact.py 221.695 221.705 0.000031018 0.000031019 0.00000001 | diff -u box221.json -
```
A separate greedy-literal certificate is in the parent directory.
The original 45-leaf check is recovered exactly. All 9 first departures
from the periodic minimum give a strictly positive difference >0.0000437.
The new exact boxes have 63 and 74 leaves. The C++ numerical searches
sampled the stated ratio ranges, and other four periodic-minimum cycles
at a coarse grid; no exclusion below the reported boxes is claimed.

A separate numerical diagnostic (`contacts.cpp`) recursively retains
outer rectangles meeting error zero at the fixed periodic shapes.
At T=209.68 the number of retained rectangles grows from 5 at
tolerance 10⁻⁴ to 732 at 10⁻¹¹; at T=221.7 it grows from 5 to 529.
The largest remaining candidate cancellation is separated from the
periodic centers (first centered displacement approximately 0.00105
or 0.00117). These are **outer-cover counts only**; they neither prove
nontrivial contacts nor establish fiber dimension. They warn against
assuming that only the central periodic representation is relevant.

The fine mesh scan (2501 coefficients from 190 to 240, mesh size
16384 on [0,0.000031018], all runs finished) found a third smaller
box. Reproduce its independent DFA exact check:
```sh
python3 -BS exact.py 221.735 221.745 0.0000309088 0.0000309096 0.000000001 | diff -u box221third.json -
```
It agrees with the separate exact greedy-literal implementation in
the parent directory (78 leaves). The upper bound becomes
`c<0.0000309088`.
