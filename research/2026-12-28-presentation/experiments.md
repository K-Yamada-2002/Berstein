# Search log, distinct from the proofs

Base `d74f18d939a38edcf6bb8acdbcd5ff907ddc9152`. Temporary C++20
helpers in `work/components`, GCC 14.2 `-O3`. The names of local
probes below document the parameters to avoid repeating them.
No result on this page is used as a proof. The complete replacements
are [pairs.py](pairs.py), [pairs.cpp](pairs.cpp) and the
[alternative sweep](direct.cpp). All probes were bounded,
on one core, with no change to the pinned upstream.

### Geometric and varying scales

Chart inputs `all1`, `one1`, `low1` were made by
`work/hinge/chartin.py` from [Chart](../2026-12-20-width/chart.py),
memory 1, no grouping or split. Respectively no bans, `131`, and
`131 2132 2312 2313 3132`. Use state 0 and the midpoint past.
Truncate the continued-fraction hulls when width reaches the
requested small threshold. From fine to coarse, merge through
gaps up to $x$ and reject components of insufficient width,
retaining the hulls of the others.

* `right MODEL 1e-7 0 1 0` tested 72 steps $b=.025,.05,\ldots,1.8$,
  successive scales on the same axis in ratio $\exp b$, the
  opposite in ratio $\exp(b/2)$. Require width at least
  $x\exp(b/2)$ after merging. All lists emptied at or before
  $x=4.5714\cdot10^{-5},6.1868\cdot10^{-6},5.7397\cdot10^{-6}$
  respectively. An initial `scan` used $x\exp(-b/2)$ instead, a
  weaker test. Its survivors were discarded.
* `color MODEL 1e-5 65000 0` on `all1,one1` used common thresholds
  $z\exp(ib)$ with $b=.32,.25,.20,.18,.15,.12,.095,.07,.05$.
  At least one axis has to retain minimum width at that threshold.
  Two coarse full-language probes reached .06. The others reached
  the node cap. All inconclusive.
* `stairs MODEL 1e-5 35000 0` used the same steps plus .037 and
  .02, tracking two increasing widths and using the other upper
  threshold for each merge. `front MODEL 1e-5 12000 0` dropped
  states dominated on both lists at the same two grid indices.
  These probes remained inconclusive.

### Pairwise pruning

`point MODEL z R limit factor 0 rounds` tested simultaneous row
and column elimination at a single past and relative scale. At
$R=.85$, limit $.08$, factor 1, $z=.001,.0001,.00004$ and 30 rounds,
the full three-digit input retained over 87 percent of pairs while
the two restricted inputs emptied. Varying $R$ between .37 and 2.3
at cutoff .01 showed the importance of rigorously estimating
exterior distances. `mixed` tested unequal lists at representative
scales $R=.4,1,2$ and $z=.001,.0005,.0003$. Trials of individual
bans and the three-word case used $z=.00025$ through $.0008$,
$R=1$ through 3.4 and factors 1 through 1.12. Some trial graphs
exceeded an early 120-state scratch array and were discarded.
The checked implementation does not read such graphs.

`dpll` tried branching when the pair relation stabilized. On a
diagonal threshold $t$ either all first-side components or all
second-side components must have width at least $t/k$ after
cutting gaps of size $t$ or larger. Split by that alternative,
choosing $t$ to maximize the product of the two deletion counts
on a geometric grid (ratio about 1.025). Example command
`python3 -BS work/components/try.py 400 285 1360 2000 1000 60`
used past shapes .400,.285, relative scale 1.36, width cutoff
1/2000, factor 1, node limit 60. The unrestricted tests at
divisors 500, 1000, 2000 and 4000 all reached the cap. The
three-word case often ended directly when eight more digits
were used to enclose each final hull. No branching heuristic
is needed in the final proof.

In selecting the anchored grid, an exploratory uniform cutoff
without scaling the second exterior bound was discarded. With
the scaled $.2 R_0$ alone three anchored shapes remained at
divisor 9500, second past .285 and ratios .240,.261,.284.
The improved last-3 exterior inequality in [the proof](pairs.md)
allows $.5 R_0$ and resolves these cases.
