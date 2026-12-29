# Provenance and replay

29 December 2026 UTC. Base `37214f60ba47f33765cc1c0b861ae336ba1defe8`.
Read-only upstream `3d149dc34f94e67fee0bd2a9a51642a9ba8fd537` unchanged.
Standard-library Python 3.12.2. Single-process finite graph tests.
CPU times below are user + system seconds, followed by the CPU cap.

## Reproduction

```sh
set -eo pipefail
d=research/2026-12-29-smaller
for m in limits classify compile_paths repeat symmetric; do
    (ulimit -t 12; time python3 -BS "$d/$m.py" | cmp - "$d/$m.json")
done
```

All matched, respectively .99+.02, 3.48+.04, .66+.02, .75+.02 and
.74+.03. All proofs work directly on the digits. The frozen reference
for A and B was the main-branch tree at
`8afa8e1fe8d5c8646bf1c1f125b6324d1f70fccf`. Read only the records.

* [R13 bans and seven stems](https://github.com/K-Yamada-2002/Berstein/tree/8afa8e1fe8d5c8646bf1c1f125b6324d1f70fccf/research/2026-12-28-r13-closed)
  give `language.json` and `roots.json`.
* [Directed restrictions](https://github.com/K-Yamada-2002/Berstein/tree/8afa8e1fe8d5c8646bf1c1f125b6324d1f70fccf/research/2026-12-29-r13-context-restriction)
  give the concatenated `literal_bans` fields of `r13-literal-A.json`
  and `r13-literal-B.json` and the `pair` fields of `roots` in
  `r13-B-round2-root-audit.json`. The latter eleven pairs are used
  even though their covering test was conditional.
* In [families.py](families.py) these five lists are `R13`, `ROOTS[12:19]`,
  `A`, `B` and `ROOTS[1:12]`. Matched the digit lists, in order
  (.01+.01/3). Added the [usual entrance](../2026-12-29-window/README.md)
  first and `112121 / 12133` as another test at the end.
  None of the external table or proof software was executed.
* The [earlier sorrel and tansy trials](../2026-12-20-width/dual-pilots.md)
  had already examined the height near 4.308910862818. The new results
  deal with simultaneous inclusion, the exact price of a finite memory
  bound and the infinite family of extremal words. No pruning trial
  has been repeated here.

## How the candidates were chosen

Short pilots below used `(ulimit -t C; time python3 -BS script.py)`
or the same with a script on standard input, in ignored `work/smaller`.
The approximate peak suggested some of the requests to check exactly.
It used the paths reader for the greedy tails, took the preperiod
and 90 more digits, and used floor divisions with unit $10^{34}$.
Every conclusion has a separate exact test above.

* `reader.special(k)` and `eight.possible(k)` for 1 through 8,
  .78+.04/7. First minimal missing word lists for the two path rules,
  the three rules and both shortened to seven digits, using
  `G.machine` from the all-2 state, .57+.04/6.
* `ceiling.py` deleted each additional A, B and P3 word in turn
  after R13, comparing with H alone, .84+.04/6. Greedy deletion
  in reverse order .87+.02/6. Checked predecessors in `reader.ADJ`
  .57+.02/7, .56+.04/5 and .55+.03/5. `variants.py` tested all
  15 nonempty subsets of the direct predecessors of 21 while
  keeping the rules at 17, .80+.05/5.
* One-digit extensions at A without its second word, B without
  the first three, and the first six of P3, 1.34+.04/7.
  `exp.py` tested single-slot extensions on both ends with up to
  120 options of length up to 24, then simultaneous products for B and A,
  2.91+.04/12. `entrance.py` tried all 20 pairs for A, A1, A2, B,
  B1, P3 and P31, 2.34+.07/9. Discarded the preliminary fixed-position
  calculation due to parity. The retained program forces both
  prefixes before any choice.
* Repeated extension with the other slots original for A, B, P3,
  length 27 and 85 options, 3.36+.04/9. Incidence .72+.04/6.
  P2, its first five, and the last three B slots 2.06+.03/6.
  Joint check with four P2 slots, P21 and P31 .60+.03/5.
  Path lists .57+.03/5. `maxima.expression` .04+.03/4.
  Preliminary limits .86+.04/9, summary .01+.01/3 and
  classification 2.74+.05/16, summary .01+.01/4.
* Joint C, its one-slot deletions and the single A word `WF`,
  .62+.04/5. `both.py` tried the repeated A obstruction.
  Stopped on the two-direction test (.68+.04/5, .52+.02/5).
  The all-2 state needs to remember the first 2 of a possible
  marker. Fixed that, .58+.02/5. Path test for C .56+.03/5.
  Extension product C, omit the extra R13 words for A, 1.61+.04/7.
  C1 and the two continuations of the A peak .70+.04/6.
* Finite truncations zero through five .63+.02/6. Decisive edges
  and first six digits .78+.04/5. Two period matrices and initial
  four digits .57+.04/4. Minimal missing factors through length 22
  of the union and through length 11 for the individual height
  tests .83+.04/6. Individual forbidden bases .59+.04/6.
  Generation of `limits` 1.31+.05/8, `classify` 3.22+.03/12,
  `compile_paths` .82+.07/7. Short graph, first test stopped when
  treating a suffix label as a prescribed path from the hub
  (.64+.04/5). Used the actual vertex instead, .56+.04/5.
  Cutoffs 1 through 9 .81+.05/6. `repeat` .66+.04/7.
  Summary of counters .02+.01/4.
* Compared chart sizes with no extra splits and with the Hazel
  splits and the 23 option on H, D, A1, A2, R13, C1, P21
  (.93+.05/6). D has 39 ordinary and ten terminal states with
  the extra splits. `exp.py` tried extending the two additional
  words of D and of the symmetric version (.72+.04/6).
  Path origins and missing words .58+.04/6. Freeing one predecessor
  or successor of `321131211` and `112131123` .77+.02/5.
  These last two bans give the same language as T over H
  (.93+.04/6), since the additional 1 on each is forced.
* T with one and two marker lengths .73+.03/6. `inv.py` tested
  four repetitions and the two orientations .79+.05/5, early
  crossings .69+.03/5 and prefix alternatives .85+.04/5.
  Replaced the tentative unconstrained tail estimate with an exact
  forced-prefix test in `inv2.py` .67+.04/5.
  Directed cylinders .90+.05/6. First joint automaton check stopped
  on missing import `arms` .58+.04/6, then .57+.02/6. Length 7
  changes under reversal, length 8 agrees (.57+.04/6). Included
  both cases in the checker, .80+.03/6. Checked the modified
  connector code against all directed bounds .88+.03/6.
  Added all four products in `symmetric` .67+.03/6.

Next question. Can any of C1, P21 or the 77-state presentation
retain a full interval after the physical roots and recursive cover
are checked? The limits in this directory settle only the guards
and the specified individual heights. No new registry entries.
