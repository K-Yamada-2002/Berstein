# Locator for real proof-table holes (not spectral gaps)

An "optimistic" calculation unions the adopted atoms over every possible
destination ratio bin, and uses outward rather than inward endpoint bounds.
If even this union misses a point, no choice among the current finite word
pairs and stored child atoms can cover it at those chart coordinates.
This diagnoses the universal chart obligation, not whether the artificial
triple of two shape coordinates and a ratio occurs for any actual prefixes.

For Sharp11, two examples are g1301/bin -73/atom 14 and
g1385/bin -85/atom 28. Independent Fraction replay uses the original
dyadic data, actual continuant matrices (calculated by reverse
recurrence), and checks both at the original depth 4 and the depth 5
control. The often simpler ratio-only optimistic outer cover finds no
hole at the same sampled ratios when both shape boxes are unrefined.
Do not mistake this for positive coverage.

Recheck the first point:

    python3 independent-shape-point.py candidate.dat candidate.json validated.bin 1301 -73 14 1 1 66317363666646 131829566311173 131941395333120

The target is the midpoint of the last two integers divided by 2^48.
Shape codes 0/1/2 are lower endpoint, midpoint and upper endpoint of
the input box. The ratio is the indicated integer divided by 2^48.
For the second point use:

    python3 independent-shape-point.py candidate.dat candidate.json validated.bin 1385 -85 28 2 2 52290788673717 252300759037200 252325374159338

The relative value function at fixed shape is
H(x,a,r)=(x-a)(1+ra)/(1+rx), with overall sign from parity.
For x and a in [0,1] and r in [0,1], H increases in x and does not
increase in a, so interval corner evaluation bounds each term.
The control uses a common parent-atom target and dyadic input bounds.

A numerical suggestion pass adds longer word pairs only after identifying
a hole. Examples that independently certify a successor for the selected
chart point are (11312,223) at g1301 and (323,1131) at g1385. With
CHECK_SUPPORT=1 the same checker uses **inner** endpoint containment and
the **intersection** of adopted atoms over all possible child bins.
Pointwise repairs do not prove coverage of the full parent atoms or
closure. The augmented graph remains subject to input-semantic audit.
