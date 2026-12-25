# Positive control: the known Hall C4 sum
This is **not a new Berstein interval or new result on the Lagrange spectrum**.
It is a complete exact replay of the new macro-return checker on a
classical easy positive example: the sum of two Gauss Cantor sets with
digits in {1,2,3,4}. No forbidden words. Use 2-digit past history,
1- and 2-digit extension moves, 16 states, 16 ratio cells and 128
height cells. Search with coupled width bounds reaches a fixed
point after two rounds: 1,032,192 retained cells, 4096 canonical rows.
Exact independent replay confirms 19,235 donors, 8180 adaptive boxes,
320 legal edges and every retained row cell. Discovery ~1 s CPU;
exact replay ~7 s CPU. All proofs use Fraction and exact inequalities.

Why closed table implies true interval: for an arbitrary point in a
claimed root interval, at its actual shape and width ratio the selected
donor yields a new allowed pair and realizes the point in its closed
child band. The outer hulls cover all child bands, the relative widths
are bounded away from 0 and 1 and at least one arm makes a positive
extension at each step. Hence both prefixes grow without bound,
their diameters vanish, and the nested height intervals realize
the chosen sum by two infinite legal continued fractions.

The physical-root replay binds the table to genuine CF prefixes
2222 and 2222, actual past shape 12/29, q=1/2, row 8, z range [1,127].
The resulting exact nondegenerate rational interval in C4+C4 is in
physical-root.json. This known interval inclusion serves as the
positive control, separate from any marker/background height argument
needed for Berstein. No spectral assertion from it.

Replay in a temporary copy of this directory (the proof inputs are losslessly compressed):
    xz -dk hall-positive.mask.xz hall-positive.proof.xz
    sha256sum -c raw-proof.sha256
    python3 -B -c 'import multi_exact_bernstein as m; m.verify("hall-k2-m2.graph","hall-positive.mask","hall-positive.proof",[])' | cmp - hall-positive.exact.json
    python3 -B physical_root.py | cmp - physical-root.json
Discovery (optional):
    g++ -O3 -std=c++17 source/macro_bernstein_width.cpp -o /tmp/hall-positive
    /tmp/hall-positive hall-k2-m2.graph 16 128 .15 100 /tmp/hall-discovery 2 4 7
