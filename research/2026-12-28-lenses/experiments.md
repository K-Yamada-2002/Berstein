# Discovery log

Local scratch tools in `work/lenses`, 28 December. Source base
`e5b865a7d7460e6ad0ab802131e46a21d47df002`, physical entry
selection after `a2b1fca3b0f822f16ee735d91ca42425ef1e78cb`.
All the searches here are floating-point diagnostics. The
[conditional lemma](README.md) and the [physical checks](outside.py)
do not rely on any such results. None of the new searches closed
a table. A missed return gives neither a gap nor a rejection of
all possible tables. Limits, partial rounds and numerical failures
remain unresolved.

## Conditional polytopes

Same inputs and argument order as in
[the preceding calculations](../2026-12-28-weight/README.md).
The one-symbol shape inputs `one1` and `four1` forbid `131`
and `1312,2131,1313,3131` respectively. The `mid1` and `low1`
inputs forbid `1313,3131,21312` and `131,2132,2312,2313,3132`.
All search sources were temporary local derivatives. Command
patterns were as follows, using one process at a time with GCC
14.2 and C++20. The log indices start at zero.

```sh
h=work/hinge
c=work/clock
mw=work/lenses
for prog in ghost past over
do
  sh "$mw/build" "$prog"
done
export TRIM=1e-6 PAD=1e-10 AXIS=7 WORK=8000 BULK=1 CAP=1800 MAP=1 TRIAL=1
for ty in 0 1 2 3
do
  ALT=$ty "$mw/ghost" "$h/one1.in" 32 1.8 256 7 1 .5 "$mw/g$ty" "$h/pt1"
done
ALT=1 TRIM=2e-6 AXIS=8 WORK=10000 CAP=2300 TRIAL=0 "$mw/ghost" "$h/one1.in" 32 1.8 256 8 19 .5 "$mw/a1" "$h/pt1"
unset MAP
export TRIM=2e-6 PAD=1e-10 AXIS=6 WORK=7000 BULK=1 CAP=1900 TRIAL=0 RECALL=2 EXD=1 MORE=7 SHORT=2 TWIN=0 EQUAL=313132
"$mw/past" "$h/one1.in" 28 1.82 210 7 21 .5 "$mw/p1"
for v in -.07 -.21 -.34
do
  TRIAL=1 TRIM=$v BY=7 BEGIN=2 "$mw/over" "$h/one1.in" 27 1.83 202 8 1 .5 "$mw/none"
done
TRIM=-.24 RECALL=1 SHORT=1 MORE=6 BEGIN=2 WORK=4500 "$mw/over" "$h/one1.in" 26 1.82 260 7 17 .5 "$mw/o1"
WORK=3600 RECALL=1 EXD=1 MORE=6 SHORT=1 "$c/long" "$h/four1.in" 29 1.68 216 7 41 .5 "$mw/l4"
```

* `ghost` gives a genuine label more than one choice of reference
  shape, keeping its true predecessors. The older `pt1` is used
  only as an initial mask. Its alternative states cannot serve as
  a proof of a revisable return. Mode 0 has no copies, 1 exchanges
  the reference parameters of labels 2 and 3 in two extra charts,
  and 2 or 3 adds shifts to each current reference, first
  $-.2/{\rm ALT}$, then $+.2/{\rm ALT}$ when present.
  Marks over tested mass were 3477/255280, 2626/576062,
  5137/1021120, 7877/2297520 with no work limits in this
  diagnostic. At CPU budget 65 s, `a1` last reported index 6
  with 18,943 marks and 692 limits. There were numerical bails.
* `past` keeps separate acceptance masks using the preceding
  digit on each arm. After fixing a shadowed local counter,
  the 60 CPU second trial last reported index 11 with 698
  edits and 427 limits.
* `over` changes the chart scale by `1+TRIM` and widens
  the heuristic pruning by $.68$ times the loss in scale.
  At initialization, an extension beyond the upper end is
  tried for final digit 1 or 2 and below the lower end for
  digit 2 or 3. Mode 2 takes the width-weighted average with
  the appropriate signs. With stride 7 the marks were
  304/24396, 547/23088, 694/21870. At CPU budget 52 s,
  `o1` last reported index 15 with 11,607 marks, 377 limits,
  and numerical bails.
* At CPU budget 80 s the `four1` trial `l4` last reported
  index 17 with 34,757 marks, 1,030 limits and 649 bails.
  No completion is inferred from the last saved round.

## Sampling fixed pairs

