# Direct finite-window safe languages between 4.235 and 4.249

2026-12-25 JST, pinned main 688bf3a709898625e204203ef38fb0f0be33118f.
**Strict background-language expansions, not a new spectral interval**.

Use the invariant ternary CF interval J=[1/4,4/5]. Start at central
digit 3. Recursively extend the side with greater current tail hull
width, up to radius R on both sides. If exact outward Perron upper
bound is <= cap, that family of tails needs no exclusion. If lower
bound exceeds cap or both side lengths have reached R and upper
still exceeds cap, forbid the whole centered word and its reverse.
Baseline 1313 and 3131 retained. Any word containing a shorter ban
can be deleted from the forbidden list. The final finite audit
uses different traversal order (alternating arm lengths) and exact
rational tail interval folds: each legal centered window stops
before radius R at a safe upper; all non-3 centers <= 2+2(4/5)<4.
This establishes a uniform cap for every allowed bi-infinite tape.
The procedure does not claim all possibly safe words are retained.

Independently rebuild raw proper-prefix DFA from literal bans,
trim to vertices with both incoming and outgoing edges in the core,
verify all live vertices accessible from and returnable to the all-2
hub. To test language inclusion, search every candidate-forbidden
word from every live source state of the other language; a legal path
staying in the live core is an actual occurrence, not merely a legal
finite word. The separate periodic witness is constructed by a path
from the all-2 hub, this occurrence and a path returning to the hub;
finite repetition checks every cyclic word against the candidate bans.

The two most useful strict expansions:
* safe-4.235-r5 (11 bans, max length 11, 35 raw live states):
  includes the entire actual five-ban golden-guard language, and has
  actual periodic witness 311111113111132 forbidden by old F5.
  All noncentral positions are bounded by **the same rational
  bound 326/77 = 4.233766233...** as the existing golden-guard proof
  (not an assertion that either bound is attained).
* safe-4.249-r5 (29 bans, max length 11, 67 live raw states):
  includes entire actual CP26 language and has periodic witness
  1111131111311122 outside CP26. Uniform cap 12593/2964
  (4.248650472334683...), below 4.249.
  The stricter 4.245-radius-6 candidate also strictly contains CP26,
  with a directly checked safe upper 6775/1596.

Some syntax-only differences vanish when bi-extendibility is required:
4.249-radius4 and 4.245-radius4 have the same actual live language as
CP26 (exact in both directions). This avoids claiming false extensions
merely because a syntactically allowed word lacks an infinite context.
The nine candidates compared in live-audit.json include exact cyclic
witnesses and caps, and live graph sizes/return connector lengths.

The two indicated radius5 graphs have fully checked branch-clock
presentations with narrow invariant past shape intervals from the
published full_clock_post generator (same language, depth3/digit8).
They are search inputs, not evidence of interval filling.

Replay:
    python3 -B live_audit.py safe-4.249-r3.json safe-4.249-r4.json safe-4.249-r5.json safe-4.249-r6.json safe-4.245-r4.json safe-4.245-r6.json safe-4.235-r4.json safe-4.235-r5.json safe-4.235-r6.json | cmp - live-audit.json
    python3 -B full_clock_language_audit.py max235-r5.graph.json max235-r5.graph
    python3 -B full_clock_language_audit.py max249-r5.graph.json max249-r5.graph
    python3 -B - <<'PY'
    import json,macro_exact
    for f in ('max235-r5','max249-r5'):
        S,R=macro_exact.readgraph(f+'.graph',json.load(open(f+'.graph.json'))['bans'])
        print(json.dumps({'graph':f,**R}))
    PY
The exact live audit took <1s; both graph audits together <2s.
Discovery: python3 -B synthesize_safe.py 4.249,4.247,4.245,4.235 3,4,5,6
(recreates candidate JSONs, independent of live-graph correctness).
