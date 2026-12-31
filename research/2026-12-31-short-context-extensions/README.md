# Short-language enlargements by context, and exact switch geometry

31 December 2026. Base `9e90aac272dc7edb2042875b62eaced861c62c2d`.
This is a **computer-assisted classification and safe-background theorem**, not
an interval inclusion, true gap, or Lean verification. The new backgrounds
provide smaller-height candidates for interval constructions. In particular,
a seven-word reversal-symmetric language of memory six has sharp cap

$$B=(11622506-57380\sqrt{10})/2659521=4.3019229808147927367\ldots$$

and one-arm dimension **between .682 and .683**, with exact pressure signs.
Its forbidden words are simply

```
1313 3131 21312 111312 213111 1213112 2113121
```

This is strictly larger than the best previously classified five-block
background at cap 4.31, and every one of the 13 old R13 bans (and all 11
Hazel bans) contains one of these seven words. Consequently this new
language is a restriction of R13/Hazel, so old auxiliary-coordinate
geometry can be reused, with a fresh local-cover proof still necessary.

## 1. Complete five-block classification at cap 4.30 and 4.31

Same scope as the preceding [short-language classification](../2026-12-31-short-language-classification/n5/README.md): reversal-symmetric shifts of
memory at most four containing the full binary shift, restricted to the
all-2 strongly connected component. Exact maximal actual block sets:

| Cap | Number of maximal languages | Maximum 5-block count |
| --- | ---: | ---: |
| 4.30 | 6 | 228 |
| 4.31 | 4 | 228 |

The largest dimension at each threshold occurs in the **224-block**
background with bans `1312,2131,1313,3131` (F4). Its upper height is
4.281744192888376…; exact pressure gives .676<dim<.680. The other three
maxima at 4.31 have dimensions <.674, <.670, and <.666. Every maximum
at 4.30 is contained in a listed maximum at 4.31; the 224-block
background itself is safe at both. This ranks maximal components,
not every proper sublanguage. Number of words alone is not a good
dimension objective (the 228-block backgrounds are worse).

The same necessary-clause method as before enumerates centered high
windows, branches on missing reversal-orbit blocks, canonicalizes
by forward/backward all-2 reachability and prunes dominated masks.
The independent literal C++ replay matches all final masks, and
independent dyadic DP proves every maximal graph safe. The two
classification instances have 519 and 517 clauses including later
refinements, respectively; exact counts and raw witnesses are saved.

## 2. Six-block contextual enlargements

Instead of repeating unrestricted enumeration of written bans, **fix an
entire certified shorter core**. Any permissible six-block extension
contains each actual six-word whose two consecutive five-words belong
to the core. Only the remaining reversal orbits can be removed.
For F4 this leaves just 39 optional orbits, rather than 342 nonbinary
orbits in the unconstrained six-block search. The protected 651 actual
six-words form a strongly connected subgraph, so canonical SCC
pruning cannot remove them.

With this protected F4 core, the complete classification gives:

| Cap | Maximal extension sizes (actual 6-blocks) |
| --- | --- |
| 4.30 | 675, 671 |
| 4.31 | 677, 671 |
| 4.31135 | 677, 671 (same languages) |

Repeating at 4.31 with each of the other three maximal five-block
cores gives one maximal extension each. After identifying identical
actual edge sets, there are precisely three maximal languages in the
union of these **protected-core classes**, not a classification of
six-block languages lacking any such core. The three have these
sharp caps, derived by exact eventual-periodic extremal tails:

| Blocks | Sharp cap (approx.) | Minimal ban representatives (include reverses) | Dimension bound |
| ---: | ---: | --- | --- |
| 677 | 4.3019229808147927 | 1313, 21312, 111312, 211312 | (.680,.681) |
| 671 | 4.2998494064704622 | 1313, 12131, 21312, 111312 | (.6805,.6815) |
| 671 | 4.3070621275060839 | see minimal-bans.json | (.676,.680) |