Temporary `beam.cpp` and derivatives `zone.cpp` and `labels.cpp`
use the midpoint reversed shapes, sample the width ratio at
$\exp(-A(k+.5)/W)$ and subtract attainable child height intervals
to a bounded depth, in double precision. The sample counts
are small even when the fraction of total missing length is tiny.
A cut at a single sampled slope is not a uniform test.

```sh
work/escape/cxx -std=c++20 -O3 -Wno-psabi "$mw/beam.cpp" -o "$mw/beam"
L=.28 R=.16 OFF=1 "$mw/beam" "$h/one1.in" 19 1.17 10 0 5 0
L=.25 R=.21 OFF=70 SHOW=5000 "$mw/labels" "$h/four1.in" 41 1.1 26 0 5 0
```

* The last six arguments are $W,A$, maximum total appended length,
  subdivision plan, its parameter and minimum multiplicity.
  `L,R` trim the ends of the normalized band. `OFF=1` in
  `beam` removes entries using 13. For positive multiplicity
  require that many descendant sums at each height after end
  removal by `TRIM` times combined length. Plan 0 splits the
  wider arm to the given total depth. Plans 1 through 3 stop
  at multiples of individual, mean or smaller initial widths.
  In the first example above with multiplicity 0 through 5,
  missed fractions were approximately .000335, .000332, .000268,
  .000273, .000284, .000543. A variable shadowing issue in the
  initial compilation was corrected before these probes.
* At trims .38,.19, `OFF=1`, $23,1.05,12$, plans 1 through 3,
  parameter .065 and multiplicity 1 through 4, misses remained
  between $.000072$ and $.000113$. At .23,.11 with `TRIM`
  .01 or .14, $15,1.16,10$, plan 0 and parameter 1 through
  4 with multiplicity 2 or 3, misses remained.
* Without multiplicity, test `GM=0,1,2` for unchanged, symmetrized
  on opposing orientations and width-averaged trims. Use 18 bins,
  depths 15, spans 1,1.3,1.6 and trim pairs (.38,.24),(.39,.19),
  (.31,.22),(.26,.21),(.33,.27) with `OFF=1`. Further trials
  used mode 2 at 47 bins, span 1, depth 16 and (.26,.21) or
  (.39,.19). At mode 0, (.24,.21), 56 bins, span 1.16, depth
  20, 139 of 1,008 rows still had losses. Several large ones
  involved two label-1 arms. Floating checks using `work/clock/direct.py`
  on earlier and new missed bands, depths 27 and 21 on 15
  and 11 selected midpoints, found examples with no surviving
  candidates. This comparison has no exclusion status.
* `zone` removes [.315,.425] at smaller width fraction at
  least .346. At (.24,.21), 40 bins, spans .91,.95,.975,1,1.03
  and depths 14,18,21 there are new misses outside this region,
  e.g. near normalized height .786 at span .91 and depth 21.
  A .99 threshold was a control. Also sampled all labels for
  the four inputs at (.25,.21), spans .94,1.12,1.38 with 18
  bins and depth 13.
* `labels` uses a bit mask of dropped labels, in chart order.
  With trims .25,.21, 25 bins, depth 14 and spans .94,1.05,1.15,
  tested `one1` mask 8, `four1` masks 70,102,6, `mid1` mask 0,
  `low1` mask 82. For `four1` mask 70 losses were $.00000480$
  to $.00000755$ of the starting lengths. At 41 bins, span 1.1,
  depths 10,15,20,26, fractions fell from $.000146$ to
  $.000000415$, with 53 of 1,312 samples still missing at 26.
  At 43 bins and depth 21 sampled masks 70,102,103,71,87,110,
  86,78 with spans .9,1.04,1.2,1.36. Mask 102 at .9 still had
  22 of 774 samples with misses despite fraction $.0000000547$.

## Entry selection

`python3 -BS work/lenses/loc.py` tried on each of the 458 old
root pairs, in both orders, one or two fresh digits after each
immutable part, total three or more digits. It sought outer-hull
misses at relative offsets .01,.02,.04,.08,.09,.1,.12,.18,.25,
.3,.5,.7,1 with decimal rounding from 3 to 12 places, opposite
changes on both arms, lexicographic increase on the first and
outer width ratio in $(1/6,6)$. `hi.py` restricted this to offsets
at heights at least 4.378 and two digits on both arms. For
4.401 and 4.412, `bounds.py` intersected the two-step exclusions
with the physical bands. Only the inward rational subintervals
in [outside.py](outside.py) are claimed.

Can a selection using the actual pair of past directions, on a
common interval of ratios, return at all the neighboring slopes
as well as the sampled ones? This remains open in the low models.
