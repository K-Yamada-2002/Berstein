# Two 3s already obstruct context-freeness at 4.1

Here is a small direct proof that does not require the dimension
or two-marker computations. A finite ternary factor with two 3s
can be tested using two overlapping comparisons. At this level
these comparisons can impose two inequalities sharing the same
middle exponent.

Let $s=11/10$, $P=22112$, $Q=12221$. The matrices of $P,Q$ are
$$
 \begin{pmatrix}5&13\\12&31\end{pmatrix},
 \qquad
 \begin{pmatrix}12&17\\17&24\end{pmatrix}.
$$
Consequently
$$
 [0;21,\overline P]=(11-\sqrt{13})/20,\qquad
 [0;12,\overline Q]=(11+\sqrt{13})/20.
$$
These are the two sides of an exact sum $s$. They also appear
in the [binary return calculation](../../theory/verified/2026-12-27-density-one/README.md).
The middle period $Q$ equals its reversal.

For $i,j,k\ge1$ take $L_i=21\,P^{4i+2}\,1$ and the word
$$
 \widetilde L_i\quad 3\quad 12\,Q^{4j}\,21\quad 3\quad L_k.
$$
Here $\widetilde{\phantom L}$ denotes reversal. We claim
$$
  \text{the word belongs to }\mathcal L(X_{4.1})
       \quad\Longleftrightarrow\quad i\ge j\ \text{and}\ k\ge j.
$$

At the first 3 the left fraction increases from the exact one,
because after an even prefix the next letter is 1 instead of 2.
The right fraction decreases since the next letter is 2 instead
of 1. The second 3 has exactly the same comparisons with $k$
instead of $i$. These statements hold for every ternary completion.

For explicit magnitudes take $\lambda=18+5\sqrt{13}>36$ and
either period to any positive even power $n$. Its matrix has
trace $\lambda^n+\lambda^{-n}$. The bottom-right entry is at
least half the trace and at most the trace. After the two-letter
stem the continuant lies between $1.5\lambda^n$ and
$12\lambda^n$. The digit-1 and digit-2 images of $[1/4,4/5]$
are more than $1/10$ apart. The CF derivative bounds therefore
put each absolute change strictly between
$\lambda^{-2n}/6000$ and $\lambda^{-2n}$. The powers being
compared differ by at least 2, and $\lambda^4>6000$.
The change with the smaller power dominates. Thus either a 3 is
forced strictly above 4.1, or both 3s are strictly below it.
In the latter case extend by 2s. Every other position is below
4, proving the claim even for the strict sublevel version.

A fixed finite-state transducer can read the prescribed format
and output the words $a^i b^j c^k$ with $i,j,k\ge1$: group
four periods at a time, treat the two extra $P$ copies at the
outer ends as fixed, and check both separators. The output of
a context-free language would still be context-free, by the
state-pair construction in [the lower bound](lower.md#3-grammar-interchanges).
But $\{a^i b^j c^k:i,k\ge j\ge1\}$ fails the pumping lemma.
Start at $a^n b^n c^n$ for pumping length $n$. A pumping window
of length at most $n$ misses at least one outside block.
If the pumped parts contain a $b$, pumping up makes the middle
longer than that unchanged outside block. If not, pumping down
shortens an outside block. In both cases changing the order of
letters could only make the word fail earlier.

Thus even after restricting to factors with exactly two 3s,
neither factor language is context-free. This is compatible
with the [finite-state identity for an individual rational sum](../2026-12-25-general-rational-fiber/README.md),
which reads two arms asynchronously outward from a **single**
center.
