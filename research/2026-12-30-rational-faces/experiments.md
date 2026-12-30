# Computation record

30 December 2026 UTC. Source `8e5cfce3ec12dab67afd1f99eedc88499c64a0bd`
and the unchanged upstream pin `3d149dc34f94e67fee0bd2a9a51642a9ba8fd537`.
The first observations used the [centers](../2026-12-30-centers/README.md)
scripts before they were committed, on `b62634e3049466455026e6afaaf207a6b84dc408`.
All runs here used one local Python process with assertions. No interval
registry or figure changes.

## Reconnaissance

The following bounded observations motivated the proof. The temporary
scripts are not inputs to it. They ran with `python3 -BS`, using the
imports in [the replay](faces.py) and the local experiment directories.
Times are user plus system CPU seconds, followed by the CPU cap.

* `work/alt-centers/rtest.py` tested finite words of length at most
  six reaching the specified cycle state, omitting final period copies.
  It looked for opposite-side simultaneous conjugate contacts compatible
  with a separated corner in cycle coordinates. The ratio was the
  negative ratio of the two conjugate displacements, with a height
  cap of 260 and bounds $4.38,2.29\lambda$, width cutoff $10^{-9}$
  and tolerance $10^{-11}$. The empty word encountered a pole
  (0.10+0.02/7). Excluding empty words gave $23\cdot33$ cases at A
  and $66\cdot92$ at B with no candidate (0.20+0.01/7).
* Parity counts through eight (0.15+0.01/5) and reverse hulls
  after 65 iterations (0.11+0.01/5) suggested the conjugate rule.
  A first endpoint scan lacked a model import (0.10+0.02/5),
  then ran to nine (0.15+0.01/5). A short list through eight
  (0.13+0.01/4) retained the two nonempty exceptions.
  A first minimum .32776 (0.14+0.02/4) **missed shortened words**
  and is discarded.
* `work/rational-faces/scan.py` closed the states backwards under
  the period and checked lengths through eight (0.26+0.03/5).
  Minima through seven (0.19+0.02/6, 0.13+0.02/4) suggested the
  two thresholds. Floating probes of seven-letter suffixes,
  conjugate values and affine maps (0.17+0.02/5, 0.14+0.04/5,
  0.20+0.02/5), the first distances (0.12+0.01/5), and intersections
  of lines (0.14+0.02/5, 0.15+0.02/4) were preliminary.
  Rational reconstruction of table entries (0.14+0.01/4)
  was replaced by exact substitution.

## Authoritative replay

Run the [command](README.md#再現). The depth is seven for the suffix
induction and six for words from the root, with the two cycle states
of each graph closed backwards as described in [the proof](corners.md).
The period table uses rational arithmetic. All comparisons, including
the strict half-unit cutoff for the $16\cdot4$ pairs and the
496 unordered comparisons of lines, use [outward intervals](../2026-12-30-centers/boxes.py).
The two graphs give identical lists. In [lines.json](lines.json)
each row of `lines` gives $\lfloor 10^{32}d\rfloor$ as text and
the two endpoint descriptions (period index, shortened word).
The other entries are the counts in the proof.

A preliminary request for 32 floors of coordinates in addition to
norms failed on a rounding boundary (0.16+0.03/10), so it was replaced
by raw enclosures (0.27+0.02/10). Only the norms need decimal output.
Disjointness and the reduced output passed (0.26+0.02/9,
0.24+0.01/9), then the exact table check passed with byte-identical
output (0.26+0.02/10). SHA-256 of the output is
`6d5a12280887f34b658558334412eca87b179f98a97ca2f7d0485816a72ef3d4`.

The next question is whether vertices in just one of these fields
can approach the identity. The finite tests here concern conjugation,
not an interval inclusion or a uniform lower bound on vertex distances.
