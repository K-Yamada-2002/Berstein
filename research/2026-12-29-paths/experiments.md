# Proof and search record

29 December 2026 UTC. Base `307854867b35a1072acaa8688e2221731f1b5f6b`.
Upstream pinned at `3d149dc34f94e67fee0bd2a9a51642a9ba8fd537`.
All graphs here are small and local. CPU times are user + system
seconds / limit. No table searches here.

## Reproduction

Run from the repository root. The counters, edges and fractional
comparisons can be regenerated with the standard Python library.

```sh
set -eo pipefail
d=research/2026-12-29-paths
for m in series eight contexts reduction realize; do
    (ulimit -t 9; time python3 -BS "$d/$m.py" | cmp - "$d/$m.json")
done
python3 -BS "$d/reader.py"
```

The lengths below are also checked by the explicit product graph.
Only the induction in [series.py](series.py) handles unbounded $N$.

```sh
python3 -BS - "$d" <<'PY'
import sys
sys.path.insert(0,sys.argv[1])
from series import special, maximal, compare, X
for k in [11,12,13,14,15,16,28,29,30,31,32,33,34,35]:
    a = special(k)
    x,y = a["left"],a["right"]
    if k%4==2:
        x,y = y,x
    assert compare(X,x)==compare(maximal(k),y)==0
    print(k,a["states"],a["edges"],a["lower"][:40],flush=True)
PY
```

The first run, 16.92+.10/17, printed matching results up to
31 and reached the CPU limit. This did not certify the remaining
four cases. Running just `32,33,34,35` again gave all four matches
and normal completion in 18.34+.05/23. The largest graph has 770
live states and 1,867 edges.

## Exploratory steps

The scripts named below refer to temporary files in `work/paths`.
The source for the final conclusions is entirely in this directory.
The preliminary runs used `python3 -BS`. They inspected two readings
of the peak and a possible reduction for the next covering problem.

* Trace `3211312211213112311` plus four copies of `1311` and a trial
  reverse word from state 0, and list active transitions (1.42+.04/6).
  Then `peaks.py` (.58+.04/6) computed both correct orientations
  from the peak formula. Adding `(19,1213112311)` and
  `(i,2113121122)` for $i=11,13,22$ to the eleven-rule background
  gives a trial cap near 4.31122336306. Changing the latter start
  to just one of 11, 13, 22, 27, 30, 31 each time (.66+.05/5)
  reduced the cap below $E_{11}$ only at 11. Neither calculation
  checked a cover.
* `runs.py` 9.02+.07/13 tested $N=6,\ldots,23$ with the explicit
  graph and the older `guard.sharp`. `trace.py` .71+.08/5 computed
  the two variable readings at 9 through 21 and both fixed ones
  at 9. Additional tests for the remaining edges, reachability
  at 8–11 and the four initial readings took .79+.05/5 and
  .56+.03/5. A first implementation of `reader.py` assumed no
  dead ends, which failed at 7 (.63+.05/7). Pruning them gave
  .92+.04/7. The symbolic induction then passed (.99+.04/9).
  Testing 1–5 (.61+.05/5) revealed exact ties at odd lengths.
  A direct inspection (.58+.02/5) found the exchanged fractions.
  Comparing eventually periodic digit strings instead of requiring uniqueness
  gives [all ten results](series.json), 1.08+.04/6.
* `patterns.py` .52+.03/6 counted paths for lengths 6–12.
  `omit.py` .91+.05/13 allowed one of the 73 length-eight paths
  back at a time. Five individually necessary paths were found.
  `minimal.py 8` .93+.03/18 found a further necessary disjunction
  and two minimizers. For a violating cap, add as many exclusions
  as possible while still violating it. At least one of the
  remaining paths must be hit. Iterate using the minimal hitting
  sets of the known disjunctions. A check of selected subsets
  took .55+.03/6.
* `budget.py 1 2 3 4 5` used a changing trial threshold and failed
  its own comparison at budget 1 (1.15+.03/17). Discarded.
  `hits.py 1 2 3 4 5` tested a fixed candidate for each budget
  (1.62+.07/17). A cross-check of the winning readings and their
  indices took .55+.03/5. The independent exact checks in
  [eight.py](eight.py) need neither floating comparisons nor
  candidate generation. Initial run 1.33+.05/9.
* Predecessors and matching ordinary paths .55+.05/5.
  `ext.py` initially failed to import a local name (.62+.05/9).
  With `reader.MASKS` the rightward active extensions cost
  .81+.04/9. `ext.py all either` searched both ways up to length 24
  (5.29+.04/12). A rightward test through length 43 for index 59
  stopped at 27 for both 5 and 6 (1.05+.03/9).
  A joint test lacked an import (.56+.02/6) then matched after
  importing the chart (.60+.02/6). The finite rejection checks
  for arbitrary extensions in [contexts.py](contexts.py) passed
  (3.44+.08/16). After refactoring `eight.py` and `contexts.py`
  also matched the initial outputs (1.42+.05, 3.40+.04/9).
* Tracing exact peak words, evaluating four trial centers,
  checking reachability and paths back to 16 at 1–13 and checking
  the length-eight return took .57+.05/5, .56+.04/5, .57+.04/6,
  .60+.05/5. The first runs of `realize.py` and `reduction.py`
  took .63+.04/6 and .63+.05/6. The quadratic fractions at budgets
  2 and 3 were computed in .59+.03/6. The updated `reduction.py`
  confirming these values and returns took .61+.04/7.

The unresolved step toward an interval is a closed cover for the
[reduced rules](reduction.json) at the marked entrance, including
compatibility of the extra constraints with all previously certified
moves.

## Final comparisons

The five serialized outputs in the first command above were
byte-identical on replay, CPU 1.12+.02, 1.38+.02, 3.33+.02,
.56+.02, .59+.02 / 9. `reader.py` .97+.01/6 also passed.
For 9 and 10 both orientations, including the losing one, matched
the displayed arms (.56+.04/6). This last check used the doubled
product graph from `reader.special`, compared `best` at both sides
of the 3-edges with pre-states $(46,2),(49,2)$, and used the
`compare` function on $X$ and the corresponding `y(n,inside)`.
