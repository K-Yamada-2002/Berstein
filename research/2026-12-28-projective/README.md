# A strict projective cover and a marked boundary inside the ordinary interior

For a ternary bi-infinite word define
$\lambda_i=a_i+[0;a_{i-1},\ldots]+[0;a_{i+1},\ldots]$.
Write $M_3,L_3$ for the sets of suprema and forward limsups.
We study the following compact marked model $\mathcal P$.

* The mark is a 3 at position 0 and $\lambda_0=\sup_i\lambda_i$.
* On each arm read outwards, the three factors `1313`, `3131`,
  `21312` are forbidden. Words crossing the mark are unrestricted.

Thus $\mathcal P$ is the set of possible $\lambda_0$ under these
conditions. The constraints are closed in the compact full shift.
In particular this is a restriction on **witnesses** for a level,
not a claim about every sequence at that level.

## Results

1. Let $B=6\sqrt{1495}/53=4.37719583302215957569\ldots$ and
   $\beta=5/2+7\sqrt3/6=4.52072594216369017578\ldots$. Then
   $[B,\beta]\subset\mathcal P\cap L_3\cap M_3$.
   The right endpoint of the component of $\mathcal P$ containing
   4.52 is **exactly** $\beta$. The left endpoint remains open.
2. A [strict cover of 4,324 cells](cover.md) gives
   [persistence on every compact subinterval of $(B,\beta)$](stability.md)
   for small, possibly different $C^{1+\alpha}$ perturbations of the
   six digit maps on the two arms and small Lipschitz perturbations
   of the height functions.
3. The [first periodic insertion](annuli.md) proves infinitely many
   components of the interior of $\mathcal P$ above $\beta$ and
   gives a necessary first-departure pattern for unrestricted
   ternary maxima. In particular the closed interval
   $\beta+2\sqrt3(2-\sqrt3)^2[.0013,.0025]$ is disjoint from $M_3$.
4. The [iterated construction](cascade.md) gives a right endpoint
   for every finite concatenation of $(12)^j1311$ blocks. It includes
   the component with exact right endpoint
   $\gamma=24933355/5508074-20117\sqrt3/16524222
   =4.524583446888098\ldots$ and proves
   $[4.521750950322,\gamma]\subset\mathcal P\cap L_3\cap M_3$.
   Infinite concatenations give a subset of the marked boundary
   of Hausdorff dimension **strictly between 0.14686 and 0.14688**,
   approached by gaps and intervals on both sides. The same bounds
   hold on fixing the first index to 3, entirely within the known
   ordinary interior of both spectra.

The [ordinary right endpoint near 4.52](../2026-11-23-right-of-452/README.md)
is strictly larger than $\beta$. The upper interval also lies in a
broader [ordinary inclusion stated by the pinned source](../../upstream/Markov_interior/old/PROOF.md).
Neither ordinary inclusion is required to establish our positive
intervals. The benefit here is the smaller table, strict margins,
and the ability to determine a boundary for the restricted witnesses.
The [lower reach already established on main](../2026-12-25-revisable/local/README.md) remains farther left.

## Ordinary entries

The [recurrence proof](cover.md) describes an equation in two real
tails and constructs a legal pair solving every equation accepted
by a cell. To enter from an actual height $T$, fix two outward
prefixes $a,b$ ending at states $i,j$. Put $u=(-1)^{|a|}$,
$v=(-1)^{|b|}$ and $\sigma=uv$. Substitute $F_a,F_b$ in
$z+w=T-3$ and change coordinates to $C_i,\sigma C_j$.
In the notation of the cover this amounts to

$$
u (F_a\operatorname{adj} C_i)^t
\begin{pmatrix}0&1\\1&3-T\end{pmatrix}
(F_b\operatorname{adj} C_j)D_\sigma .
$$

Each of the six membership tests is linear in $T$.
[roots.py](roots.py) intersects the rational half-lines for each
specified row and band of [roots.txt](roots.txt). The five columns
are $a,b$, zero-based row and two integer band endpoints. The
resulting 34 intervals overlap successively. The first contains
$4.377195833022159575<B$ and the last reaches
$748703901516902693631981/165638124508173217715695>4.5201182$.

### All noncentral heights

Positions with digit at most 2 have height below 4. For each 3
in the fixed prefixes, follow its fixed digits out to the end
of that arm and inwards across the other prefix, then use all
admissible continuations on both sides. For a 3 in a free arm,
consider every state with a 3 edge. The outward continuation starts
at its destination. For the inward side read all reversed paths from
its source. At the reversed end state of either fixed prefix add a
choice to read that prefix backwards, the central 3 and the opposite
prefix forwards, then move into the other forward graph. This includes
every actual option. Maximizing the two arms independently can only
enlarge the result.

For a possibly nondeterministic graph track the set of states after
each selected digit. There are no dead ends. To maximize the outward
continued fraction choose the smallest digit after an even number
of fixed or chosen digits, the largest after an odd number. Keep all
destinations with that digit. By the first differing digit this yields
the actual maximum over the relaxed paths. Repetition of the subset
and parity gives a finite head and a period. Usually it suffices to
enclose the value with 56 digits followed by $J=[1/4,4/5]$.

The exceptional pair consists, in either order, of the periodic
sequences `11131213` and `12131113`. The checker verifies equality
of the infinite words through the head and a common multiple of the
period lengths. The lower-left matrix entries are both 53, the
discriminants $36\cdot1495$ and the sum of the two upper-left minus
lower-right differences is $-318$. The two positive fixed points plus
3 therefore give exactly $B$. On the first chain, 44 of the 326
competitor tests use that value. All remaining bounds are strictly
below the height at each successive join. More precisely, start
at the rational just below $B$, advance to each upper endpoint and
check at every step that the previous value exceeds the lower endpoint
and every nonexceptional bound. Only targets at least $B$ are claimed.
Every step has slack exceeding $3\cdot10^{-6}$ for these comparisons.
The same test is used for the 35 [higher entries](higher.txt).

### Gluing for the limsup

The mark witnesses the supremum. To realize the same value as
a limsup, retain increasing finite portions of the two arms and
extend them to 2's. From every state except `2131` append `2`,
and from `2131` append `12`. These reach state `2` with its 2
self-loop. The isolated padded word has every noncentral height
bounded as in the original test, which allowed all legal continuations.
For inserted entries retain the entire entry prefixes first.

Concatenate the finite blocks, separating them by runs of 2's whose
lengths tend to infinity. At the marks the heights tend to the
target by contraction. Cut the runs of 2's at their midpoints.
Any unmarked position agrees with an isolated padded word to a
radius tending uniformly to infinity, since outside either cut the
rest of the run still agrees. Its excess over the target tends to
zero, even when the periodic bound is equal to the target. This
proves the required limsup.

## Reproduction

Run with the standard library of Python 3.10 or later.

```sh
r=research/2026-12-28-projective
python3 -BS "$r/replay.py"
python3 -BS "$r/planes.py"
```

The first recomputes [result.json](result.json) including both chains,
the two endpoint arguments and the dimension inequalities, and tests
four intentionally invalid inputs. The second independently checks
all 2,400 projective rows by a different clipping algorithm. The rows
are shared, and the second checker does not duplicate the entrance or
competitor proofs. [Search and verification record](experiments.md).
The infinite and perturbation arguments are mathematical proofs in
these notes, with the indicated finite claims checked by programs.
There is no Lean formalization of these claims.

[Independent replays and mathematical review](../2026-12-28-codex-audit/projective.md).
