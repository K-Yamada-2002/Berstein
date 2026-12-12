# Counting the gaps above two width thresholds

**Computer-assisted result, 2026-12-13.** For either classical spectrum
$S=M$ or $S=L$, count the connected components of $\mathbb R\setminus S$
whose endpoints lie in the indicated window and whose length is at least
the specified threshold. The components counted for the two spectra
agree exactly, including both endpoints.

| Window | Minimum width | Count | Evidence |
|---|---:|---:|---|
| $[4.08,4.1]$ | $10^{-8}$ | 10 | Both replays below |
| $[4.08,4.52]$ | $10^{-8}$ | 10 | Same replays plus the [December 10 theorem](../2026-12-10-finer-target-gap-width/README.md) |
| $[4.08062975,4.080631]$ | $10^{-10}$ | 17 | First replay below |

More precisely, **every** open subinterval of a listed window disjoint
from $S$ and at least as wide as the threshold lies in one of the gaps
counted there. Thus edge effects do not hide a further disjoint interval
of the specified length. All gaps in the tables lie below 4.1. The
two thresholds give 26 distinct components in total since `g01` occurs
in both lists. The result leaves smaller gaps open and does not decide
Berstein's conjecture.

## Reproduce

From the repository root, use Python 3.10+ with assertions, Node.js 18+
and a C++17 compiler supporting 128-bit integers.

```sh
here=research/2026-12-13-gap-count
python3 -B "$here/verify.py" | diff -u "$here/verification.json" -
python3 -B "$here/bridge.py" | diff -u "$here/bridge.json" -
```

Both commands completed. The first reruns both endpoint proofs, both
spacing audits and the join checks. The second regenerates and verifies
the points between the fine window and 4.1, one shard at a time.
The first command only reads [the bridge manifest](bridge.json).
Neither command repeats the 273,473,242-point computation in the
[December 10 record](../2026-12-10-finer-target-gap-width/result-fine.json).
That earlier result is needed only to extend the upper end to 4.52.

[Search, sources and remaining questions](experiments.md) ·
[Exact checks](verify.py) · [Independent spacing check](spacing.mjs) ·
[Bridge replay](bridge.py) · [Output](verification.json)

## Exact endpoints

An entry `"arms": [[p,q],[r,s]]` in [coarse.json](coarse.json)
or [gaps.json](gaps.json) specifies the **exact** endpoint
$$
3+[0;p,\overline q]+[0;r,\overline s],
$$
with both strings read outwards from the central 3. Here each string
denotes its sequence of digits. The two rational numbers in `collar`
strictly enclose the endpoint. For example the rightmost gap of width
at least $10^{-8}$, `g01`, has left arms
`1233122111(3313) / 2111132132(111323)` and right arms
`1233122(111323) / 211113213212312(231113)`, with parentheses indicating
periods. All printed endpoints and widths below are truncated separately
to 25 decimal places. The comparisons use exact enclosures.

### Width at least $10^{-8}$ in $[4.08,4.52]$

| ID | Left | Right | Width |
|---|---:|---:|---:|
| g102 | 4.0804918709353308332061654 | 4.0804926082097466715808305 | 0.0000007372744158383746650 |
| g101 | 4.0804929686013509224807279 | 4.0804999623589975879307308 | 0.0000069937576466654500029 |
| g108 | 4.0805000222825689005009520 | 4.0805000498174316062583754 | 0.0000000275348627057574234 |
| g103 | 4.0805010260734831158307487 | 4.0805012005124927230658862 | 0.0000001744390096072351374 |
| g107 | 4.0805380414988932189792819 | 4.0805380782207046584342279 | 0.0000000367218114394549459 |
| g109 | 4.0805649255282663987194613 | 4.0805649472728513806284321 | 0.0000000217445849819089708 |
| g106 | 4.0806230604202310299808606 | 4.0806231294829497956215507 | 0.0000000690627187656406901 |
| g105 | 4.0806231644979013166743481 | 4.0806232544937268699490338 | 0.0000000899958255532746857 |
| g104 | 4.0806296333220346998981876 | 4.0806297459497536737634691 | 0.0000001126277189738652815 |
| g01 | 4.0806297662982526571489941 | 4.0806297764197706936303987 | 0.0000000101215180364814046 |