The two high-dimension 6-block candidates remain incomparable. In
particular it is not the larger block count that gives the best proven
lower dimension bound. The independent C++ checker knows only the
protected orbits and exact high-word clauses, not the discovery search.
The separate cap checker iterates outward dyadic bounds at every
literal state; the symbolic quadratic-cap audit checks all competing
center contexts and all exact ties.

## 3. Seven-block extension and the explanation by mode switching

Fix the 677-block core from Section 2, with its 1,974 protected
seven-words. Only 111 reversal orbits remain optional. At cap 4.31,
there is exactly one maximal extension of this core: the 1,984-block
language displayed at the top. The independent seven-block checker
validates all 715 strict high-word clauses and reconstructs the unique
maximal actual mask. Independent outward cap replay and exact symbolic
quadratic equality check 406,454 legal central contexts, of which
406,452 are strictly smaller than the sharp maximum and two tie.

Dimension is rigorously >.682 and <.683, not just a floating estimate,
using a 1,024-bin exact positive-vector pressure test. The old F4
language is contained in this new language. Its seven literal bans are
also the subword-minimal forbidden list, checked by exhaustive literal
block reconstruction (`minimal-bans.json`).

Why does the extension look like this? Treat the two higher-dimension
six-block languages as two modes. At an appended digit, keep the
current mode unless the resulting five-digit suffix permits reset to
either mode containing that history. Initially allow the all-2 hub
reset. Add reset contexts in increasing continuant order, retaining
one only when exact two-sided height bounding verifies cap <=4.31.
This is a structural change of language (conditional choice of rules),
not merely a deeper search through one language. The final safe graph
permits 228 of the 230 shared histories; the only denied resets are

```
11312  21311
```

In either case adding that reset creates a strict finite high word of
height >=1102/255 >4.31, found independently by rational backward
reciprocal bounds. Exact deterministic-state replay confirms the cap
and all edges. Thus the final reset set is inclusion-maximal in this
particular symmetric all-modes-reset family. It is not a global
optimum over arbitrary symbolic graphs.

Here the two nonreset suffixes cannot be consecutive. The complete
literal language equality check independently enumerates every
six-digit word on the switch graph, verifies that each determines a
unique deterministic state, and compares every next-digit transition
with the seven-block SFT. All 679 six-histories, 234 deterministic
states and 1,984 seven-words agree. This proves equality of the whole
language, not simply matching the number of blocks. It also explains
why the new seven-block candidate contains **both** earlier modes.

## 4. A further safe sofic enlargement, not a spectral assertion

A reset to all three six-block backgrounds is possible at 226 shared
histories (the other six individual resets have independently
verified strict high-word obstructions). A more flexible graph allows
mode-pair-specific switches, at most one such switch per appended
digit. Preserve all the 0<->1 reset edges above; then greedily add
other symmetric switches with exact inner/outer height checks.
The independent deterministic replay gives 240 states, 692 edges,
680 allowed mode-pair switches, and a certified upper cap
4.307062127506084 (rounded up). Its complete finite-state simulation
includes the two-mode graph; it permits two extra seven-words
`1213112` and `2113121`, so the inclusion is strict. Exact pressure
signs give .682<dim<.684. No global maximality among mode-pair graphs
or comparison of its precise dimension with the seven-word language
is claimed. These may be useful alternate backgrounds; no closed sum
cover is yet established for either.

## 5. Exact finite tests and reproducibility

All necessary-clause certificates use rational lower bounds on finite
centered words with free outer tails in [0,1]. The protected-core
restriction is reconstructed directly from the actual shorter block
set, independently of discovery. Branch induction preserves every
safe extension of that core. At termination every maximal set is
independently safe, proving exact classification within that scope.

