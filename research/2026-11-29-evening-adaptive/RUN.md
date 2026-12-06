# Terminal record for the 22 JST research round

First chart computation: 2026-11-29 12:59:52 UTC. The original
palindrome restoration began at 13:00:48 UTC; its follow-up final
deletion result was reached around 13:55 UTC. Independent replay
began immediately on the final fixed mask, beyond the search window.
The search logs report per-process elapsed time, including unavoidable
concurrency; these times overlap and must not be added. Explored
isolated guards, finite-state rasters, exact input semantics, one-step
and deeper dependency checks, sharper partitions, and a separate
mixed-language product. This draft does not replace the independent
verification or final registry.

| Chart | Complete passes | Surviving atoms | Last removals |
|---|---:|---:|---:|
| Alternate short, coarse, from all | 9 | 699,124 | 478,153 |
| Alternate short, doubled ratio bins (from coarse pass 2) | 5 | 3,281,179 | 505,733 |
| Alternate short, 64 thickness atoms (from coarse pass 2) | 5 | 3,809,544 | 379,786 |
| Relaxed alternate, coarse | 7 | 2,989,514 | 332,740 |
| Mixed arms, directed product | 7 | 1,356,615 | see log |
| Palindrome, from independently restored 15 JST terminal | 20 | 23,754,194 | 704 |
| Palindrome, sequential continuation | 3 | 23,754,172 | 0 |

Time-limited searches preserve the last **atomic complete** sweep,
not any partial result. For the three 4.128 charts, the selected late
child states are i) coarse: the exact one-step check at g169 fails;
ii) doubled-ratio: the selected g190 strip fails; iii) 64 thickness
atoms: a separately guarded physical graft g190 passes on all 23
selected half-atoms, but in the subsequent exact dependency search a
deeper loss eliminates its own atom 49. At six total completed
sweeps the normalized surviving-volume counts were 1,857,314 coarse,
1,893,456 doubled ratio (divide raw slots by two), 2,094,665
doubled thickness. This snapshot says nothing about limiting volume
or inclusion. It gives a matched starting mask but the ratio path
uses its own phase-aware search implementation. Finer **thickness**
recovered one half-atom in the fixed local comparison, while the two
ratio halves did not recover the originally failed atoms.

For the relaxed language, a one-graft exact arithmetic and guard
binds the band [4.09999,4.10001] in the early chart. Its 27 original
atoms pass exact immediate replay, but deeper demand loses t30
in g0/bin54. On a later mask 818 physical graft records cover the
same band; one exact local prune round rejects 560 parent atoms
and the next rejects 164, with the physical join still present.
No fixed family. The mixed-arm terminal binds both bands in the
marked coordinate and passes its separate near-center guard.
Independent first-step replay misses g139/bin−13/type29 for the
old slit, and g101/bin−95/types8–9 for the 4.1 crossing.

The final 23,754,172-atom palindrome candidate came from the rare
small deletion tail after the 20th pass (18, then 4, then 0).
Its SHA-256 is
`fa8261bc0b8f3a305010db584f4acea02e12716bbc811fd9fb264985a837a63f`.
The positive discovery flag is not a premise in the proof. The
`final-root-audit.log`, `final-guard20.json` and `final-pad.log`
pin local checks; all 3,600 independent geometry replays must pass
against those same fixed bytes before any interval is announced.
The smaller 20-pass checkpoint in the draft is still a provisional
restart point and is not the final mask.

## Exhaustive follow-up for three-letter bans

An independently checked finite-boundary enumeration confirms the
short-grammar screen for **all** 262,144 reversal-orbit subsets of
ternary length-three words. At exact background cap 4.12 there are
110,848 passing sets, described by 11 inclusion-minimal passes and
18 maximal failures. At 4.1 there are 110,080, 10 and 20. The finite
boundary checker proves each minimum cap and each maximal failure
by exact dyadic enclosures of extremal continuations; monotonicity
fills in the remaining subsets. Re-run
`python src/validate-all-short-boundary.py`. This filter concerns
strictly the uniform fully legal-background strategy, not general
finite exceptions. Two further five-orbit witnesses in the previous
slit passed a separate radius-24 guard and are worth sampling in a
future research slot; they are spectral points, not intervals.
