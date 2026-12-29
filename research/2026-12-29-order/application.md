# Using the optimizers as backgrounds

Write $Z$ for the asymmetric nine-digit optimizer in
[the record](results.json), $\bar Z$ for its reflected language
and $S$ for the symmetric one. The three have ceiling below
$4.0999995$. In particular the following implication applies
even though $Z$ does not respect the stricter $4.09999$ cap.

**Conditional consequence.** If one of $Z,\bar Z,S$ has the
[stable projection property (H)](../2026-12-21-transfer/README.md),
then every rational of denominator at most 220 in $[4.1,4.52]$
is interior to $L_3\cap M_3$.

Use the length-nine suffix graph in each case. By
[the return test](joins.py), from the all-2s vertex $o$ every
binary word is readable, and adding `22` to such a word
returns to $o$. Moreover every vertex can reach $o$ in at most
four digits in all three cases. The `R` key in [the results](joins.json)
refers to $\bar Z$.
Thus the independent adjustment of past shapes and coefficients
from Section 2 of the transfer proof applies. A minimized
deterministic graph is sufficient, since every transition path
lifts from every representative of a class. In particular
(H) at a minimized state lifts with the same past by finite
branching and suffix synchronization. Alternatively impose (H)
directly in the word graph.

Keep the 6,184 rational entries, two paired returns, sign tests
and irrational two-logarithm argument of Sections 3 and 4 there.
After each auxiliary exit use 64 twos and then the chosen
background from $o$ on each side. The extra fixed prefix
just composes the maps with a nonsingular digit map, so the
open-parameter argument is unchanged. Both arms can use the
same language **outwards**. For the left part, compare with
a reversal of a bilateral word of the background. Reversal
preserves all heights up to reindexing because it exchanges
the two summands. There is no need for the reversed word to be
in that same outward language.

The previous comparison inside the rational prefixes uses the
continuations by all 2s and gives $q-10^{-3}$ away from the mark,
where $q$ is the rational center. For the background compare
with the word completed towards the center by all 2s. The bound
is $4.0999995$ there. For concatenation, truncate the outward
parts farther and farther, always using a bounded return to
$o$, then the separating runs of twos. The finite background
pieces surrounded on both sides by all 2s obey their original
ceiling. In all comparisons at least 32 neighboring digits on
each side agree, so the error is at most $2^{2-32}<10^{-9}$.
The separating digits are safe themselves. Thus all noncentral
positions stay below $q-4\cdot10^{-7}$, enough when realizing
values within $3\cdot10^{-7}$ of $q$. At the marks the values
in the concatenated word tend to the required value. This
proves the conditional consequence using the original proof of
membership of the center itself.

[The containment check](joins.json) also shows that the optimal
five-digit model lies in the seven-digit one, which lies in the
eight-digit one, which lies in $S$. Each inclusion is strict by
the dimension brackets. The five-digit model is absent as a
subshift of $Z$, and the symmetric and asymmetric nine-digit
optima are incomparable. The containment test checks every
defining ban in the proposed larger model for occurrence in the
proposed smaller one, from all live vertices.

No statement of (H) for any of these models follows from the
maxima, inclusions or dimensions.
