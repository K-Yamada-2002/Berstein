# Target-conditioned rival guards and distant-counterexample controls

December 2, scheduled 15 JST. Pinned upstream
`3d149dc34f94e67fee0bd2a9a51642a9ba8fd537` remains read-only.
The baseline is Berstein main `c6f7a08f8f304affacc219cda27c7fd6fd7fed61`,
the merged #46 exact guard, and hash-identical #44 graph and bitmap.
No extension of a certified interval is claimed here.

## What the target-slice test changes

Use outward tails (x,y) at the marked digit 3, with marked value
(t=3+x+y). At a rightward rival j, put `p/q = [3;a1,...,a(j-1)]`.
The two boundary coordinates (3+y,-x) are acted on by a common
unimodular Möbius map with bottom row `±(q,-p)`. Thus the displaced
height is exactly `t/((qx+p) |q(3+y)-p|)`. Use opposite orientation
for a leftward rival. In exact arithmetic on any prefix hull, the
sign of `q(3+y)-p` is determined by parity. Relative safety is
equivalent to the product being at least 1. For a target interval,
clip the physical rectangle by the two linear bounds on `x+y`,
and test all its vertices; the log of the positive product is concave.
The implementation computes just the products, not logarithms.

The #44 hash-identical family physically binds the entire narrow
test band `[4.373676788050,4.373676788059]`, strictly below the
exact #46 extent. A depth-15 control with loose cylinder hulls
finds 20 pieces rescued by clipping, including a single piece on
the realized outward prefixes `1113211113 / 1213312123` at depth
10, statically active geometry 148 / ratio bin -138 / atoms 29–30.
But replacing the loose hulls with the actual state extrema makes
all candidate pieces pass the nearby test without conditioning.
Depths 10, 15, and 19 respectively check 18, 256, and 21,744 pieces
with tight hulls; the narrow band binds in both tests even without
the conditioned improvement. A physically larger control band
starting at 4.3736473 also binds and passes the fixed-prefix tests;
that is not a distant-rival guard for this wider band.

## The limiting configuration moves arbitrarily far away

A separate exact rational finite check, with *no new bans*, closes
every rival at offsets ±1 through ±15 for `111321 / 121331`,
independently of the target-conditioned method. It explores 91,206
nodes and bounds their heights by a rational approximately
4.373676760278371. It checks both arms independently and even allows
arbitrary cross-mark words. The bulk result is different: already
the #46 proof constructs height approaching beta far from the
marked center, behind any fixed compatible prefix via padding.
So a patch only to the fixed-prefix guard cannot certify anything
below beta. This is not an obstruction to picking safer infinite
witnesses with the original six-word language, nor an obstruction
for the method as a whole.

## A new distant guard to compare in the closure search

Screened 104 reversal-invariant palindrome/pair restrictions for
the two risky templates at radius 14, scoring transitions removed
from the unchanged normalized graph. A new choice with the same
static removal count as the previous W17 is
`3132312121311131212132313` (W25, a palindrome). The exact
regular-language control gives the noncentral supremum upper
bound ~4.373676787268679. Independently, the direct rational
radius-15 script removes the only two remaining bulk windows
using W25 and bounds all close rival positions. It verifies 2,401
ordered padding pairs with an all-2 separator of length 25.
This guard requires the extra constraint *in the actual witness
tails*. The bare #44 bitmap is not a proof for it. On a 270-cell
stratified exact sample it has 12 lost cells despite unchanged
geometry and atoms. The adaptive successor search and alternate
branches have separate terminal records.

## Replay the non-closure controls

Use the pinned #46 scripts to regenerate and unpack `candidate.dat`,
`candidate.json`, and `adopted.bin`; their SHA256 pins must match.
Run this directory's scripts from the prepared working directory:

```sh
python3 conditional-root.py candidate.dat candidate.json adopted.bin 4.373676788050 4.373676788059 --depth 15 --exact-hulls
python3 verify-sparse-guard.py 4.373676788050 15 111321/121331 '' --near-only
python3 verify-sparse-guard.py 4.373676788050 15 111321/121331 3132312121311131212132313
```

The first is physical arithmetic backed by adopted rows of the
*unrestricted* pinned #44 family. The next two are finite guard
and padding checks and make no successor-closure claims. No
Lean scope or registry changes are implied.
