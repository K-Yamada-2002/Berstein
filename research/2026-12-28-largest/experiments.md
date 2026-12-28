# Discovery and verification

Work on 2026-12-28 JST based on Berstein
`059863d02e615e295385b358ceddd7451b84454d`. The submodule remains at
`3d149dc34f94e67fee0bd2a9a51642a9ba8fd537` and is unused. The question
and the two reference gaps were taken from
[Erazo, Matheus and Moreira, arXiv 2611.27731v1, pp. 3–4](https://arxiv.org/pdf/2611.27731#page=4).
No priority claim for the other two gaps is needed.

### Exploratory runs

These were bounded local scripts in `work/hinge`. The data that need
checking are retained here. Candidate selection and discovery code are
not part of the verifier.

```sh
h=work/hinge
python3 -BS "$h/bchain.py" 5 4
python3 -BS "$h/rangeB.py" .00001598 bper54
python3 -BS "$h/rangeC.py" .00001598 periods.all
python3 -BS "$h/rangeC.py" .00000995 periods.all
python3 -BS "$h/rangeD.py" .00000998 periods.v2
python3 -BS "$h/minban.py"
```

* Start with the radius-five central test for $[4.52098,4.5285]$, up
  to reflection. Append 0 to 4 arbitrary letters from 1 to 4 to each
  of 452 survivors. Discard cyclic factors `14`, `41`, `24`, `42`.
  A floating evaluation of the trace formula and rotation minimum
  gave 33,909 distinct estimates in $(4.52097,4.5282)$. For the short
  certificate keep only lengths through 13 and choose the farthest
  advance up to 0.00021995 from 4.521265, repeating until within a
  step of 4.528. Store minimum rotations up to reversal.
* Extend to the left via $[4.5199,4.52104]$, radius 5, bridges of length
  0 to 3. In intervals between successive estimates larger than the
  trial step, repeat the central test at radius 7, 8 or 9, two passes
  per radius, at most 1,100 rows before stopping a depth expansion.
  Try bridges of length at most 4, discarding also `343` and `31313`.
  Stop a pass after about 130,000 variants or move on from a particular
  hole after finding two single insertions that split it sufficiently.
* Removing only the two previously reported gaps left the obstacle at
  4.521338… (rank 2). Adding that exclusion gave a 521-word certificate
  at trial spacing 0.00001598. At 0.00000995 the gap at 4.521294…
  (rank 4) remained. With all four removed the greedy spacing
  0.00000998 selected 847 words of length at most 19. The working
  pools had 39,084 and 39,264 entries. Discovery thresholds and the
  partial word searches impose no exclusions on the real spectra.
* For endpoint hypotheses, generate forbidden factors using lower
  bounds on windows of radius through 7. Choose alternating extremal
  continuations and remove unnecessary factors greedily, longest first.
  The two final lists have 15 words each. All lower bounds, the
  exact infinite extremal tails, and all competing positions are
  verified again. The separate oriented search in Node avoids the
  lists and instead tests first deviations locally.

### Replay status

The [four commands](README.md#independent-calculation-and-replay)
passed with Python 3.12.2 and Node 26.6.0. `order.py --dump` generates
[order.json](order.json). The claims for $[4.52,4.528]$ use only these
small checks and the classical symbolic characterization. Extending
down to 4.1 uses the separate finite-width result. The next main
question is whether a zero-error interval proof reaches 4.1. The
smaller gaps outside the target and the extent of the components
between the four ranked gaps are also unresolved here.
