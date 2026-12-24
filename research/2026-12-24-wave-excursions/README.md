# Synchronized excursions: two compact strictly larger safe SFTs (2026-12-24)

**Structural background results only, not a spectral interval proof.**
This extends the 13-ban nine-local reversal-symmetric background obtained
by synchronized A/B switching. Its exact cap is
B=(38327−1241√10)/7982≈4.310024232489481.

The earlier 13-ban SFT is contained in each background here, strictly.
We add a finite directed excursion from the recurrent all-2 hub back to
itself, leaving the original graph and all original moves in place.
A paired reversed excursion is added as well; safety is checked on *all*
central edges in the resulting recurrent graph, not just the bridge or
its interior. Then take the short reversal-symmetric finite-type envelope:
keep a minimal absent word and its reverse only when both are absent from
the excursion graph. Thus the envelope still contains the excursion graph.
A separate exact all-edge cap proof is required on this larger SFT.

Two particularly compact outcomes:

| variant | hub→hub excursions | max ban length / #bans | recurrent DFA states / edges | strict witness absent old background | exact cap |
|---|---|---|---|---|---|
| 33 | `22121131212322`, `22321213112122` | 9 / 19 | 66 / 154 | `21131212` | (1402196390−269621√10)/325041723≈4.311273520830394 |
| 72 | `2221121311222`, `2221131211222` | 10 / 19 | 68 / 156 | `211213112` | B≈4.310024232489481 |

The 19 forbidden words are in `receipts/compact-33.json` and
`receipts/compact-72.json`. Product-subset BFS checks entire old language
and excursion language are contained, at all lengths. Exactly two edges
in each new graph attain its cap (reversal pair); every other edge has
100-digit exact rational upper bound below the periodic cap lower bound.
For variant 33, the exact cap-attaining arms are
`112113121233(1323)^infinity` and `121233(1323)^infinity` at central digit 3.
For variant 72 they are unchanged from B: `121133(1323)^infinity` and
`112313(2313)^infinity` at central digit 3.

The independent raw literal-context graph audit (no primary Language class,
no greedy-extrema code) verifies all 19 new bans are absent from the old
background, the strict separating word occurs only in the new background,
and the reversal set equality. Exact rational interval DP at depth24
checks the full raw graphs: 5805 vertices/16958 edges for variant33 and
16956 vertices/49539 edges for variant72. Both are safely below the existing
connected endpoint 4.311899782449943131. This is independent safety evidence;
exact cap equality is established by the periodic tie proof above.

## Candidate entrances (not closed tables)

Both charts use W80,D192,T64, scale2.42,memory1, group23+12. Variant72 uses
69 grouped states. A chart for variant33 has these independently checked
candidate physical entries at guard threshold4.3113:

- 11111/1231, row17723:147, [4.311877005794898276618038,4.311908578995109032882752]
- 111111/123, row420773:143, [4.311881148170395556781884,4.311910176570078276694618]
- 1212/112111, row23556:151, [4.311881327889402317522739,4.311901300714818765201735]

Variant72 (guard4.3101) admits the same three physical bands as the smaller
13-ban chart, at row99788:120,99541:44,110779:144. Its best potential
left gain is 7.08587e−5, not proved yet. The two independent existing
Python and Node finite-guard programs passed all six entries (radius24).
The charts have larger allowed languages; a closed successor table may
or may not become easier. See `guarded-roots.json` for exact rational
bindings and ratio bounds. No claim is made for all possible entrances.

## Reproduction

`bash replay.sh /path/to/Berstein /path/to/output` uses baseline commit
`3c82124eead8affc6c7fa13caae1c7f4ddbef746` or successors retaining the same
`language.py`, `chart.py`, `verify.py` and finite guards. Requires Python3
and Node. Source files are copied into output; tracked originals remain
untouched. The script reconstructs the minimal absent word envelopes from
the fixed excursions, then compares exact cap, inclusion, independent
raw DP, chart-bound and guard receipts. All cap and guard inequalities
are exact rational except presentation decimals and non-proof candidate
prefilters.