Earlier repository records already identify the gap containing
4.080495 (`g101`, attributed there to Erazo–Matheus–Moreira) and
[`g104`](../2026-11-23-below-4p1-gaps/README.md),
[`g108`](../2026-11-30-gap-4080500/README.md) and
[`g102`, `g103`, `g107`, `g106`, `g105`](../2026-12-09-gap-40806-five/README.md).
We check all ten together, including `g109` and `g01`, and establish
completeness at this scale. We make no claim about priority.

### Width at least $10^{-10}$ in $[4.08062975,4.080631]$

| ID | Left | Right | Width |
|---|---:|---:|---:|
| g16 | 4.0806297648793888202454793 | 4.0806297650060145071896679 | 0.0000000001266256869441885 |
| g01 | 4.0806297662982526571489941 | 4.0806297764197706936303987 | 0.0000000101215180364814046 |
| g07 | 4.0806298134968602081849083 | 4.0806298139037135004956530 | 0.0000000004068532923107447 |
| g12 | 4.0806298660315191563490540 | 4.0806298661600557561667466 | 0.0000000001285365998176925 |
| g03 | 4.0806298789252348841734953 | 4.0806298820876122178862537 | 0.0000000031623773337127583 |
| g13 | 4.0806298859910191811870927 | 4.0806298861216095824992486 | 0.0000000001305904013121558 |
| g14 | 4.0806298875811016532936407 | 4.0806298876890756161746617 | 0.0000000001079739628810210 |
| g02 | 4.0806298878432679212764891 | 4.0806298915322250802014275 | 0.0000000036889571589249383 |
| g05 | 4.0806298970716213716385193 | 4.0806298975767259745414322 | 0.0000000005051046029029129 |
| g10 | 4.0806298977667933655369490 | 4.0806298979380712579299342 | 0.0000000001712778923929852 |
| g06 | 4.0806302889963495679573484 | 4.0806302893733209060116683 | 0.0000000003769713380543199 |
| g04 | 4.0806302894575259795105197 | 4.0806302902210372483823264 | 0.0000000007635112688718067 |
| g18 | 4.0806302913660555937735776 | 4.0806302914668800784852174 | 0.0000000001008244847116398 |
| g09 | 4.0806302933622625339147058 | 4.0806302935985994755943163 | 0.0000000002363369416796104 |
| g15 | 4.0806303018361575851583535 | 4.0806303019392805466938772 | 0.0000000001031229615355236 |
| g08 | 4.0806303020983238531412019 | 4.0806303023752830149217144 | 0.0000000002769591617805125 |
| g11 | 4.0806305300069429372719338 | 4.0806305301989490533229590 | 0.0000000001920061160510252 |

## Proof of each individual gap

1. **Reduction to a marked 3.** Use the Perron heights (digit plus the
   two outward continued fractions). For a Markov value below $22/5$
   all digits are at most 4, so both tails are at least $1/5$,
   excluding the digit 4 as well. Ternary tails are in
   $J=[5/19,19/24]$ by applying the reciprocal maps to the bounds
   $[1/4,4/5]$. A 1 or 2 has height at most $18/5$. Shifting to
   positions whose heights converge to the supremum and taking a
   compactness limit gives a central 3 attaining the proposed value,
   with all competing heights bounded by it. The same reduction works
   for Lagrange values by taking a subsequence realizing the limsup.
   In that case finitely many initial digits disappear in the limit.
2. **Rational interiors.** For the closed interval from the upper end
   of the left collar to the lower end of the right collar, grow both
   outward prefixes by one digit each, trying all nine children.
   Intersect the marked height enclosure from $J$ with the query.
   Discard empty intersections and any branch where the lower height
   of another visible 3 exceeds the upper end of the intersection.
   No realizing word can be discarded. All 26 searches exhaust their
   lists at radii 25 through 29, recorded in file order, coarse first.
