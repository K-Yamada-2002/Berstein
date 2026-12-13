# Sharp growth of the forbidden word length at 4.2

Put $q=21/5$, $\lambda=5+2\sqrt6$
and $\rho=\lambda^2$. Write $X_t$ for all two-sided words
with every Perron height at most $t$. We can work over the ternary
alphabet for thresholds within $0.01$ of $q$. A digit at least five
is impossible, and a 4 on the remaining alphabet gives at least
$4+2/5$. A digit below three gives at most $2+2(19/24)$.

For $\epsilon>0$ ask for a shift $Y$ satisfying

$$
 X_{q-\epsilon}\subseteq Y\subseteq X_{q+\epsilon}. \tag{1}
$$

Let $m(\epsilon)$ be the minimum possible maximum word length in a finite list
of forbidden words defining such a $Y$. Here length means the number
of digits in an individual forbidden word. Let $s(\epsilon)$ be the
minimum number of vertices of any finite directed graph presenting
such a $Y$ by labels on its bi-infinite paths, one digit per edge.
Multiple choices with the same label are allowed.

**Results.** As $\epsilon\downarrow0$,

$$
 m(\epsilon)=\frac{4\log(1/\epsilon)}{\log(5+2\sqrt6)}+O(1),\qquad
 0.441<\liminf\frac{\log s(\epsilon)}{\log(1/\epsilon)}
 \le\limsup\frac{\log s(\epsilon)}{\log(1/\epsilon)}<0.442. \tag{2}
$$

