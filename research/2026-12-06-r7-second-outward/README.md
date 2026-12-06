# A second outward restriction below the #52 bound

Define
```
eta = 64728629392541447267/29600418085663838287
      - 2 sqrt(10)/21465132766978853 + 6 sqrt(252590)/1379
    = 4.37347661735499991260750610219233428...
```
This certificate proves `[eta, 4.37347684] ⊆ L_3 ∩ M_3`. Its upper
endpoint lies strictly above the #52 lower bound, so it extends the
certified connected interval on the left by about 8.60e-8. This is
an explicit inclusion, not the exact left endpoint of a component.

## Same coordinate atlas, a rarer additional restriction

Keep the marked prefixes 11133 / 12132 and the eight outward words
from #51/#52. Add only **31113121212131113121212** (23 digits), in the
same outward order on each separate arm. The original suffix spec
keeps the algebraic labels, transition shapes, ratio cuts and elementary
bands of the existing 60-state base atlas fixed. The new filter has
110 one-sided states. The projection onto #52 loses 234 legal state
transitions; its extra contexts duplicate some rows, so row counts
of the old and new graphs are not directly comparable. A shorter
11-digit control lost substantially more supported continuations.
The projected mask is only a search starting point.

The final immutable mask has 7,130,815 adopted rows across all
12,100 geometries. `verification.json` records the complete
independent exact stock replay. `entry.json` binds the same mask
to the physical root, exact real-band endpoints, bin and 32-way atom.
The lower rational of that *physical* chart is strictly below eta.
No change to the pinned upstream source, and no Lean coverage claim
for this new interval.

## Uniform noncentral bound and the Lagrange witness

At the rational `LO` in `exact-thresholds.txt`, strictly below
eta, two independent radius-24 exhaustions pass all 48 near shifts
and leave exactly one bulk window. Their unseen tails are unrestricted
ternary tails. The exceptional window's two alternating greedy
extrema are evaluated by the periodic continuant matrices in
`proof-exact.json`. Their sum plus the marked digit is eta;
`src/check-exact-cap.mjs` independently verifies the greedy rays
and the exact rational and radical terms.

Neither optimizing ray contains `33` or `23121`. If an inward tail
from that window reaches the mark, its own arm contains one of those
motifs before crossing it, according to whether it is the left
or right fixed prefix. The first differing digit is therefore
already inside the region obeying the applicable outward rule
or its reflection. The maximizing comparison up to that difference
is valid; it does not assume a forbidden-word condition across
the mark. Reflection interchanges the two arms without changing
the local height. Thus every noncentral height is at most eta.

For the one-sided Perron construction, concatenate longer and
longer centered patches using the audited finite outward pads and
growing all-2 separators. A local limit at bounded distance from a
mark is a position of the realized two-sided word. An accumulation
window moving away from marks sees one directional zone and its
legal pad, or all 2s; it never sees both zones at a fixed length
as the separators grow. The former obeys the corresponding bulk
bound, and the latter has a smaller height. It does not require
a global ban across seams. The marked copies converge to the
center value, giving L as in #51/#52. The independently checked
recursion and bounded ratios make both prefixes grow and realize
each point of the asserted interval; checked entry alone is not
enough.

## Replay

From the pinned checkout:
```sh
bash research/2026-12-06-r7-second-outward/verify.sh
```
Use `--local-only` to reconstruct the graph and mask and replay
all analytic finite inputs without the complete successor audit.
`AUDIT_WORKDIR` retains outputs. The 108,803,200-byte mask is
base64 over its raw xz payload, not the earlier bitmap-container
encoding. Hashes independently bind the graph, its JSON semantic
input, the fixed mask and the stock auditor source.

## Periodic values just below eta (independent of successor closure)

Take A_n and B_m to be the two maximizing outward words from
`proof-exact.json`, terminating after n and m complete periods,
respectively. For every n ≥ 15 and m ≥ 6, repeat the chronological word
`(2)^71 reverse(A_n) 3 B_m`. Its sole exceptional 49-letter window
is centered at the marked 3, and the finite-prefix lower bound there
exceeds LO. The fixed separator and both repeated runs are each longer
than 49. The base scan plus the rotational scans in the two repeated
blocks therefore cover every cyclic window at every larger pair of
repeat counts: extending a run adds only its internal period windows
and does not change the boundaries' phases. Both outward tails of
the periodic word encounter `22`, absent from the two exact maximizing
rays. The peak is strictly below eta, and prefix contraction makes it
converge to eta as both counts increase. These periodic maxima give
values in both spectra. No open gap abuts eta on the left, but
this alone does not extend the certified interval further.
