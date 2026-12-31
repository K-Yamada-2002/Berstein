# The two seven-block extensions coincide; the mixed sofic candidate is eight-local

31 December 2026. A short follow-up to the [protected-core and switch
classification](../2026-12-31-short-context-extensions/README.md).
These are exact finite-language theorems with safe height bounds,
not spectral interval inclusions.

## 1. A second complete seven-block extension classification

Protect the 671-six-block candidate of sharp cap
4.299849406470462…, rather than the 677-block candidate used in the
previous result. Its protected seven-block core has 1,959 actual
words and there are 119 optional nonprotected reversal orbits.
The initial 990 necessary strict high-word clauses produce two
candidate maximal SCCs; one is unsafe. One additional exact clause
eliminates the unsafe candidate, leaving a unique safe maximal
extension at cap 4.31. The independent seven-block C++ replay matches
all 991 clauses, and the separate literal dyadic upper bound is valid.
The resulting actual 1,984-word seven-block set is exactly the same
seven-word B7 language already found by extending the 677-block core.
Thus each of the two high-dimension six-block cores has the **same
unique maximal seven-local extension** under the stated cap. This is
not an unrestricted seven-block classification.

## 2. Recover a local presentation from a switch graph

The earlier three-mode all-reset and pair-selective reset graphs
were verified safe and both strictly enlarge B7. Their future-minimized
deterministic presentations each have 33 states. In each graph, form
the unordered distinct-state pair graph; an edge exists when both
states admit the same next digit and their successors remain distinct.
The graph is acyclic, with longest path length six. Therefore every
legal seven-digit suffix determines a unique minimized future state,
and all admissibility is determined by length-eight local words.
The analogous two-mode graph has synchronization memory six, as
already proved by another method.

Independently enumerate every legal length-eight word and its
subword-minimal absent words. Both three-mode graph variants yield
the **same** reversal-symmetric B8 language, with 5,799 actual
length-eight blocks and the thirteen literal bans

```
1313 3131 21312 111312 213111
12131122 12131123 21131212 21131213
21213112 22113121 31213112 32113121
```

A second implementation builds the literal eight-block de Bruijn
graph from these bans, independently checks its all-2 SCC and
replays all digit transitions in the reachable product with each of
the two original deterministic switch graphs. Every one of the 1,986
literal states and every switch state is represented; both products
have exactly 1,986 reachable pairs. Complete next-digit transition
equality proves equality of both bi-infinite languages, not simply
identical block counts. Independent outward dyadic tail bounds over
all literal directed edges give cap <4.307062127506085. The earlier
pressure replay applies to this same language (.682<one-arm dimension<.684).
B8 contains B7 properly. Importantly the more flexible pair-specific
switch policy does not yield a different accepted word language here,
a useful negative comparison of that extra freedom.

For a restriction of R13, B8 requires only the four additional literal
bans `12131122,12131123,22113121,32113121`: the other nine already occur
among R13's thirteen. The intersection is safe below the displayed
B8 cap, but it is not a closed sum cover.

## Replay

From this directory, extract the earlier `source-and-receipts.tar.zst`
from `../2026-12-31-short-context-extensions/` into scratch and use its
`n6/`, `n7/`, `switch/` inputs. Set `old` to the extracted directory and
`prior` to the older short-language classification's n5 folder.

```sh
g++ -O3 -std=c++17 "$old/n7/replay7.cpp" -o /tmp/replay7
python3 "$old/n7/replay_input7.py" n7/n7-extensions-671-4.31.json "$old/n6/maximal-n6-extension-unique.json" | /tmp/replay7 | diff -u n7/replay7-671-4.31.log -
python3 "$prior/cap_dp_independent.py" n7/n7-extensions-671-4.31.json 4.31 | diff -u n7/cap7-671-4.31.json -
python3 - <<'PY'
import json,os
A=json.load(open('n7/n7-extensions-671-4.31.json'))['final'][0]['edges']
B=json.load(open(os.environ['old']+'/n7/n7-extensions-4.31.json'))['final'][0]['edges']
assert A==B
PY
for x in opt01-weighted opt012-weighted pair012; do
  python3 switch/synchronizing.py "$old/switch/$x.graph.json" | diff -u "switch/$x.sync.json" -
done
(cd "$old/switch"; python3 /path/to/this/directory/switch/audit_b8_literal.py /path/to/this/directory/switch/pair012.sync.json opt012-weighted.graph.json pair012.graph.json) | diff -u switch/audit-b8-literal.json -
sha256sum -c SHA256SUMS
```

Export `old` before the short Python equality check. No change to the
interval ledger or Lean status.
