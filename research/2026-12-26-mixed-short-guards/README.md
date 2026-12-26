# Two different short Hazel languages on the two arms

26 December 2026. **Verified height and entry geometry, conditional on
a closed covering certificate.** A new numerical interval is not claimed.

Instead of forcing both outward continued-fraction arms to use the same
forbidden-word language, take one arm from the eleven original Hazel bans
plus `3211` (A) and the other from the eleven plus `21123,31123` (B).
Both orders are allowed as separate constructions. At all noncentral
positions the maximum is bounded by the rational number 4.311667686668;
the two distinct outward languages are connected only through the
literal central entry 111111 / 1231. An independent rational finite-radius
DP at radius 512 checked every viable 3-edge in the rooted literal
DFA graphs and the additional 3 in the fixed entry. The cap is not
merely assumed to carry over from the symmetric constructions.

The width chart is the disjoint union of the two 42-state charts
(including next-digit restricted states). Only rows with one state
from each component may be used. Each successor preserves its tag
even when the axes swap for width normalization. This permits
independent donor choices across the two short languages without
adding all three bans to both arms. The literal root lies in ratio
bin -26, row 131959 (AB) or 60729 (BA). In either order, atoms 76–83
have the same inward entry band as the symmetric charts, approximately
[4.311671689838,4.311796311401]. All are strictly above the cap and
below the certified connected component's current lower reach.
If an actual closed covering table realizes any of them, padding each
arm to all-2 and splicing gives inclusion in both spectra. The root
and height check is not a proof that such a table exists.

[Independent proof and audit](independent-proof.md) includes independent
literal language products, width/shape and partial-state binding, all
5,912,928 candidate rows per ordering and exact rational upper heights.
It uses a different algorithm than the generator's alternating extrema.

## Reproduce

From this directory, use standard-library Python 3.10+ and the existing
chart source. The scratch directory will contain roughly 40 MB of
candidate rows plus geometry files. Nothing is downloaded.

```sh
set -eo pipefail
work=$(mktemp -d)
python3 -BS generate.py "$work" > "$work/generation.jsonl"
diff -u mixedAB-root.json "$work/mixedAB/root.json"
diff -u mixedBA-root.json "$work/mixedBA/root.json"
python3 -BS audit.py "$work" | diff -u independent-audit.json -
```

The conditional numerical input is not added to the interval registry.
