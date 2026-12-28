# Selecting the graph in the intermediate range

28 December 2026, `8782414cf8349f60907d82435cc53de064c1cead`.
The first exploratory scripts used `c3187ef868057f8d2bb41b63c343b5534b7efede`
with the pending changes leading to `8782414`. The [mesh
sources](../2026-12-28-mesh/README.md) are unchanged throughout.
The pin `3d149dc34f94e67fee0bd2a9a51642a9ba8fd537` was unchanged too.
The installed interpreter was Python 3.12.2. All searches and replays
were local, single-process jobs, each with bounded settings.

## Choosing guards

In the previous `fine` and `one` meshes we propagated the inward hulls
from the entries. This gave the upper bounds 4.080473 and 4.216371 used
in the [proof](README.md). The latter leaves too little slack at 4.217
with the original mesh tolerance. We tried changes of the tail graph.

Working scripts were under `fw=work/forms`, and `e=research/2026-12-28-mesh`.
The scripts appearing only in this section were diagnostics, with no role
in the proof. In `python3 -BS "$fw/caps.py"` we included `131` and the
reversal closure of each of the following lists, using 80 hull iterations
from $[0,1]$ to compare the bulk heights.

```text
() (2132) (2313) (2132,2313) (32132)
(23132) (23133) (23133,23132) (23132,23131) (231321)
```

The third list gave about 4.17606, leaving room for entry exceptions.
A depth-12 subdivision by the wider arm in `hull.py`, using the five
forbidden words, left gaps near 4.22128. For the three-word graph
`131,2313,3132` the same preliminary hull test with `11/11` missed
about 4.221309884 to 4.221311998. We screened the second entries
`11/112313`, `11/12`, `111223/112313`, `11/1123132` and
`112313/111223` at depth 11 in `trials.py`. The first was used in
the initial projection. These are bounded hull computations.

## Projection trials

The parameter tuple throughout is (stride, bits, span, number of bands
kept, final index), as in [the original proof](../2026-12-28-mesh/proof.md).
The subwindows start at $4.217+i/1000$ and have length $.001$.
The three command line arguments for each window are
$\lfloor(1217+i)2^{58}/1000\rfloor$,
$\lceil(1218+i)2^{58}/1000\rceil$, and the step budget.
The GCC 14.2 wrapper `t/cxx` supplies C++17 `-O3`, the SDK and linker.

```sh
"$t/cxx" "$e/replay.cpp" -o "$fw/replay"
python3 -BS "$fw/tri.py" tri 24 24 1300000 none
(ulimit -t 232; time "$fw/replay" --wide-first $(cat "$fw/tri.args") < "$fw/tri.dat" > "$fw/tri.raw" 2> "$fw/tri.log")
```

This used the three-word graph, entries `11/11` and `11/112313`,
$(24,4,3,12,24)$ and $B=2\cdot10^{13}+1$. It covered 13 of the
18 windows ($0\le i<18$), exit 2, 89.40 user seconds, 0.45 system
seconds. The approximate first stops in the incomplete windows were
4.2213031171454425, 4.227028065534071, 4.232462624935632,
4.2338488546596 and 4.234684547292016.

`python3 -BS "$fw/pick.py" tri 9` and then the same command with
11 screened stems beginning in `11`, containing no `131` and ending
in `2313` or `3132`, together with `11` itself. For each of the five
stops we tried depth-first subdivision until the two widths summed
to at most $40000/2^{40}$, retaining at most four pairs per point.
The longer screen found the following eight pairs.

```text
11/1111112313   11/11111123132   11/1111122313   11/11111223132
11/111132313    11/1111323132    11/11221323132  11/1123132
```

`t2` used these after the first two entries. A scratch driver `load.cpp`
used the same projector in wide-first mode and saved a working copy of
the grid for exploratory reruns.

