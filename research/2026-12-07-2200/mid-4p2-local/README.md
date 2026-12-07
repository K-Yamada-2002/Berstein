# 4.2: distinguish an exact physical entry from a closed successor table

The short bans are 131 and 323. At depth four of the extension menu
and after eight pruning rounds, the physical roots 11112/1122 give a
correct proposed chart covering [4.1999,4.2001]. The all-position
guard and the Lagrange separator pass. This **is not an interval
proof**: geometry 37, ratio bin 23, and elementary bands 21–23 all
fail the next local covering check using that partial bitmap.

The midpoint diagnostic takes directed **outer** enclosures of the
possible child bands, so holes in it are genuine holes in that
collection of uniform child bands. There is no detected midpoint hole
when taking a full child hull or the union across possible child
bins. The conservative common-child rule (intersection across all
mapped bins) has a hole inside each of the three parent bands. This
isolates an issue with the construction, not a gap of L or M.
The union control is an overapproximation, not a covering proof.

Tightening the parent ratio into 1, 2, 4, 8, 16 or 32 subdivisions
does not certify any of the three bands on any subdivision when the
old shape intervals are kept. Fixing the actual entry shapes (and
leaving the transition derivative enclosures unchanged) helps:
at the exact entry ratio, type 22 passes but 21 and 23 still fail.
Depth five has the identical 18 parent chart representations and
70,891 licensed pair labels in the generated menu; mapping the
same provisional bits and testing the selected row still does not
cover it. These are local diagnostics, not an obstruction to
changing the whole chart construction or proving an interval in
this region by another choice of roots or a different cover.

## Reproduce the fixed depth-four control

From a source installation with the pinned atlas tools
`research/2026-11-29-evening-palindrome/src/`, set `ATLAS` to that
absolute path. In a new work directory run:

    python3 "$ATLAS/generate-selective.py" base 131,323 --memory 2 --depth 4 --spine 10 --width 64 --pitch 51/50 --shape-steps 10 --grid 32
    python3 "$ATLAS/bands-atomic.py" base atom
    python3 "$ATLAS/add-balanced.py" atom candidate 3/2
    cat "$CASE"/seed-packed.part-*.b64 | base64 -d | xz -dc > seed-packed.bin
    python3 -c 'import numpy as n; n.unpackbits(n.fromfile("seed-packed.bin","u1"), count=1337472).tofile("sealed.bin.partial")' 
    base64 -d "$CASE/entry-demand.xz.b64"|xz -dc > alternate-demand.bin
    sha256sum -c "$CASE/input-pins.txt"
    g++ -std=c++20 -O3 -pthread "$CASE/split-cell-probe.cpp" -o split-probe
    ./split-probe candidate.dat sealed.bin.partial alternate-demand.bin 5

`CASE` is this directory. For the midpoint diagnostic remove the main
function from that C++ source and append `midpoint-probe-body.hpp`
before compiling. For the fixed-entry diagnostic, first generate
`oracle-shape.dat` using `local-shape-control.py`, then supply the two
ratios from `oracle-physical-ratio.txt` as ROOT_RATIO_LO and ROOT_RATIO_HI.
This last graph is a probe: no claim of closure is made for it.