For pressure, the mesh past ratio r→1/(d+r) and weight (d+r)^(-2s)
are bounded by exact endpoint rational exponent comparisons. The
vectorized implementation uses signed int64 at scale 2^30, checked
bounds below 2^63, and integer floors/ceilings; any floating exponent
proposal is corrected by exact integer powers before using it.
Every positive-vector inequality is exact. Future-equivalent states
are merged only after verifying their full deterministic digit
transition signatures, so no hidden-mode path multiplicity is counted.
The usual graph-directed separated CF-cylinder pressure relation
then gives the stated one-arm dimensions; it does not give an
interval in the sum of two such Cantor sets.

The source and receipt archive contains `n5/`, `n6/`, `n7/`, `switch/`,
`compress_bans.py`, `minimal-bans.json`, and their SHA-256 manifest.
Extract in a scratch directory with `tar --zstd -xf source-and-receipts.tar.zst` and verify the member hashes with `sha256sum -c archive-members.sha256`. The reusable
five-block C++/Python routines are in the earlier classification.
Run these commands from the extracted directory (set `old` to that
pinned repo directory's n5 subfolder):

```sh
old=/path/to/repo/research/2026-12-31-short-language-classification/n5
g++ -O3 -std=c++17 "$old/scc_replay.cpp" -o n5/replay
for t in 4.3 4.31; do
  python3 "$old/scc_replay_input.py" n5/scc-5-5-$t.json n5/refined-$t.json | n5/replay | diff -u n5/replay-$t.log -
  python3 "$old/cap_dp_independent.py" n5/refined-$t.json "$t" | diff -u n5/cap-$t.json -
done
(cd n6; g++ -O3 -std=c++17 replay.cpp -o replay)
for t in 4.3 4.31 4.31135; do
  python3 n6/replay_input.py n6/n6-extensions-$t.json n5/maximal-5-4.31-refined.json | n6/replay | diff -u n6/replay-$t.log -
  python3 "$old/cap_dp_independent.py" n6/n6-extensions-$t.json "$t" | diff -u n6/cap-$t.json -
done
for f in n6/n6-other-*.json; do
  x=${f#n6/n6-}; x=${x%.json}
  python3 n6/replay_input.py "$f" n5/maximal-5-4.31-refined.json | n6/replay | diff -u n6/replay-$x.log -
  python3 "$old/cap_dp_independent.py" "$f" 4.31 | diff -u n6/cap-$x.json -
done
g++ -O3 -std=c++17 n7/replay7.cpp -o n7/replay
python3 n7/replay_input7.py n7/n7-extensions-4.31.json n6/maximal-n6-extension-unique.json | n7/replay | diff -u n7/replay7-4.31.log -
python3 "$old/cap_dp_independent.py" n7/n7-extensions-4.31.json 4.31 | diff -u n7/cap7-4.31.json -
python3 n6/sharp_caps.py n6/maximal-n6-all-protected-431.json | diff -u n6/sharp-n6.json -
python3 n6/sharp_caps.py n7/maximal-n7-extensions-4.31.json | diff -u n7/sharp-n7.json -
python3 switch/equivalence7.py switch/opt01-weighted.graph.json n7/n7-extensions-4.31.json | diff -u switch/equivalence7.json -
python3 switch/audit_switch.py n6/maximal-n6-all-protected-431.json switch/opt01-weighted.receipt.json switch/opt01-weighted.graph.json | diff -u switch/audit01.json -
python3 switch/audit_switch.py n6/maximal-n6-all-protected-431.json switch/opt012-weighted.receipt.json switch/opt012-weighted.graph.json | diff -u switch/audit012.json -
python3 switch/pair_graph.py n6/maximal-n6-all-protected-431.json switch/pair012.receipt.json switch/opt01-weighted.graph.json | diff -u switch/pair012.graph.json -
python3 switch/pair_extra.py switch/pair012.graph.json switch/opt01-weighted.graph.json | diff -u switch/pair-extra.json -
python3 n6/pressure_quotient.py n6/maximal-n6-n7-431.json 1024 120 .68 .6805 .681 .6815 .682 .683
python3 n6/pressure_quotient.py switch/maximal-pair012.json 1024 120 .682 .683 .684 .685 .686
```

No interval registry, figure, upstream or Lean changes.
