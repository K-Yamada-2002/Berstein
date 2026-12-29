# Sharp exponent for the entire upper residual under (E)

Use [the hypotheses and graph](graph.md) of the orbit theorem.
Let $k\ge1$ be the **number of vertices** in a longest directed
path of the graph on the oriented orbits, using edges with the
negative change at the earlier vertex. Isolated vertices count.
Fix $a<c<b$. With [the binary form test](../2026-12-29-cutoff/ties.md),
put
$$
          R_Q=\max\{b-t:t\in M[Q]\cap[c,b]\}.
$$
Then
$$
                    R_Q\asymp Q^{-2/k}.                         \tag{1}
$$
In particular this gives a discrete list of possible optimal
exponents. It does not assert that all $k$ occur, or that all
heights between $b-R_Q$ and $b$ pass the test. The latter holds
with $R_Q$ replaced by a sufficiently small constant times
$Q^{-2}$ by [the uniform slack argument](../2026-12-29-cutoff/ties.md#uniform-room-for-the-other-constraints).

## Upper bound

Suppose $t\in[c,b]$ passes the test along a sequence with
$Q^2(b-t)^k\to\infty$. By compactness $t\to b$. Write $\delta=b-t$.
Form the [stopped segments](../2026-12-29-cutoff/left.md#a-long-segment-from-any-finite-solution)
of both arms through the first continuants $>Q$. Their digits
are bounded and all heights including their end digits are
at most $t$, using the original exterior fractions. A limit
centered at 0 is a word of $X_b$ attaining $b$ there. At least
one of the two arm fractions at 0 is below its limiting value
by at least $\delta/2$. Reflect if necessary and pass to a
subsequence to make this the right arm. The decrease at the
last peak of this first word is $\gg\delta$ by (E), with the
initial center at either of its peaks.

Let $P$ be the continuant from just after the original center
through the current last peak, with $P=1$ for the empty block.
After $j$ steps we have $P\ll\delta^{-j/2}$ and a decrease
$\gg\delta$ at that peak, initially with $j=0$. Suppose $j<k$.
The remaining right word has continuant $D\gg Q/P$, by
$K(U)K(V)\le K(UV)\le2K(U)K(V)$ for continuants. Hence
$$
                  D^2\delta\gg Q^2\delta^{j+1}\to\infty .
$$
A change of the last bounded number of digits or only of the
exterior has effect $O(D^{-2})$. Thus the first differing digit
is arbitrarily far from the end, even if the original exterior
is rational. Apply [propagation](graph.md#propagation-of-a-decrease)
to obtain the next vertex, an incoming increase $\gg\delta$
and a new right decrease $\gg\delta$. The added block has
continuant $O(\delta^{-1/2})$ by the quantitative part there.
This proves the induction step. After $k$ steps we have
$k+1$ vertices, a contradiction.

One additional conclusion will be useful. When $k=1$, **both**
fractions of every solution in this half of the gap are within
$O(Q^{-2})$ of the corresponding fractions of a single limiting
centered word. Indeed otherwise take a convergent subsequence
with deviations from the limit of maximum magnitude $D_0$
satisfying $Q^2D_0\to\infty$. Since the sum of the deviations
is nonpositive, there is a decrease of at least $D_0$.
Already one propagation step is impossible. This includes $t=b$.

## Lower bound

The case $k=1$ follows from the uniform slack argument above.
Otherwise fix a longest path $A_1,\ldots,A_k$ and fix a parity
for each join. We first construct a bilateral word, the **reference
word**, by these joins, without imposing the finite test. For
each $i<k$ let $s_i$ be the continuant strictly between the
last peak of $A_i$ and the first of $A_{i+1}$. Write $d_i=s_i^{-2}$.

At each original peak the height change from $b$ is the sum
of the contributions from the left and right, since heights
are sums of the two fractions and the fixed digit. For all
sufficiently large separations there are constants $C>c_0>0$
uniform over this path with the following bounds.

* The left contribution at a peak of $A_i$ for $i>1$ is between
  $c_0 d_{i-1}$ and $C d_{i-1}$, and vanishes for $i=1$.
* The right contribution at a peak of $A_i$ for $i<k$ is between
  $-C d_i$ and $-c_0 d_i$, and vanishes for $i=k$.

Indeed each first difference occurs at a fixed offset from the
nearest neighboring word, with sign fixed by the corresponding
edge, independently of what is done farther out. The same
continuant bounds as in propagation apply, including the fixed
even distances. All nonpeak sites are uniformly below $b$ by
the shifted-limit argument for joins.

Modify the right fraction just after the last peak of $A_k$
by subtracting $d_k>0$ tending to zero, for now an independent
parameter. This is possible since that fraction tends to a
fixed irrational in $(0,1)$. One can take the new value irrational.
At peaks of $A_k$ this supplies the negative right contribution
with the same type of bounds, enlarging $C$ and decreasing $c_0$
as necessary. All earlier estimates remain valid, since the new
fraction tends to the original one there and preserves every
fixed number of initial digits. The **reference** word is kept
for estimates on nonpeak sites.

Take $h=\epsilon Q^{-2/k}$ for a small fixed $\epsilon>0$ and choose
$$
             B^{i-1} h\le d_i\le C_1 B^{i-1} h
                  \qquad(1\le i\le k).
$$
For each actual join this is possible for large $Q$ by adding
successive even numbers of periods, say two periods at a time,
between the two heads. Continuants grow unboundedly and the
ratios at successive choices are bounded, by the fixed inserted
word and the continuant product bounds. Take $C_1>1$ to cover
all these ratios squared. Now fix $B$ so large that
$c_0 B>3 C C_1$. Every peak after the first group is then
strictly lower than any peak in the first group. Take as center
a highest peak of the first group in the modified word, so
$$
                t=h_0,\qquad c_0 h\le b-t\le C C_1h .
$$

We check that the distant modification passes **all** denominators
through $Q$ from this center. Use the same center in the reference
word, with height $t_*$ and parameter $z_*$ from
[the form identity](../2026-12-28-forms/criterion.md#1-all-denominators).
The distance of the two right fractions, and hence the changes
in $t$ and in the same lift of $z$, are
$$
               O\left(d_k\prod_{i<k}s_i^{-2}\right)
                    =O(h^k)=O(\epsilon^k/Q^2).
$$
Indeed the intervening continuant is at least the product of
the $s_i$. This estimate does not require the reference word to
have a maximum at this center.

If a reduced pair $(p,q)$ with $1\le q\le Q$ violates the test,
then $|p|\ll q$ and its absolute form value in the reference word
is at most $1+C_2\epsilon^k$. Choose $\epsilon$ small enough that
this is below $11/10$. By the convergent bound in the form identity
it equals $t_*/h_j^*$ at a noncentral site. Every nonpeak site of
the reference word has height uniformly below $b$ and $t_*\to b$,
so by further decreasing $\epsilon$ this must be an original peak.
But all the digits through the last such peak are the same in the
two words, as is the entire left arm. The same pair still tests
$t/h_j$, and the center was chosen so that $h_j\le t$ at every
such site. This contradicts the violation. Nonprimitive pairs
are automatic by homogeneity. This proves (1) for every large $Q$.
