# The exact gap containing 4.0601: closing a narrow unresolved edge

This test point was mentioned in the numerical list in
[§1.2 of *Boundary of the Lagrange and Markov spectra near Hall's ray*](https://arxiv.org/html/2611.27731v1#S1.SS2).
The exact endpoints and the two-peak argument were already established in
[the 23 November certificate](https://github.com/K-Yamada-2002/Berstein/blob/da9f2937c829fd795d7ca365654ef6aa81c23afd/research/2026-11-23-below-4p1-gaps/README.md#exact-endpoints-of-the-five-numerical-leads).
This is an independent replay and returns the same endpoints in both
classical spectra, outside the Berstein interval. No Lean claim.

    approximately (4.060093624987275..., 4.060117376873709...)

See `summary-40601.json` for exact continued fractions and radical
expressions. The right endpoint has two maximizing positions at distance
five. At first, the relaxed graph gave candidate right endpoints that
were not Markov values: a nearby 3 had a larger height. Raising the
finite-radius cutoff in that one-peak search did not prove the endpoint.
As in the original proof, both peaks have to be treated together.

## The symmetric comparison

Write (P=32233), (f(t)=[0;3,2,2,3,3+t]), and
(z_*=[0;1332311111323112311132211132,\overline{213331}]).
The exact right endpoint is (3+z_*+f(z_*)).

If a 3 has P as its first five digits outward on its left,
write (y) for the tail beyond those five digits and (x) for the
right tail of the mark. The two heights are (3+f(y)+x) and
(3+y+f(x)); the formula is the same after reflection. The map (f)
is decreasing with derivative of magnitude below one. If (x\ge y),
the first height is at least (3+f(x)+x); if (y\ge x), the second
is at least (3+f(y)+y). Thus as soon as at least one of (x,y)
is at least (z_*), the maximum of the two reaches the exact
candidate right endpoint. Equality occurs for (x=y=z_*).

Below the last test window, the ordinary absolute-constraint check
already excludes everything above the exact left endpoint up to
more than 4.06011737687367. In the overlapping interval from
4.06011737687367 to 4.060117376873710, the independent finite suffix
enclosure admits two centered prefix cases after filtering; both
have the required word P and an exact lower tail bound of the above
form. The upper test value lies strictly above the proposed right
endpoint. The finite tree therefore excludes the entire open gap,
including the sliver not covered by the one-peak check.

The extrema are witnessed by the recorded two-sided words. The
all-position check recognizes exact algebraic ties at the second
peak (also at the left endpoint). Both tail periods are reversible
up to rotation, so the reflected periodic approximation from
[README.md](README.md) puts both extremal values in L as well as M.
The independent BigInt splice and cyclic-maxima tests are replayed.

Run `bash run-balance.sh /tmp/berstein-40601-replay`.
