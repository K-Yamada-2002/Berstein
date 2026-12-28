# Hausdorff and packing dimensions of the approximation rates

Let $t$ be a nonisolated left endpoint of a gap of the classical
Lagrange spectrum. For irrationals $\alpha\in(0,1)$ set
$$
 \delta_q(\alpha)=t-\frac1{q\lVert q\alpha\rVert},\qquad
 G=\{\alpha:\lambda(\alpha)=t\},\qquad
 D=\dim_H G .
$$
For nonquadratic $\alpha\in G$, define
$$
 b(\alpha)=\limsup_{q\to\infty}
            \frac{-\log\delta_q(\alpha)}{\log q}.
$$
By the [deficit estimate](approximation.md) the logarithm is
defined eventually and $0\le b(\alpha)\le2$.

**Theorem.** We have $D>0$. For $0\le\beta\le2$, let $G_\beta$
be the set of nonquadratic $\alpha\in G$ with $b(\alpha)=\beta$.
Then
$$
 \boxed{\dim_H G_\beta=D\,\frac{2-\beta}{2+\beta},
        \qquad \dim_P G_\beta=D.}
$$
These same two dimensions hold on replacing $b(\alpha)=\beta$
by $b(\alpha)\ge\beta$. For $0\le\beta<2$ they also hold for the
nonquadratic generators with $0<\delta_q(\alpha)<q^{-\beta}$
infinitely often. For $\beta=2$ this last set is empty, but for
any $\Psi(q)\to+\infty$ the subset of $G_2$ satisfying
$q^2\delta_q(\alpha)<\Psi(q)$ infinitely often has packing dimension $D$.

