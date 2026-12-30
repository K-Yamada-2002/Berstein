# Finite rational-hole potential-peak census

Separate bounded diagnostic, not part of the barrier theorem. Tested
on December 30 following the exact barrier verification. No gap,
global inclusion or endpoint advancement is claimed.

For order N, construct every open rational forbidden interval
at denominators 1..N, with exact directed dyadic bounds at 2^-80.
A strict overlap or separation is recognized only when the enclosures
prove it; ambiguous orders or contacts abort the run. The full
component sweep includes all reduced residues and enough neighboring
integer lifts so each representative in [0,1) has its whole
component. These are then repeated periodically for endpoint queries.
Low and high endpoint bounds are carried through min/max independently.
The square-root bounds use integer square root of the scaled squared
rational, not floating point. All runs below complete without an
ambiguous comparison.

For every component J of the reflected color, find the ordinary-color
component containing each endpoint, requiring strict containment of the
endpoint interval. If either is absent, J cannot be part of an
irredundant complete circle cover. If both endpoints are in the same
component, J would be redundant. Otherwise J is a *potential local
denominator peak* only if its representative denominator is no smaller
than both endpoint-containing components' representative denominators.
Reflection exchanges colors, so every hypothetical weak peak is
represented among this census up to reflection. For each candidate,
independently recover the smaller representative as a canonical CF
convergent of the larger. Check every newly proved necessary word
restriction and the direct-3 denominator comparison. All candidate
peaks passed the restrictions. Some local candidates do not extend
to a cover; their existence is not a spectral exclusion.

| t | components at 512 | local peaks at 512 | components at 1024 | local peaks at 1024 |
|---|---:|---:|---:|---:|
|4.31|3312|0|8551|2 (Q=607,944; words 312,3122)|
|4.31105|3317|0|8564|2 (Q=536,649; word 3)|
|4.2326|3089|0|7858|0|
|4.209|3033|4|not run|not run|
|4.3|3283|2|not run|not run|
|4.31001|3312|1|not run|not run|
|4.30999|3312|1|not run|not run|
|4.310001|not run|not run|8551|1 (Q=562; word 32)|
|4.309999|not run|not run|8551|0|

In particular a complete finite-order circle cover is impossible if
there is no potential local peak. That observation for 4.2326 and
4.309999 through order 1024 is only a finite obstruction, not proof
of membership in M. The census distinguishes why a local peak fails,
and confirms that the new restrictions are exercised in actual
rational-hole configurations rather than only formal inequalities:
for example the two 4.31105 candidates have a single-digit extension
3 and Q<15b/8.

Reproduce, in this directory:
```sh
python3 -BS census.py 512 4.31 4.31105 4.2326 4.209 4.3 4.31001 4.30999
python3 -BS census.py 1024 4.31 4.31105 4.2326 4.310001 4.309999
```
Measured wall (all parameters): 5.319 s and 39.356 s respectively
on the shared cloud, 13:13–13:14 UTC. The temporary computations use
at most one process and no paid compute. No comparison to the much
larger earlier finite-order mesh is claimed.
