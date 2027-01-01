# A large explicit strict-fiber difference set at exact 4.1

This is a second, smaller-language construction at the already
known rational level t=41/10. It does **not** improve the previous
sharp bound (0.244<\dim_H D_{4.1}<0.245) of the entire marked
fiber. Instead it supplies a particularly simple and physically
larger explicit subset with

    dim_H K > 1/5,
    t+(K−K) ⊂ S ⊂ L₃∩M₃.

The ordinary language has the same five short bans as the
4.1001 and 4.1002 certificates. Both entrance stems have five
digits, and 66 distinct paired return words have left
lengths 5–27 and right lengths 5–25. The exact integer weight
sum is 100025070/100000000>1 at exponent 1/5.
The raw stem residual is [[−9,−7],[−4,8]], determinant −100.
Both independent exact proofs verify all return identities,
prefix-free left cylinders, all seam interfaces and immediate
all-2 padding. The strict ordinary guard 139957/34155 still
applies to all noncentral sites, while the whole independent
entrance rectangle remains strictly above it. The arbitrary
concatenation and mass-distribution proof is precisely the one
in the companion five-ban rational-fiber packages.

The exact diameter certificate gives

    diam K ≥ 295210755763/945327516535027 ≈ 0.0003122841032334021,
    diam(K−K) ≥ 590421511526/945327516535027 ≈ 0.0006245682064668042.

The full left stem cylinder width is 241/457317≈0.000526987.
The diameter lower bound uses the separated extreme cylinders
with loop indices 3 and 47 (zero-based), each containing an
actual point of K. These are **diameters of a compact set**, not
widths of spectral intervals. This supplies points on both sides
of exact 4.1 at a concrete scale but neither settles the inclusion
of any open interval at 4.1 nor proves a gap.

For denominator 10, the rational equality BFS completes with
219 states, finding a 195-state SCC. Retaining global BFS
entrances to each branch and extracting prefix-free returns
found the five-digit entrance. The discovery method and
source are shared with the 4.1002 package; literal verification
does not rely on graph reachability exhaustion.

Exact replay:

    python3 -BS audit_level.py many-returns-1_5.json | diff -u audit-1_5.json -
    python3 -BS audit_level_matrix.py many-returns-1_5.json | diff -u audit-1_5-matrix.json -
    python3 -BS diameter.py many-returns-1_5.json | diff -u diameter-1_5.json -
    python3 -BS diameter_matrix.py many-returns-1_5.json | diff -u diameter-1_5.json -

Optional discovery:

    g++ -O3 -std=c++20 dump-prefix.cpp -o dump-prefix
    ./dump-prefix 41 10 100000
    python3 -BS extract_global.py core0.txt 1/5

This result concerns the short-five-ban strict subset, not the
previous complete exact marked fiber or its sharp dimension
bounds. No interval registry, Lean or priority claim follows.