The same bounds hold if we also require either $X_q\subseteq Y$
or $Y\subseteq X_q$ individually. The upper estimates can be
achieved together. In particular $X_q$ has no finite labeled
presentation. For all sufficiently small $0<|t-q|$, a presentation
of $X_t$ itself, if it exists, has to obey the lower bounds with
$\epsilon=|t-q|$. The [splice criterion](https://github.com/K-Yamada-2002/Berstein/blob/4e8c3c8670bff0059f8535a73fd733d95318125e/research/2026-12-13-splice/README.md)
identifies finite type at $t$ with a right gap in $M$ at $t$.
These size bounds allow arbitrarily long lists at other thresholds.
They impose no cap on auxiliary tables proving inclusion using a subset
of the words.

[Exact lengths](length.md) · [Pressure checks](memory.py) · [Output](memory.json) ·
[Earlier graph and pressure proof](../2026-12-13-reachable-covers/fiber.md).
Run `python3 -B research/2026-12-13-angular-slices/memory.py`.
This part is independent of the numerical distance estimates.

## From exact lengths to the asymptotic estimates

The [two-window comparison and three-word splice](length.md) give
$m(\epsilon)=8n+13$ on each of the ranges
$\rho^{-n}/2000\le\epsilon\le\rho^{-n}/1400$,
for $n\ge0$. Monotonicity between successive ranges
gives the first estimate in (2). The same lower bound applies
to the two one-sided variants.

For their upper bounds, take
$n=\lceil\log_\rho(1/\epsilon)\rceil$.
At the 3 under consideration, use the same digit order and stop
whenever the comparison with $q$ becomes strict throughout the
remaining tail box. Forbid the block if it is above $q$, and
allow it otherwise. If still ambiguous after $8n+4$ digits,
the [closed table](length.md#a-closed-table-for-the-denominators)
gives both bottom right entries at least $(5/4)\lambda^n$.
Thus the diameter of the remaining height interval is at most

$$
 2(19/24-5/19)(4/5)^2\rho^{-n}<\epsilon .
$$

Allow all these ambiguous blocks for the outer shift, or forbid
them all for the inner shift. The list uses words of length at most
$8n+5$. This proves the one-sided upper bounds in (2).

## State counts from the two pressure estimates

The [previous calculation](../2026-12-13-reachable-covers/fiber.md#integer-bounds-on-every-scale)
uses a smaller language with 151 bans and an outer language with
115 bans. Here `memory.py` repeats the computation, including the
strict tests on positive vectors, and compares the resulting graphs,
guards and inequalities with [the record](../2026-12-13-reachable-covers/fiber.json).
We use the strict margins to take exponents $s_->0.441$ and
$s_+<0.442$, respectively. The pressure inequalities still hold
for the true edge bounds at these exponents by continuity.

### Lower bound, including nondeterministic presentations

Use the inner family of exact witnesses with fixed arms starting
`111112 / 112111`. The earlier probability estimate gives mass at
most $C h^{s_-}$ on any interval of left values of length $h$.
All **mixed** choices of left and right arms obey a common strict
bound $q-\eta$ away from the mark for some $\eta>0$. Indeed the
guard checks impose just the fixed starting words and the bans
separately on each arm, and the tests are strict on finitely many
windows. No equality of the marked height is used in those checks.

Choose a maximal list of left values $x_1<\cdots<x_N$ with spacing
at least $2\epsilon$. Intervals of length $4\epsilon$ about them
cover the inner set, so $N\ge c\epsilon^{-s_-}$. Take the paired
right values $y_i=6/5-x_i$. For each odd $i<N$ the word using
$x_i,y_{i+1}$ has height at most $q-\epsilon$ everywhere for
$\epsilon<\eta$. Choose a path spelling it in any graph as in (1),
and mark its vertex immediately **after** the central 3. If two
indices $i<j$ use the same vertex, concatenate the past from $j$
with the future from $i$. The resulting height at the mark is

$$
 3+x_j+y_{i+1}=q+x_j-x_{i+1}\ge q+2\epsilon.
$$

This contradicts (1). At least $\lfloor N/2\rfloor$ vertices are
needed. For a gap threshold $t$ this argument applies to the full
shift $X_t$ whenever it has a presentation, by taking
$\epsilon=|t-q|$.

### Upper bound with the same maximum word length

Use the one-sided length construction, now also forbidding
the 115 outer bans. Each of these bans already forces a height above
$q$ on arbitrary ternary extensions. Each has length at most 13.
Skip a branch whenever a ban occurs in either outward arm. Reversal
invariance makes this valid on both sides. For undecided nodes use
one further stopping test. If the bottom right entries of the two
prefix matrices are $D_L,D_R$, stop when

$$
 E_LE_R\ge100/\epsilon.
$$

For a prefix $u$ put $E=(1/2,1)F_u(0,1)^\mathsf T$ on its side,
so $D\le E\le(3/2)D$. To check the diameter at this extra stop,
the [comparison graph](memory.py) ignores all bans and records
the matrix $T$ of [the comparison](length.md#upper-bound-from-two-overlapping-tests)
up to sign. There are 64 reached matrices, one dead end and
63 live vertices with 87 edges. At every reached node
$|b|+|d|\le20$ and every entry has magnitude at most 15.
As a matrix $T$ equals
$\pm F_v^{-1}\left(\begin{smallmatrix}5&-6\\0&-5\end{smallmatrix}\right) F_u$.
Thus $(C_R,D_R)T=\pm5(C_L,D_L)$ in bottom row notation.
This gives $D_L\le4D_R$, and the inverse identity with
$|\det T|=25$ gives $D_R\le6D_L$. The height diameter at
the extra stop is at most
$10/(D_LD_R)\le 22.5/(E_LE_R)<\epsilon$.
Use the same inner or outer decision as at the length stop.

Up to these stops the ambiguous nodes belong to the outer comparison
graph. On its live portion the upper pressure test of the earlier
proof bounds the number of nodes in the antichain stopped at the first
crossing of $100/\epsilon$ by $O(\epsilon^{-s_+})$. To see this, each
stopped path has $E_LE_R<400/\epsilon$, since a single step multiplies
that product by less than 4. Each path's product of upper edge weights
times its terminal vector entry is at least $c\epsilon^{s_+}$, and
the sum is bounded by the initial vector entry. The remembered digits
enclose the actual two ratios, starting at $1/2$ on both sides.
Every live node below the product cutoff extends to such a stop since
each digit multiplies the product by at least $1+5/19$. Thus even
counting all ancestors costs only a factor $O(\log(1/\epsilon))$.
Discarded dead subgraphs have bounded depth independent of
$\epsilon$. Decisive children at each node cost at most three more
words. This counts the entire list, even if one ignores the earlier
length stop during the count.

A graph can store the longest suffix that is a proper prefix of any
listed ban, deleting transitions that complete a ban. There is at
most one vertex per prefix, plus the empty vertex. Any legal
two-sided word gives a path by this suffix rule. Conversely the last
digits of any path determine the correct suffix after the maximum
ban length, so a bi-infinite path cannot conceal a violation.
This gives $O(\epsilon^{-s_+}\log^2(1/\epsilon))$ vertices and
completes (2).