```sh
"$t/cxx" "$fw/load.cpp" -o "$fw/load"
(ulimit -t 195; time "$fw/load" "$fw/grid" $(cat "$fw/t2.args") < "$fw/t2.dat" > "$fw/t2.raw" 2> "$fw/t2.log")
```

15 of 18 windows passed. Exit 2, 89.60 user seconds, 0.52 system seconds.
The remaining approximate stops were 4.227028507523014,
4.2339181161182955 and 4.234685622632288.
`pick.py t2 12` gave no additions. A separate bounded search
`look.py t2 23 5` found just the existing first pair in a coarse test.
The initial version required adding a companion entry with a 3 when
testing pairs having none. A depth-44 search with count 9 was interrupted
at the 35 second CPU limit. These outcomes do not exclude any height.

An early guard that classified occurrences using only three surrounding
digits could not certify `11/11111123132` or even `11/1123132`.
We switched to a direct check with the target lower bound and the full
enclosures of the other arm and future tail. In the first 10 windows only
the first two and last entry were used. These three were taken for the
new `tri` certificate.

For comparison `oo` used the `one` graph with its 79 entries on all 18
windows, $(24,4,3,12,32)$, $B=2\cdot10^{15}+1$, budget 1,750,000 per
window, `--wide-first`. The run reached the 260 second CPU limit,
exit 152, 259.35 user seconds and 0.81 system seconds. Twelve windows
reported incomplete progress before the interruption. This trial was
unnecessary after splitting at 4.227, since twice the original inverse
scale suffices there.


## Final runs

Here `fr=research/2026-12-28-forms`. We regenerated both inputs with the
same Python calculations as `forms.source` and compared them and all
command line arguments bytewise or as lists of integers before parsing
the output. The grid was rebuilt from level zero in each run. Both
commands used the unmodified previous `replay.cpp`.

```sh
(ulimit -t 162; time "$fw/replay" --wide-first $(cat "$fw/t3.args") < "$fw/t3.dat" > "$fw/t3.raw" 2> "$fw/t3.log")
(ulimit -t 147; time "$fw/replay" $(cat "$fw/o2.args") < "$fw/o2.dat" > "$fw/o2.raw" 2> "$fw/o2.log")
```

|run|row|$i$|tuple|$B$|budget|steps used|user, system seconds|
|:--|:--|:--|:--|--:|--:|--:|--:|
|t3|tri|0–9|24,4,3,12,24|20000000000001|1300000|484107|79.64, 0.36|
|o2|extra|10–17|24,4,3,12,25|40000000000001|500000|495612|73.68, 0.35|

Both exited 0. The SHA-256 digests of `t3.raw` and `o2.raw` were respectively
`059d5ad05ac15f28249b05d6609d9f3a75b38936223b18fa0b661adef5371461` and
`47bc6d90506f402db79ded90f7fc32591e5ea9443998fdbb2e85994204b5e8fa`.
The new tables use `forms.parse`, `forms.audit` and `forms.establish`.
The [earlier runs](../2026-12-28-mesh/experiments.md) for `fine`
and `one` were reused by input and source digest and their receipts
checked. Only the two new tables were rebuilt during this experiment.

We repeated the two new runs and checked all margins with the following
command. The wrapper uses `exec clang++ -fsanitize=undefined -fno-sanitize-recover=all "$@"`,
Apple Clang 21.

```sh
(ulimit -t 495; time CXX="$w/clang-ubsan" python3 -BS "$fr/forms.py")
```

Exit 0, 237.76 user seconds, 1.04 system seconds and 4:01.23 elapsed.
No sanitizer diagnostic. Both fresh outputs matched the GCC receipts
including their raw file digests. The two builds share the induction
and projection implementation.

The next question is whether, as the denominator limit increases, the
admissible arcs can be continued for each fixed height. Even a family
of nonempty admissible sets for arbitrarily large finite cutoffs, without uniform
slack, would suffice by the compactness argument in [the criterion](criterion.md).
