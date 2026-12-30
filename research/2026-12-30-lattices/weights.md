# From a test on the lattice to word pressure

Write $A\ge4$ for a fixed integer, $A\le t\le A+1$ and
$s=d(t)$ for the dimension of the one-sided continued fractions
of the subshift $X_t$ with every Perron height $\le t$.
A height is the digit plus the two continued fractions read
outwards from its neighbors. A digit bigger than $A$ is impossible.
Use $w(P)=\ell_P^s$ with $\ell$ as in [the lattice test](lattice.md).
For all words,
$$
 (A+1)^{-2|P|}\le\ell_P\le2^{1-|P|},\qquad
          \ell_P\ell_Q/4\le\ell_{PQ}\le\ell_P\ell_Q .
$$

We use the larger language $\mathcal V_n(t)$ of length-$n$
words for which the **minimum** at each site is at most $t$,
minimizing over arbitrary exterior strings on $1,\ldots,A$ and
allowing different minimizers at different sites. It is factorial.
Use $\mathcal B_n(t)$ for the words safe for **all** exteriors.
These can be concatenated arbitrarily, and any of their products
still has this stronger property. The earlier
[word estimates, Sections 1, 2, 5](../2026-12-28-absolutely/words.md)
give the following uniform inputs.

1. $s>11/20$ and $1\le\sum_{P\in\mathcal V_n}w(P)\le C$.
   For all sufficiently large $n$ one also has
   $\sum_{P\in\mathcal B_n}w(P)\ge c_1>0$.
2. In any digit tree with no simultaneous children 1 and $j\ge3$
   at any branching point, the sum of the weights of words of
   length $n$ is at most $C e^{-c_2 n}$. The estimate also
   applies to a tree of suffixes after any fixed prefix, measuring
   weights on the suffixes alone.

For $A=4$ these specific inputs extend to $3.9\le t\le5$ by
the same proof. Here the height of a 2 with arbitrary four-digit
exteriors is at most $2+2(5/6)<3.9$. The ternary language avoiding
13 and 31 has heights at a 3 bounded by $3+2/(2+1/4)<3.9$.
Thus the same positive pressure and binary comparison apply.
Digits above four remain impossible. The four-choice splice and
the padding for the lower bound on $\mathcal B_n$ use only the
interpolation between tails starting with 1 and $j\ge3$ by a
tail starting with 2, and the safety of the 2 itself.
The compactness argument for uniformity works on this enlarged
closed parameter interval with those same constants as inputs.
We use this small extension only at the integer 4.

## Splitting prefixes

Call a prefix $P$ splitting if both $P1$ and some $Pj$ with
$j\ge3$ are in $\mathcal V$. Given such $P$, **any** block $D$
starting with 2 with all digits at most $A-2$ can be appended,
followed by any $B\in\mathcal B$. The result $PDB$ is in
$\mathcal V$. For each site of $P$, use whichever of the two
branches contributes more to that site's height from the right,
with the minimizing left exterior. A continuation starting with
2 is between the two branches regardless of the digits after 2.
All sites of $D$ are safe, and those of $B$ were safe for all
exteriors. The empty prefix has the same append property and
is always counted as selected.

For each $N$ give words of $\mathcal V_N$ probabilities proportional
to $w$ and append infinite 2s just to place the laws on a common
space. Pass to any weak subsequential limit $\mu$. By the upper
word bound and the product estimate,
$$
 \mu[P]\le C w(P)\quad\hbox{for all }P,\qquad
 \mu[PD]\ge c w(P)w(D)\quad\hbox{for selected }P                  \tag{9}
$$
for every such $D$. For the lower bound sum over all safe
remaining words $B$ of length $N-|PD|$ and use the uniform
lower bound above. In particular $\mu[P]\ge c' w(P)$ at selected
prefixes, taking $D=2$. All prefixes on the support of $\mu$
are in $\mathcal V$.

Conditioning on a selected prefix now gives the first hypothesis
in [the drift argument](drift.md). To check the second, after
any $L$ digits, if the next $j$ candidate starting prefixes
(including the one after exactly $L$ digits) all fail to split,
the $j$-digit extensions form a tree as in input 2.
Sum first over these extensions with the product upper bound,
then over the length-$L$ words using input 1. Use (9) to
condition at the initial prefix. The resulting bound $C'e^{-c_2j}$
also bounds the probability of $\tau>L+j$. Finally the finite
list of words (3) on any compact set in the third hypothesis
has uniformly positive conditional probabilities by (9).
This verifies all three hypotheses.

## Weighted survival

For constants $C,\alpha,b>0$ depending only on $A$, and every
$\Lambda\ne o$,
$$
 \boxed{\quad
 \sum_{\substack{P\in\mathcal V_n(t)\\ P\ {\rm survives\ from}\ \Lambda}}
       \ell_P^s \le C d_0(\Lambda)^{-\alpha} e^{-bn} .\quad}      \tag{10}
$$
To see this, group by the last selected prefix of length $m\le n$.
The sum of weights of its continuations is bounded by
$Ce^{-c_2(n-m)}$ in suffix weights, as the first step is free
and no subsequent proper prefix splits. The selected prefixes
have $w$-weight bounded by a constant times their $\mu$-mass,
and they survived through $m$. Apply (4) and sum over $m$,
decreasing the exponential rate. This transfer includes words
with zero limiting cylinder mass.

The bound also applies when the test begins partway through a word.
Fixing the initial segment $P$, sum the remaining words with
initial lattice $\Lambda_P$. The product upper bound costs just
$w(P)$ since the remaining digits are a word of $\mathcal V$.
Additional restrictions imposed by the prefix can be dropped.

## Strongly connected finite graphs

Here is a separate version useful for the transfer problem.
Let a strongly connected finite graph on digits $1,2,3,4$ have
at most one outgoing edge with a given digit at each vertex.
Require a vertex at which every finite binary word can be read.
Let $s$ be the dimension of any of its one-sided continued
fraction sets, which are infinite by the binary hypothesis.
Use $A=4$ in the lattice test. At each initial vertex the
path word sums at $s$ are between two positive constants
independent of length.

For completeness, let $Z_n$ sum over all paths of length $n$,
counting each initial vertex separately. At $s$ the pressure
is zero by the [dimension criterion](../2026-12-28-components/support.md#1-dimension-facts),
so $Z_n\ge1$. For the upper bound connect the two ends of each
path to a fixed vertex by chosen paths of bounded lengths,
to form loops there. Group by the two connecting lengths.
Their overhead in weights is bounded, and within a group
the digit strings distinguish the original paths by determinism.
If the total loop weight in that group exceeded $4^s$, their
free concatenations would give positive pressure. There are
boundedly many groups. For the lower bound at a prescribed vertex
and length $n$, connect to an initial vertex with large weight
sum at length $n-L$, where $L$ bounds the connecting lengths.
Append extra digits to reach exactly $n$. The choices preserve
a fixed fraction of that weight.

Consequently limits of the length laws at a prescribed vertex
have both bounds in (9) at every prefix for every allowed
extension $D$, by splitting at that vertex and at the end of $D$.
Select all prefixes. For the last hypothesis of (4), first take
the fixed path from the current vertex to a vertex admitting
all binary words. The images of a compact set away from $o$
under these finitely many inverse matrices are still compact
and avoid $o$. At any image outside $K$ the test has failed.
On their intersections with $K$ apply (3), which uses only
1 and 2 when $A=4$. All bounds are uniform over the finitely
many vertices. This proves (10) with graph-dependent constants
and the path language in place of $\mathcal V$.
