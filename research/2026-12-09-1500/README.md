# Berstein, 2026-12-09 (15:00 JST): guard-aware transfer on the fixed B18 chart

Start reference: Berstein main `7c26e89fd3c04bce371b80e284f29a314ab532bb`;
upstream is pinned read-only at `3d149dc34f94e67fee0bd2a9a51642a9ba8fd537`.
The previous verified left reach of the component containing 4.52 is
g = 4.373473241262008878706334211… . Last night's finding separates
physical central value and noncentral maximum: the B18 closure already
has plenty of physical reach below g, but no finite restriction on the
entrance alone lowers the uniform cap g of the same arm language.

## Suppress both orientations of the actual critical rays

Starting with the independently checked marked-envelope data of B18,
enumerate outward words of lengths 3–19 which occur on *both* extremal
configurations in their own outward orientations. The search computes
trimmed-DFA directed exterior bounds and counts eliminated legal
21-letter words. This count is a heuristic, not a Cantor measure or
a success probability. The top candidates get fresh exact marked tests
(including positions near the marked center) and physically identical
entry bands on `11133 / 12132`. Preserving baseline coordinate values
allows the old closed mask to be lifted as an **untrusted starting
mask**. The unchanged verifier has to check the resulting certificate.

One concrete matched comparison is `1311131212121` (length 13), its
length-16 extension `2121311131212121`, and the length-19 extension
`1212121311131212121`. All three give the same exact noncentral cap
(952223761 − 260556√10)/217538763, about 6.81882e−7 below g.
The length-13 version has **124** sides, versus **152** and **158**;
the exact initial transfer audit flags **79,666** adopted rows
versus **113,977** and **154,993**. Thus the shorter word here gives
the same guard with about half as many initially affected rows as
the length-19 version. The number of rows whose dependencies can
change under the initial transport is **not** a count of failures or
proof of eventual closure. The 19-word initial projection really
does lose rows in pruning, so none of the raw lifts is silently
assumed to remain closed.

A second matched family with cap about 1.44e−9 below g includes
`2121212131`, `1312121212131`, `3111312121212131` and
`1213111312121212131`. Here affected counts are nonmonotone in word
length. Runtime, adopted-mask shape, state aliasing and the precise
forbidden moves matter more than a general claim that long or short
words are always better.

## Conservative fixed-geometry check

`static-from-split.py` keeps the 126 old B18 coordinate states and
retains an edge only if **every** reachable refined context over its
source keeps that exact edge. It never unions permissions. The
independent verifier checks the projection on every labeled edge and
the legality of the marked root. Given the independently built refined
automaton, every path using the conservative graph lifts incrementally
to an allowed path starting at its actual refined root context.
This can save states but removes some transitions allowed for
particular suffixes; it is not equivalent in language to the full
split. The starting bitmap has not been verified merely by the static
edge check. Separate physical entry audits still pass.

## Reproduction and trust boundary

The shell drivers in `src` are commands used in the numerical
workspace: they use the earlier B18 production verifier
`research/2026-12-08-r7-prefix18-closed/verify.sh --prepare-only`
to rebuild the pinned atlas and accepted B18 mask, the marked-envelope
scripts bundled with that release, and the existing 2026-12-06 outward
and 2026-12-07 transfer tools. `verify-scoped.sh` deliberately rechecks
the exact physical entry in the frozen mask, the noncentral bound,
and **all** accepted rows using the stock C++ checker. Its inputs must
point to a finished mask, not the projected bitmap merely because it
is nonempty. A partial dependency search and a rejected proposed
interval prove neither endpoint nor spectral exclusion.