3. **From the collars to the exact endpoints.** For each collar compute
   necessary bans through radius seven. Each banned word already has
   a lower height above the collar ceiling for every ternary exterior.
   Retain all candidate prefixes of radius 24 and remove infeasible
   suffix states in the finite ban automaton. In the surviving graph
   the greedy order alternates at each digit because the reciprocal
   maps decrease and the one-digit ranges are disjoint. State and
   parity eventually repeat. Maximizing the two arms independently
   gives an upper bound on the left collar, minimizing them a lower
   bound on the right collar. Every surviving bound is on the required
   side of the stated endpoint. Strict comparisons use disjoint
   enclosures. Ties are identical infinite arm pairs up to reflection,
   checked over the two preperiods and a common period.
4. **Both endpoints are attained.** The stated arms have a strict
   Markov maximum at the mark. The checks use radius 36 and independently
   radius 42 for all other positions, including representatives of
   every eventual periodic phase. Each arm also has a phase where
   cutting to a run of 2s keeps every window at the seam below the
   endpoint. Join increasingly long centered blocks cut at those
   phases with increasingly long runs of 2s. Heights at the marks tend
   to the endpoint. Other windows are bounded by the checked windows
   of the original arms, the seams and the all-2 background. This
   realizes the endpoint as a Lagrange limsup and proves maximality.

The [Python](../2026-12-09-gap-40806-five/verify-new.py) and
[Node](../2026-12-09-gap-40806-five/audit-new.mjs) checkers each
repeat all four steps. They use directed decimal integers and fractions,
and independently 270-bit dyadic intervals. The driver expands the
necessary bans with [core.py](../2026-12-09-gap-40806-five/core.py).
Node independently checks the reason for each ban. Its only source
edit is the final assertion of 26 cases in place of five in a temporary
copy.

## Proof of completeness

For every finite witness word use infinite 2s on both sides. The maximum
over its 3s exceeds $18/5$, so the check of all those sites gives the
actual Markov maximum. Repeating this finite word with runs of 2s of
increasing length realizes the same limsup, by convergence at its finitely
many 3s. Thus every witness belongs to **both** spectra.

Insert the exact endpoints into an increasing list of such witnesses.
The two ends of each listed gap must be consecutive. If every other
step is strictly shorter than the cutoff, any disjoint open interval
of at least that length must be contained in a listed gap. We check
the order and spacings by outward rounding at scale $10^{33}$ and
independently at scale $2^{84}$. The first calculation brackets
$\sqrt{2}-1$ by integer square root, the second applies 48 reciprocal
maps for 2 to $[0,1]$ and uses the raw collars as endpoint enclosures.

* **Fine window.** The 16,719 frozen words in `words.xz.b64.part-*`
  start strictly below 4.08062975 at a value $H$ near 4.080629749883823,
  and end strictly above 4.080631. With 17 pairs of endpoints inserted,
  the largest other step is below $9.950\cdot10^{-11}$. Only `g01`
  meets the coarser cutoff.
* **From 4.08 to $H$.** Regenerate two lists of words with the
  [December 9 finder](../2026-12-09-target-gap-width/point-net.cpp)
  and add 15 words in [fill.txt](fill.txt). Keep 124,307 witnesses
  below $H$ and append $H$ itself. The first point is below 4.08.
  With the nine additional pairs of endpoints, the largest other
  step is below $9.991\cdot10^{-9}$. This chain and the fine chain
  share the point $H$.
* **From 4.08063099 to 4.10000001.** Regenerate 3,873,804 words in
  39 consecutive shards using the same finder. The independent
  [dyadic checker](../2026-12-09-target-gap-width/audit-net.cpp)
  verifies one maximum strictly inside each successive bin of width
  $5\cdot10^{-9}$. Even at shard boundaries every step is strictly
  shorter than $10^{-8}$. At either edge the uncovered length is
  smaller than one bin.
* **To 4.52.** Invoke the earlier strict $2\cdot10^{-9}$ bound in
  $[4.1,4.52]$. Both overlaps with the preceding bridge have length
  $10^{-8}$ and contain verified points. An open interval crossing
  from outside one piece to outside the next would contain the whole
  overlap, which is impossible if it misses the spectrum.

This is a computer-assisted proof with the usual continued-fraction
characterization of the spectra. No Lean formalization is claimed.
