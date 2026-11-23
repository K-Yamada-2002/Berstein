# Selective-seven continuation

This certificate proves **[4.50527928, 4.50963520] ⊂ L ∩ M** with the closed family independently replayed. Its overlap with the merged
[connected interval](../2026-11-22-connected/README.md) gives
**[4.50527928, 4.52] ⊂ L ∩ M**. This does not prove the whole Berstein
conjecture, any gap, or the true left endpoint.

## Proof

* Impose the tail exclusions `31313, 13131, 31213, 1212131, 1312121`
  on digits 1–3. The last two exclusions are reversals. For each
  one-sided tail use the literal longest suffix that is a proper
  prefix of an excluded word, its length parity, and the last two digits.
  The state itself is retained, not just the length of the matching
  suffix. The generator uses length-four successors with the existing
  spine and rational ratio-bin/band conventions. The independent
  semantics checker enumerates legal histories, validates key and
  transition meaning, and independently checks aliases and exact
  numerical geometry in Q(√16770).
* Adopt the frozen Boolean mask, not any intermediate discovery output.
  It has 17,408,512 slots and 11,828,080 adopted rows (stabilized at
  round 38). The independent verifier collectively covers the entire 44² state-pair
  range. The archived report combines completed geometry prefixes from
  the initial time-bounded runs with exact reruns of their missing suffixes;
  the default reproduction uses four uninterrupted partitions. Given the verified closure, the same
  compactness/infinite descent as in the pinned
  [upstream proof](../../upstream/Markov_interior/old/PROOF.md) realizes
  every point in each adopted band's closed interval.
* Use outward root `1211 / 3 / 1311`. The assembled core `112131311`
  contains a fixed `13131` across the marked centre. Our capped
  near-position check allows exceptions only in windows containing that
  centre; the two outward tails and their extension seams still obey
  the tail grammar. Exact rational arithmetic checks
  both root shapes, the ratio enclosure, and the type indices in the
  direct/reflected bins. The joined bands have normalized knot interval
  [1/32, 31/32]. After intersecting with heights above the global
  noncentral bound and taking inward decimal endpoints, the result is
  [4.50527928, 4.50963520].
* The near check treats all marked positions other than the selected
  centre, within distance 25. A length-seven exclusion crossing a
  candidate position needs at most six fixed digits on one side.
  Conditional feasibility and continued-fraction parity give rigorous
  upper brackets for both tails, including legal infinite completion
  by `2` padding. Farther away the 25+1+25 local window excludes the
  distinguished centre; compare against the fully legal language by
  padding with `2`s. The two continued-fraction errors total at most
  2/F₂₆². The resulting global noncentral bound is
  4.505279273840648, rounded **upward**, strictly below the interval.
  Thus the selected position is the Markov maximum. Equality of
  interiors of M and L, and closedness of L, give the same closed
  interval in L ([Matheus–Moreira, *Comment. Math. Helv.* 95, Cor. 1.5](https://doi.org/10.4171/CMH/498)).

## Reproduction

Node.js, Python 3, Bash, C++17, and SHA-256 tooling:

```sh
git submodule update --init upstream
bash research/2026-11-23-selective-seven/verify.sh
```

The quick mode (`--quick`) regenerates the exact inputs and checks all
parts except independent C++ closure. The default run also requires all
1936 geometries to pass, with the correct total adopted count. The
compressed mask is bit-packed LSB first, XZ compressed, and Base64
armoured; the replay checks the SHA-256 of the reconstructed Boolean
mask, geometry DAT and metadata. No Sage or dense discovery needed.
This certificate does not depend on the separate right-end Draft PR #3.