All inputs concerning gaps are from the
[finite graph at a left endpoint](README.md#3-which-endpoint-words-have-quadratic-arms).
There is no numerical dimension assumption. The proof uses natural
logarithms and the ordinary Euclidean metric on the line.

## 1. Counting words by continuant

Consider the strongly connected components $C$ of the graph at $t$
whose bilateral maximum is $t$. Every expansion in $G$ eventually
follows one of them. At least one is not a single cycle by
[the isolated case](approximation.md#4-sharpness-and-the-isolated-case).
For a labeled word $w$ write $Q(w)$ for its continuant, with
$Q(\varnothing)=1$, and $R(w)=\log Q(w)$. The elementary estimates
$$
 Q(u)Q(v)\le Q(uv)\le 2Q(u)Q(v),\qquad Q(w)=Q(w^{\rm rev})
$$
follow by multiplying and transposing digit matrices. The length
of a regular CF cylinder of word $w$ lies between $1/(2Q(w)^2)$
and $1/Q(w)^2$, and the absolute derivative on $[0,1]$ is between
$1/(4Q(w)^2)$ and $1/Q(w)^2$. Logarithmic increments on appending
one digit are bounded on the finite alphabet, and the Fibonacci
lower bound gives $|w|=O(1+R(w))$.

Fix one vertex $v_C$ in each such $C$. For integers $m\ge1$ let
$N_C(m)$ count paths from $v_C$ back to itself with log continuant
of the label word in $[m,m+1)$. Put
$$
 d_C=\limsup_{m\to\infty}\frac{\log(1+N_C(m))}{2m},
 \qquad d=\max_C d_C.
$$
A component with two different outgoing choices at a vertex has
$d_C>0$. Take that vertex as base, close the two choices and repeat
to a common length. All $2^j$ concatenations of $j$ codes are
distinct loops with log continuant $O(j)$. For a different base,
add fixed paths to and from this vertex. The overlap graph identifies
a path by the digit labels and the two endpoint vertices, since they
specify the entire overlapped word. In particular distinct loops
at the same base and of the same length have different digit words.

The number of label words of arbitrary finite paths in $C$ of
log continuant at most $R$ is at most
$O_\epsilon(\exp(2(d_C+\epsilon)R))$ for every $\epsilon>0$.
Indeed close them to loops by paths of bounded lengths, grouping
first by the two end vertices. This adds only $O(1)$ to the log
continuant. For fixed endpoints the extension is injective on
paths. Sum the loop counts up to this bound, using half the
allowed $\epsilon$ if necessary.

Stopping the prefix when its log continuant first reaches $R$
now gives upper box dimension at most $d_C$ for the one-sided
paths in $C$. Finite prefixes are bi-Lipschitz changes here. By
countable stability of packing dimension, $\dim_P G\le d$.
We will prove $D=d$ by the lower bound for $\beta=0$.

## 2. A small deficit forces two long matches

Fix the finite starting segment before a generator follows $C$.
Use the finitely many edges and their maximal past and future
fractional tails $\xi_e,\eta_e$ in $C$. For nonquadratic generators,
the [backward comparison](approximation.md#1-left-endpoints)
gives, at all sufficiently late central digits $a_{n+1}$,
$$
 \delta_{q_n}(\alpha)=
    (t-a_{n+1}-\xi_e-\eta_e)
  + (\xi_e-[0;a_n,\ldots,a_1])
  + (\eta_e-[0;a_{n+2},a_{n+3},\ldots]).
$$
All three terms are then nonnegative. Other denominators give
a uniformly positive deficit eventually, by the same proof.

Suppose $0<b<2$ and $\delta_{q_n}<q_n^{-b}$, with
$m\le\log q_n<m+1$. Each outward tail must match the corresponding
maximal tail up to log continuant at least $bm/2-O(1)$.
Indeed, at the first mismatch, the remaining fractions are
separated by a fixed positive constant, before applying the
common prefix. This follows from the bounded alphabet. For the
finite backward tail the first mismatch is far from the beginning
of the expansion, by nonquadraticity as proved in the backward
comparison. The derivative lower bound proves the claim. Exact
infinite agreement on the right would give a quadratic generator.

Stop both matches at the first crossing of $bm/2-c$ for a sufficiently
large fixed $c$. For fixed $e,m$ these two words are prescribed,
their log continuants are $bm/2+O(1)$, and the left one is read
in reverse in the expansion. The prefix preceding this left block
has log continuant at most $(1-b/2)m+O(1)$. The whole prefix up to
and including the right block has log continuant at least
$(1+b/2)m-O(1)$. The cost of fixing the initial segment, the
central digit and bounded edge data is constant. Thus at scale $m$
at most
$$
 O_\epsilon\big(\exp(2(d_C+\epsilon)(1-b/2)m)\big)
$$
cylinders of diameter $O(\exp(-(2+b)m))$ suffice. Summing the
powers of the diameters and sending $\epsilon$ to zero proves
the Hausdorff upper bound $d_C(2-b)/(2+b)$ for infinitely many
such occurrences. The union over starting segments is countable.
Take $b\uparrow\beta$ for $\beta>0$ to get the assertion with
$d$ in place of $D$ for all generators with exponent at least
$\beta$. At zero use Section 1.

## 3. A variable block construction

Fix $C$ attaining $d$, its base vertex and a centered word $u$
of height $t$ in $C$. Choose $r_j\to\infty$ through integers
realizing the loop limsup. From the loops counted at $r_j$ take
a collection $\mathcal B_j$ of a common edge length with
$$
 \log\#\mathcal B_j=(2d+o(1))r_j .
$$
There are only $O(1+r_j)$ possible lengths. At stage $j$ choose
$N_j$ such loops independently, then follow a prescribed finite
excursion from the base back to itself through a centered segment
of $u$. The two connecting paths have bounded length, uniformly
over all segments. All choices at a given stage have the same
length in digits. Let $S_j=N_j r_j$. The numbers $N_j$ can be
chosen successively so large that

1. the largest log continuant of any preceding complete prefix
   plus $j$ is $o(S_j)$, and
2. $r_{j+1}=o(S_j)$.

For instance one can make each ratio at most $1/j$ at that
stage, since the entire sequence of loop scales is fixed first.
The log continuant immediately before the left part of the
centered segment is therefore $(1+o(1))S_j$ uniformly over the
branches. This follows by allowing at most $1+\log2$ extra per
loop and bounded cost for the connection. Denote an upper bound
of this form by $B_j\ge S_j$, including all possible bounded
connecting paths.

For $\beta<2$ put $\gamma=\beta/(2-\beta)$. Stop both arms of
$u$ when their log continuants first reach
$$
 L_j=\gamma B_j+\sqrt{S_j}.
$$
Each overshoot is bounded. For the selected central convergent
$q=q_n$, we thus have $\log q\le B_j+L_j+O(1)$, and
$\lvert\delta_q\rvert\le2e^{-2L_j}$ by CF contraction. Since
$(2-\beta)L_j-\beta B_j\to+\infty$, the required strict bound
holds eventually. The log continuant at the end of the stage is
$$
 (1+2\gamma+o(1))S_j .
$$
Every resulting word has limsup $t$, since it follows $C$ and
these selected coefficients converge to $t$. The past being
finite at the initial cut changes late heights by a quantity
tending uniformly to zero.

Give independent uniform mass to each loop choice, obtaining a
nonatomic probability $\mu$. For any digit prefix ending at a
completed free loop the negative log mass is the sum of the
logarithms of the numbers of choices up to that point. The loop
digits uniquely specify the loop, the lengths are fixed and the
connecting words are prescribed. For an incomplete loop this
sum over completed loops is a lower bound. At the end of the
free part of stage $j$ the sum is $(2d+o(1))S_j$.

We detail the estimate between these scales. Let $F$ be the sum
of the $r_i$ over all completed free loops up to a prefix.
Then $-\log\mu([\text{prefix}])\ge(2d-o(1))F$. During the
prescribed part of stage $j$, the log continuant is at most
$(1+2\gamma+o(1))F$ by the stage-end estimate. During its free
part, the preceding stage-end log continuant has that same upper
bound in terms of the preceding $F$, and the next completed loops
add at most $r_j+1+\log2$ each. A partially read loop adds at
most $r_j+O(1)=o(S_{j-1})$. All estimates are uniform. Hence
$$
 \liminf\frac{-\log\mu([\text{prefix}])}{2R(\text{prefix})}
 \ \ge\ \frac{d}{1+2\gamma}
 \ =\ d\,\frac{2-\beta}{2+\beta}.
$$

These cylinder estimates give the same lower bound for Hausdorff
dimension of every set of full measure. Stop at log continuant $R$
and use that the full CF cylinders have disjoint interiors and
lengths comparable to $e^{-2R}$, uniformly for the bounded alphabet.
An interval of length $e^{-2R}$ meets only boundedly many such
cylinders. Thus the mass of an interval of length $h$ is at most
$O_s(h^s)$ for every $s$ strictly below the bound.

All nonquadratic outputs have exponent at least $\beta$. For each
fixed $\beta'>\beta$ up to 2, Section 2 gives a strictly smaller
dimension bound for the set of exponent at least $\beta'$.
It has zero $\mu$-measure by the mass estimate. Taking a countable
sequence of such $\beta'$ decreasing to $\beta$ and dropping the
countable quadratic exceptions proves the lower bound with
**exact** exponent. At $\beta=0$ this also proves $D=d$.

## 4. Packing and the endpoint exponent

At the end of each free block, for all branches, log continuants
are $(1+o(1))S_j$ and individual cylinder masses are
$\exp(-(2d+o(1))S_j)$. These cylinders have a common digit length
and disjoint interiors. At scale $\exp(-(2+o(1))S_j)$ chosen
smaller than the shortest cylinder, any set of positive outer mass
therefore needs at least $\exp((2d-o(1))S_j)$ covering intervals.
Its upper box dimension is at least $d$. Every countable cover of
a set of full measure has a member of positive outer mass. The
characterization of packing dimension by countable covers and
upper box dimension gives the required lower bound $d$.

For $\beta=2$ keep the same free stages, including the two growth
conditions for $S_j$, and let $\Phi(q)=\min(\Psi(q),\log(2q))$.
Take the left block long enough that $\Phi(q)>4e^{2B_j}+1$ for
all possible selected $q$. Take the right block long enough that
its remaining uncertainty is at most $1/q^2$ for every branch.
Exactly as in [the sharpness proof](approximation.md#4-sharpness-and-the-isolated-case),
$q^2|\delta_q|\le4e^{2B_j}+1$ at these convergents. One can
take all lengths independent of the choices in that stage.
The next $S_{j+1}$ may dominate this entire, possibly much
longer, prescribed excursion. The packing argument at free ends
is unchanged. After omitting quadratics, the scaled deficit
diverges and the selected upper bound by $\log(2q)$ gives exact
exponent 2. Section 2 already gives Hausdorff dimension zero.
This completes the proof.
