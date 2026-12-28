# The optimal common bound on all other heights

Let $I=[4.1,4.52]$. On a bi-infinite word of **arbitrary positive integers**
put
$$
\lambda_i=a_i+[0;a_{i-1},a_{i-2},\ldots]+[0;a_{i+1},a_{i+2},\ldots],
\quad m(t)=\min_{\lambda_0=t}\ \sup_{i\ne0}\lambda_i .
$$
The mark need not give the largest height. We construct a representation for
every $t\in I$ and justify the minimum below. Write $U(c)$ for the set of
attainable marked heights with every other height at most $c$.

## Theorem

The least $c$ for which $I\subset U(c)$ is
$$
 c_*=\frac{63668431567974381732695052}{14378781327299919686698351}
 -\frac{532532413998618\sqrt5}{71893906636499598433491755}
 =4.42794351749780933048781183731043694645\ldots .
$$
The maximum of $m$ on $I$ is attained at **exactly one** height
$$
 t_*=\frac{311896672253115928479219621-24477173644671\sqrt5}
 {69012101768149194118758641}
 =4.51944896999223529935226462906985206342\ldots .
$$
Even under the slightly relaxed bound $4.4279435174978094$, this height
has just one representation up to reversing the sequence. Its outward
arms are
$$
 A\overline1=121322113212121213332\overline1,\qquad
 B\overline1=1311132122212223212\overline1
$$
around a central 3. The other maximum is at position $+2$ on the $B$ side.
We also have the quantitative bounds
$$
 4|t-t_*|\le c_*-m(t)\le336|t-t_*|
 \qquad (|t-t_*|\le10^{-18}).
$$

There are [three further interior marks with unique representations](constant.md)
under the common bound. Their arms end in infinite 3s.
The fixed-prefix table and a separate [conditional return table](return.md)
each give the stronger bound
$[4.1,4.50985]\subset U(6\sqrt{1495}/53)$, with both arms avoiding
`1313`, `3131` and `21312` separately.

### How this relates to Berstein

