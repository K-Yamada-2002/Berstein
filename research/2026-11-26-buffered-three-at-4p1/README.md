# A buffered ternary collar model near 4.1

Let K be the continued-fraction tail set on {1, 2, 3} forbidding
13 and 31, and C₂ the free binary tail set. Then

    (3+K+K) ∩ [35/9, ∞) ⊂ L₃ ∩ M₃.

At the exact height 4.1, every representation 3+x+y with x,y∈K
actually uses x,y∈C₂. A nearby value may still use digit 3 deep
in either tail, but a quantitative finite check rules out early 3s:

| closeness to 4.1 (inclusive) | certified all-binary beginning on each side |
| --- | ---: |
| 10⁻⁵ | 6 |
| 10⁻⁸ | 8 |
| 10⁻¹⁰ | 10 |
| 10⁻¹¹ | 12 |
| 10⁻¹⁴ | 16 |
| 10⁻¹⁷ | 20 |
| 10⁻²⁰ | 24 |

These restrictions apply only to this displayed construction, not
to all Markov or Lagrange witnesses. They are not spectral gaps or
an assertion that the arithmetic sum contains an interval.

## Guard at every other position

Join two such tails at a single distinguished 3. An unmarked 3
has both neighbors ≥2, even if it is adjacent to the marked 3.
All ternary continued-fraction tails lie in [1/4,4/5], so such
a height is ≤3+2/(2+1/4)=35/9. Digits 1 and 2 are bounded by
18/5. The marked 3 gives 3+x+y, and any value at least 35/9 is
a Markov value. For a Lagrange realization splice longer and
longer finite collars of the same center between long blocks
of 2s. The joins do not create 13 or 31 outside the marked
site, and the copied central heights converge by contraction.
The noncentral bound applies at all positions, even at the seams.

## Exact classification in the buffered model

Reuse the exact rational Möbius chart for x+y=11/10. Each
node records the last digit state of both allowed tails and
the primitive integer matrix relating their unknown fractions.
At a node choose one arm to append, and list every legal
digit on that arm. A branch can only be lost when its exact
Möbius relation misses the admissible rectangle, checked by
partitioning at the pole and the two boundary preimages.
In one run the rectangle uses greedy rational enclosure bounds
for each allowed tail; in a second run it uses the raw invariant
[0.2637,0.7914] on both sides throughout. The complete reachable
graphs contain 79 and 116 vertices respectively. Removing
vertices with no infinite continuation gives 65 vertices and
72 live edges in both runs; none of the live edges appends 3.
One-sided progress of this splitting rule cannot continue
indefinitely: on the live finite graph the transformed relation
has determinant of absolute value 100 and finitely many legal
matrices, and appending on a single fixed arm indefinitely would
produce unbounded matrices before primitive normalization, while
the append matrices are unimodular and preserve primitivity.
Thus every actual pair must use only binary digits on both sides.

As a positive control, the old binary pair with prefixes
121 and 212 and periods 22211 and 21122 realizes 4.1.
Its left tail and 11/10 minus its right tail are the same root
of 100x²−110x+27, verified by matrix conjugation and isolation.

## Reproduction and independent finite collar check

Run from this directory:

    python3 -B exact-chart.py ../2026-11-24-near-4p1/verify-fiber.py
    python3 -B perturb.py ../2026-11-24-near-4p1/verify-fiber.py
    node perturb-independent.mjs

The perturbation replay propagates four-corner bounds for the
residual of the exact equation, normalized by continuant factors.
The independent Node check does not use that chart or any greedy
endpoint bound. It bisects the larger raw continued-fraction
cylinder, compares the sum bounds by integer cross multiplication,
and stops a surviving branch only once its initial digits on
both sides are confirmed binary. For length 24 and radius 10⁻²⁰,
the check visits 6,390 nodes and stops at total depth at most 53.

The two-digit buffer leaves much more noncentral safety margin
than a root tailored to have background near 4.1. It does not
remove the need for a genuine closed successor cover for a
new interior interval. No Lean, interval registry or figure change.
