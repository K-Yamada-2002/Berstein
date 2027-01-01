# A short-entrance strict rational fiber at 4.1002

1 January 2027 JST. Base main `ff7b8006ffdbaf8ca6d928415cab8932dc0ab9b8`.
This is a distinct exact-level certificate, not an interval inclusion.

At (t=20501/5000=4.1002), the literal proof certificate
`many-returns-1_10.json` constructs a compact Cantor set K such that

    dim_H K > 1/10,
    t + (K−K) ⊂ S ⊂ L₃ ∩ M₃.

The outward stems are exceptionally short:

    left  21233
    right 121232

and every one of 322 paired first returns has length between
11 and 61 on both arms. The exact stem-transformed residual is

    H = [[-499,-4795],[5207,-65]], det H = -25000000.

Each paired loop preserves H up to common sign. The five ordinary
bans 131,2132,2312,2313,3132, the strict noncentral height bound
139957/34155, the mixed entrance rectangle and all loop/loop and
stem/loop seams are independently verified by two different exact
implementations. All cut interfaces admit immediate all-2 padding.
Thus the literal arbitrary concatenation and strict marked
finite-defect proof used in the companion 4.1001 packages applies
unchanged, including the passage to L and S. Infinite matched
loop choices give exact t; arbitrary independent left and right
choices give t+K−K. The actual global maxima remain strictly
above the ordinary guard.

The left loop intervals on J=[5/19,19/24] are pairwise disjoint.
The direct checker sorts their actual rational endpoints.
Its independent matrix counterpart verifies prefix-free left words
and gives a separate conservative positive gap lower bound.
The exact rational weights have denominator 100000000 and sum

    100002891 / 100000000 > 1,

and for each loop z_i^10*(19c_i+24d_i)^2<576 exactly. With
(m_i=576/(19c_i+24d_i)^2), give the branch masses
(z_i/\sum z_j). The same stopping-cylinder mass distribution
as in the companion proof, using a slightly larger exponent by
continuity of these strict inequalities, gives dim_H K>1/10.
This remains only a constructive dimension lower bound.

## Physical diameter, not a spectral interval

The full left stem cylinder width is exactly (241/4837074).
Among the 322 image cylinders after that stem, the smallest full
left interval and largest full left interval are certified by
literal loop indices 8 and 3 (zero-based). Their positive separation
is exactly

    g = 55151117296454/2939902061773532299
      ≈ 0.000018759508356949622.

K meets both of those cylinders (e.g. repeat that loop forever).
Consequently diam K≥g and diam(K−K)=2 diam K≥2g, exactly,

    diam(K−K) ≥ 110302234592908/2939902061773532299
             ≈ 0.000037519016713899244.

These are **diameters of compact sets**, not widths of contained
intervals. In particular there are actual supported points in both
spectra on both sides of t at distance at least g, but no claim
that the intervening real heights all belong to either spectrum.
The independent direct reciprocal-fold and Möbius-matrix diameter
checkers agree on the exact extremal image cylinder gap and width.

## Discovery: preserve the original BFS entrance for each branch

For denominator 5000, the partial exact rational automaton BFS
explores 2,200,001 vertices before the explicit cap.
Inside the visited subgraph a genuine 311-state SCC with internal
branching is found. Compress the deterministic chains and extract
prefix-free first-return loops by A* in order of estimated
Möbius derivative cost, accumulating exact rational weights.
The key practical improvement is retaining the global BFS
entrance to **each** SCC state, rather than choosing one
common entry and reaching every branch only by internal SCC
paths. Uniform exact guard checks choose promising entrances.
This finds the 5/6-digit entrance and 322 loops. These are partial
discovery searches, not exhaustion or minimality claims.
The theorem uses only the literal certificate.

Exact mathematical replay:

    python3 -BS audit_level.py many-returns-1_10.json | diff -u audit-global-1_10.json -
    python3 -BS audit_level_matrix.py many-returns-1_10.json | diff -u audit-global-1_10-matrix.json -
    python3 -BS diameter.py many-returns-1_10.json | diff -u diameter.json -
    python3 -BS diameter_matrix.py many-returns-1_10.json | diff -u diameter.json -

Optional discovery replay (single-thread C++20):

    g++ -O3 -std=c++20 dump-prefix.cpp -o dump-prefix
    ./dump-prefix 20501 5000 2200000
    python3 -BS extract_global.py core0.txt 1/10

The source uses the included hull table, pressure helpers and
base-prefix record, but neither is necessary to trust the literal
proof. The rational height 20501/5000 is outside the previous
denominator-220 exhaustive census. This package makes no literature
priority claim, no Lean claim, and no update to the interval record.