For $t\in I$, $t\in M$ is equivalent to $m(t)\le t$. For the forward
implication take translates of a bounded-digit word at positions
approaching its supremum, and extract a convergent subsequence.
For the reverse implication use the minimizing word. On a nondegenerate
closed interval, inclusion in $M$ also gives inclusion in $L$ by
[closedness of $L$](https://arxiv.org/abs/2611.27731) and
[Matheus–Moreira's dimension bound on $M\setminus L$](https://arxiv.org/abs/1708.06258).
Otherwise a whole subinterval would lie in $M\setminus L$.

Here we have a direct gluing proof as well. Wherever a constructed bound
is at most the mark we obtain a witness for both $M_3$ and $L_3$.
The common bound gives no such comparison at low $t$. In particular
$c_*$ is **not** a spectral endpoint. The [current left extension](../2026-12-28-escape/three.md)
goes farther left than these common-bound comparisons. The conjecture
remains open.

### Reduction to three digits

It suffices to consider competitors bounded by a number below $4.43$.
No digit is then at least 5. All outward continued fractions lie in
$[1/5,5/6]$. A noncentral 4 with at least one neighbor at most 3 has
height at least $4+6/23+6/29>4.43$. Otherwise both neighbors must be 4,
forcing a half-line of 4s and limiting height $\sqrt{20}>4.43$.
A central 4 now gives at least $4+12/23>4.52$. The mark must be 3.
For the remaining digits $J=[1/4,4/5]$ contains all tails.
Since the construction below always has cost below $4.43$, minimizing
over the compact ternary fiber suffices. The supremum of continuous
heights is lower semicontinuous, so it attains a minimum.

## Coverage

In this order the checks cover the indicated closed intervals.
Each direct entry is an interval in the actual height, with strict
overlap at each join. Each insertion covers an entire neighborhood
by a sequence of overlapping intervals plus its center.

| Data | From | To | Entries or templates |
|---|---:|---:|---:|
| [Short fixed entries](direct.txt) | 4.1 | 4.50985 | 74 |
| [Line 0](line0.txt) | 4.50985 | 4.5194487648 | 66 |
| [3s, center 0](shell0.txt) | 4.5194487648 | 4.519448764887 | 15 |
| [Line 1](line1.txt) | 4.519448764887 | 4.519448969992 | 52 |
| [Line 2](line2.txt) | 4.519448969992 | 4.519448969992235287 | 13 |
| [1s on the left](onesL.txt), [1s on the right](onesR.txt) | 4.519448969992235287 | 4.519448969992235303 | 1 and 9 |
| [After the maximum](after.txt) | 4.519448969992235303 | 4.5194489699961314 | 43 |
| [3s, center 2](shell2.txt) | 4.5194489699961314 | 4.51944896999613157 | 4 |
| [Line 3](line3.txt) | 4.51944896999613157 | 4.51944897102332 | 52 |
| [3s, center 1](shell1.txt) | 4.51944897102332 | 4.519448971023363 | 13 |
| [Line 4](line4.txt) | 4.519448971023363 | 4.52 | 63 |

* The earlier [fixed-prefix cover](../2026-12-28-projective/cover.md)
  suffices for all 363 direct entries and all templates. A second
  proof of the first line uses [458 more entries](roots.txt) into a
  different [return table allowing a change of the last digits](return.md).
  That proof tests a method for further work on lower backgrounds.
* [The constant runs](constant.md) prove all four insertion steps,
  including bounds at every position except the mark and, for the
  insertions of 1s, the position at $+2$.
* [The optimality argument](peak.md) checks that last competitor as
  well as the unique maximum and the two linear estimates.

### Direct entries and gluing

The five columns of a direct entry are the two outward words, zero-based
row and two band endpoints. The wall tests are linear in the required
height. [upper.py](upper.py) intersects these half-lines, then requires
the previous frontier to lie strictly inside the interval before
advancing to its upper endpoint. For the 458 revisable entries [entry.py](entry.py)
also checks both immutable words and their reversed-fraction bounds.
The 74 short fixed entries have legal arms in full. In the other
fixed entries the initial words may already contain
forbidden factors. At each end select the automaton state with the
longest matching suffix. Its outgoing edges specify the permitted
**future**. No legality of the entire fixed word is used.

For the revisable family drop both mutable last digits before bounding
competitors. For all other direct entries keep both full words.
The [two-direction graph check](../2026-12-28-projective/README.md#all-noncentral-heights)
bounds every 3 on either fixed segment and every 3 on a free edge.
The check needs only the fixed segments, their two selected end states,
and legal continuations. The possible periodic exception with bound
$6\sqrt{1495}/53$ is evaluated algebraically. Positions with digit 1
or 2 have height below 4. All nonexceptional bounds in both proofs of the first
line are below $4.377195833022159575$, and in the other direct
families below $4.42794351749780933048781183731043694645<c_*$.

Every permitted end state reaches state `2` by appending `2` or `12`.
Cut progressively farther out in the free parts and add these bridges
and infinite 2s. For insertions keep the entire prescribed finite run
and following finite templates first. The same bounds apply to the
padded words. For the four exact centers keep increasing initial
segments of the constant tails, then pass to 2s. At the exceptional
position $+2$ for $t_*$ the heights then converge to $c_*$.
Concatenating the finite blocks separated by runs of 2s of increasing
length gives a forward limsup equal to the marked height whenever it
dominates the proved competitor bound. Indeed, any position between
successive midpoints of the separators agrees to a uniformly growing
radius with its isolated padded version.

## Replay

From the repository root with Python 3.12 and no extra packages

```sh
p=research/2026-12-28-rewrite
python3 -BS "$p/replay.py" --minimum
python3 -BS "$p/replay.py"
python3 -BS "$p/alternate.py"
```

The first command checks the full minimax theorem with the older
table, the 363 entries, infinite insertions, forced digits, exact
constants and uniform estimates. The second also checks the new
return table, its entries and negative controls.
The third replays the new polyhedral cover
by a different exact algorithm. The older table has its own
[alternate replay](../2026-12-28-projective/planes.py).
`replay.py --entries` omits the two table checks and assumes their
results. [Recorded counts](cover.json), [entry data](entries.json)
and [search notes](experiments.md) are separate. These are executable
mathematical checks with a written proof. They are not a Lean formalization.
