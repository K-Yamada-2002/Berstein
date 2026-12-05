# A rejected O6 root cell is not a spectrum gap

The candidate on [4.37284, 4.37347684] used two exact physical entry bands.
Its standard adaptive continuation rejected two required atoms at visit
343,908, both in geometry 3851 / ratio bin +22, types 0 and 1. The root
prefixes for this entry are 111331 / 12132, written outward. A restart from
the frozen pre-failure checkpoint produced the same result. The candidate
was not certified.

An independent stock checker accepts both rows under the original
permissive child mask and rejects both under the frozen pre-failure mask
after pruning. The parent mask has just two selected rows. The exact
Fraction replay intersects all eligible destination bins and enumerates the
outer intervals from all permitted child moves. At the actual prefix shapes
and ratio enclosure, the frozen-mask hole for type 1 is

\[
(4.373209263803678\ldots,\ 4.373215333133956\ldots).
\]

Accounting for the actual narrower physical ratio in destination remapping
removes the detected hole for type 0, but not this type 1 hole. Thus a
ratio-only repair to this particular step is insufficient. This statement
is for the indicated root, moves and frozen child mask. The exact endpoint
enclosures are in the replay receipt, not replaced by the displayed decimals.

A different guarded root has a point strictly inside the type 1 hole:
use the marked 3 between outward arms

```
1113333 (2)^∞     | 3 |     12133 (2)^∞ .
```

Its height is exactly

\[
\frac{36104906-11865\sqrt2}{8252081}
 =4.373215235779004\ldots.
\]

Its left and right legs obey the correct opposite oriented bans, and the
root 11133/12133 independently has all competing positions below 4.372.
Evaluate the two explicit arms either as quadratics or using independent
directed rational enclosures for the all-2 tail. The general oriented
padding argument gives the same Lagrange value. So this is a point in both
ternary spectra, but not an interval. In particular the first root mask's
hole is not a gap in either spectrum. This is why the second wide run used
different physical entry bands, not just more steps at the failed cell.

Frozen compact child-mask SHA-256: `9f67facf007d4b1c20b8ead4ac5494e7556c566783b38726c42ee7ac73bf5975`.
Decode `fixtures/wide-o6-frozen.bits.xz.b64` using the pinned atlas `pack.py unpack`, expand it via `rect-io.py o6/candidate unpack`, then run `midpoint-independent.py` at geometry 3851, bin 22, type 1 with `111331/12132 remap`. Set `AUDIT_BIN_LO=22 AUDIT_BIN_HI=23` to reproduce the two-row stock probe; its arguments are graph, child mask, geometry start and end, parent mask. Compare the independent quadratic point in `fixtures/alternate-exact-point.json`.
