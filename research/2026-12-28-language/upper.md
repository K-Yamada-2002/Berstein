# Reusing whole words between neighboring marked positions

Here is the upper bound for [the grammar theorem](README.md).
Write $q=4.1$, $E=\epsilon^{-\delta}$. Constants independent of
$\epsilon$ may be large. We need an upper bound on productions,
so an edge in an intermediate graph may spell a long fixed word.
We count the grammar needed to write those labels as well.

## 1. A finite comparison with few arm substrings

Use the following consequence of
[the finite comparison tree](../2026-12-20-fiber/size.md#1-三つの上界).
Work on a fixed auxiliary shift of finite type $B$ containing $X_q$,
obtained by imposing the 39 necessary bans and the four failed
entrance tests on the ternary alphabet. The latter exclude finite
words for which a rival is forced strictly above $q$.

There is a finite list of outward arm pairs with these properties.

1. At every 3 in a word of $B$, some pair of listed prefixes occurs.
   Throughout the two prefix cylinders, with remaining tails in
   $J=[5/19,19/24]$, either the central height is strictly on one
   side of $q$, or its range has width at most $\epsilon/2$.
2. From the end of each arm prefix one may remove at most $c_0$
   letters to obtain an initial arm segment of a marked exact
   witness in $X_q$. Bounded-length prefixes may be reduced to
   the empty word.
3. The total number of **distinct substrings** of all listed arm
   prefixes, including both orientations, is $O(E)$.

To see this, retain both signs of the comparison tree's exit
tests. Follow the live equality chart until an edge is missing
or $Q_uQ_v\ge48/\epsilon$. At a missing, locally admissible
edge use the
[finite separation calculation](../2026-12-20-fiber/escape.py).
It takes at most 21 additional digits in total to give a strict sign
on the remaining rectangle. Discard branches with a necessary ban.
At the size stopping condition, the ratio of the two denominators
is between $1/12$ and 12, giving width at most $24/(Q_uQ_v)$.
The first accepted entrance has bounded length. Every live prefix
following it admits an exact witness extension. Before entrance,
only a bounded number of digits enter the test. This proves the
first two properties. The comparison uses the central sum itself,
with the sign adjusted for any change of matrix sign.

For the third, every retained arm has $\ell_w=Q_w^{-2}\gtrsim\epsilon$
since overshoot at a single digit is bounded and the extra length
is bounded. Substrings also have scale at least that large, by
the continuant product inequality. After a bounded initial part,
each exact arm is a path in the deterministic 144-state component,
by [the projection theorem](../../theory/verified/sharp-pressure-410.md#2-fiber-regularity-and-finite-exits-to-all-binary-arms).
From any of its finitely many states there are $O(r^{-\delta})$
path words of scale in $[r,2r]$. Indeed the first stopping
count follows by regularity and only boundedly many more letters
fit in one such scale range. Summing the geometric series down
to scale $c\epsilon$ still gives $O(E)$. The bounded strings
at the two ends cost only a constant factor. Reversal does not
change the count. This proof of property 3 avoids multiplying by
the length of a typical word.

Build the trie of all arm prefixes in the list, using both sides.
At any proper prefix in the trie include all three children,
adding missing ones as terminal leaves. Stop at the first leaf,
continuing past a listed prefix when it also has descendants.
The resulting prefix code $\mathcal T$ classifies every infinite
arm. Its words have properties 2 and 3, with a possible extra
letter. In particular $\#\mathcal T=O(E)$. The two codewords
at a position refine its comparison in property 1. Call these
codewords its left and right classes.

## 2. Marking and the two approximations

Choose a large **fixed** radius $r$ and mark a site if the
maximum of its radius-$r$ height interval, using $J$ at both
ends, is at least $q-1/r$. Thus every unmarked site has height
strictly below $q$, and the lower bound for the height at any
mark tends to $q$ as $r$ grows. All marks are 3s. Choose $r$
large enough that each marked height exceeds 4.099131, and so
that no two marks in a word of $X_q$ occur at distances 1 through
7. The second condition is possible. Otherwise take a sequence
of radii tending to infinity and a centered convergent subsequence
with fixed such distance. It gives two simultaneous heights
$q$ in $X_q$, contrary to the
[uniform noncentral bound](../../theory/verified/sharp-pressure-410.md#1-independent-exact-reconstruction-of-the-41-witness-fiber).
Impose this finite separation also in $B$.

Between any two consecutive marks the full class read toward
the other mark extends at most a **constant** number $C$ of
digits beyond the intervening unmarked word. In fact a class
word, except for the last $c_0+1$ letters, agrees with an exact
arm from $X_q$. If another mark occurred with more than
$c_0+1+7$ letters still to read, its radius-seven window would
lie entirely in that arm, since it is at distance at least 8.
Every such window at a 3 gives an upper bound below 4.099131
for all completions, by the bulk tests of the projection theorem.
This contradicts marking. For example take $C=c_0+10$.

At each mark require one of the following tests for its two
classes, fixing which test to use for the entire shift.

* For an outer approximation use **minimum** central height
  at most $q$ on the two independent class cylinders.
* For an inner approximation use **maximum** central height
  at most $q$ there.

By property 1, the outer approximation contains $X_q$ and lies
in $X_{q+\epsilon}$, and the inner contains $X_{q-\epsilon}$
and lies in $X_q$. Indeed if a comparison straddles $q$ its
width is at most $\epsilon/2$. Each approximation is of finite
type, since the radius, preliminary constraints and codeword
lengths are bounded for fixed $\epsilon$.

Importantly, both tests are monotone after ordering the classes
by their fractional cylinders. For any incoming class, allowed
outgoing classes form an initial segment. Thus $O(E)$ intermediate
vertices and edges suffice for this relation: enter a chain at
the last acceptable index, follow edges toward smaller indices
and exit at any chosen index. If none is acceptable there is
no entry.

## 3. Spelling the intervening word

Decorate each marked digit with its fixed surrounding window
of radius at least $\max(r,C)$. Unmarked digits are left undecorated.
Requiring exactly the correct decoration and the preliminary
constraints in $B$ is a fixed finite-type condition, handled
at the end by a product with a fixed digit automaton.

Use ports at marks to implement the relation of Section 2, spelling
the decorated marked digit exactly once. Between successive
marks with fixed decorations, we need to spell the unmarked word
$w$ from a port specifying its forward class $u$ to one specifying
its backward class $v$. All pairs of decorations cost only a
constant factor. The class at the beginning must be a prefix of
$w$ followed by the next mark and its following digits. The other
class has the analogous condition for $\widetilde w$ followed
by the previous mark and its preceding digits. There are three
cases.

* **At least one class reaches the next mark.** If $|u|>|w|$,
  $w$ is obtained by deleting between 1 and $C$ letters at the end
  of $u$. Check the remainder against the next decoration. For each
  such choice the other class is uniquely determined if it exists:
  read $\widetilde w$ and up to $C$ letters supplied by the earlier
  decoration. Use one transition spelling $w$. Include also the
  reverse version with $|v|>|w|$. There are $O(E)$ transitions
  since the number of deletions is bounded independently of $E$.
* **Disjoint classes.** Spell $u$, any number of ordinary digits,
  then $\widetilde v$. Use a common middle vertex with ordinary
  digit loops and no memory of $u$. This costs $O(E)$.
* **Overlapping classes.** Here $w$ begins in $u$, ends in
  $\widetilde v$ and $|w|<|u|+|v|$, with both words contained
  in $w$. First spell all of $u$, arriving at a vertex for the
  suffix $u$ itself. A graph of all nonempty suffixes of all
  class words permits dropping the first letter via an
  empty-label edge. At any common string $s$ pass by an empty
  edge to the trie of prefixes of all $\widetilde v$ at node $s$.
  Walk down that trie spelling only the remaining letters to
  any terminal $\widetilde v$, with an exit to the port for $v$.
  Every spelling has the required overlap, and every possible
  nonempty overlap can be used. The sets of suffixes and prefixes
  have size $O(E)$ by property 3. This accounts for all cases
  of one contained class equaling the entire gap as well.

Unbounded unmarked parts use the ordinary digit loops of the
disjoint case. They allow an infinite tail after spelling $u$,
an infinite past before spelling $\widetilde v$, and a bilateral
unmarked word. There is no directed cycle made only of empty
labels. Indeed the suffix links strictly shorten, the trie
edges lengthen while spelling digits, and every crossing of a
mark spells a digit. Thus bilateral paths give well-defined
bilateral words. Conversely any desired decorated word has
such a path by choosing its actual classes and the appropriate
gap cases, including when marks occur in only one direction.

## 4. From these transitions to productions

All long labels are class words, their prefixes or reversals.
There are $O(E)$ distinct prefixes of those labels together.
One nonterminal per prefix spells it from the preceding prefix
and the last letter. This gives an acyclic collection of $O(E)$
binary productions. Take the product of the intermediate graph
with a fixed finite automaton enforcing the local constraints
of Section 3. For a long fixed label precompute all possible
pairs of entry and exit states along that label. This multiplies
the number of vertices and transitions by only a constant, and
does not require spelling the label anew on each edge.

Restrict to the part of the graph on bilateral paths. This can
be done by keeping vertices reachable from a cycle and able to
reach a cycle. Use one variable per vertex for the labels of
finite paths starting there, with an empty alternative, and a
production for each edge consisting of its label variable and
the next vertex variable. Allow any starting vertex. There are
$O(E)$ productions, but a desired factor may start or finish
inside a long label. Take the closure under finite factors of
this grammar. For each variable include variants giving prefixes,
suffixes and factors of its possible words. At a binary production
$A\to BC$ a factor comes from a factor of either child or a suffix
of the first followed by a prefix of the second. A prefix is a
prefix of the first child or the whole first child followed by
a prefix of the second, and similarly for suffixes. All variables
used are productive. The terminal, empty and unary cases are
immediate. This uses a constant number of rules per original
rule. Erasing the decoration in terminal outputs has the same
bound. The result is exactly the factor language, since every
finite path retained can be extended bilaterally, and every
finite factor is covered by a finite path.

This proves $g(\epsilon)=O(E)$ even for the two stronger choices
of subshift in Section 2.
