# Fifteen gap left endpoints

Apply the [conjugate test](README.md) and the
[approximation theorem](approximation.md) to these exact endpoints.
The inputs are the outward prefixes and periods in the cited gap
certificates. All the gaps lie outside the proposed Berstein interval.

|Input in [examples.py](examples.py)|Gap proof|Degree at the left|Admissible|
|:--|:--|:--|:--|
|`g491, g501, g623a, g623b`|[Five gaps below 4.1](../2026-12-09-gap-40806-five/README.md)|4|No|
|`g538`|[Same five](../2026-12-09-gap-40806-five/README.md)|2|No|
|`g500`|[The gap just above 4.0805](../2026-11-30-gap-4080500/README.md)|4|No|
|`gap1, gap2`|[Three gaps below 4.1](../2026-11-23-below-4p1-gaps/README.md)|4|No|
|`gap3`|[Same three](../2026-11-23-below-4p1-gaps/README.md)|2|No|
|`alpha, next`|[Two gaps just beyond 4.52](../2026-11-23-right-of-452/README.md)|2|No|
|`rank1`|[The largest gap above 4.1](../2026-12-28-largest/README.md)|2|Yes|
|`rank2, rank3, rank4`|[The next three by width](../2026-12-28-largest/README.md)|2|No|

In particular at the end of the known 4.52 component,
$$
 \alpha_*=\frac{2169761901026753-145610118\sqrt{49321}}{479944331688874}
   =4.520794225892001377\ldots ,
$$
every generator is nonquadratic and has divergent scaled deficit.
The component approaches $\alpha_*$ from below, so the construction
for arbitrarily slow divergence applies. At the left endpoint
$\sqrt{103037}/71$ of the largest gap there are countably infinitely
many admissible generators, all quadratic.

## Replay

```sh
set -eo pipefail
n=research/2026-12-28-conjugates
python3 -BS "$n/examples.py" | diff -u "$n/examples.json" -
```

The script solves the positive period fixed-point equation, removes
square factors, applies each head from right to left by taking
reciprocals in the quadratic field, and adds the two rational parts
to 3. In [the result](examples.json), `mean` denotes the normalized
trace. The other coefficients multiply square roots of the indicated
integers. The script also checks an enclosure against the identifying
decimal and, for the ranked gaps, compares the algebraic coefficients
exactly to the earlier record. An initially mistyped identifying
decimal for rank 4 failed the enclosure check and was corrected
from that record. No decision uses a decimal as an exact endpoint.

For the second gap near 4.52 the exact input is the first pair
printed by `node research/2026-11-23-right-of-452/maximal-gap.mjs`.
This note uses the existing gap proofs. The arithmetic check neither
reruns their exclusion searches nor proves maximality from the arms
alone.
