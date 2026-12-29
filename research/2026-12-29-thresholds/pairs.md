# Two close peaks and a grammar lower bound at 431/100

Here $X_t$ is the **full** height sublevel shift and
$\mathcal L(X_t)$ its finite factors. Write $g_q(\epsilon)$ for
the smallest number of rules of a context-free grammar in the
[previous model](../2026-12-28-language/README.md) for a language
$\mathcal A$ satisfying
$$
     \mathcal L(X_{q-\epsilon})\subseteq\mathcal A
       \subseteq\mathcal L(X_{q+\epsilon}).
$$
At $q=431/100$ we prove for **some $\beta>0.13$**
$$
                      g_q(\epsilon)\gg\epsilon^{-\beta}.
$$
We give the details of the reduction to the
[earlier two-orientation argument](../2026-12-28-language/dual.md).
The new inputs are a larger family of digit blocks, variable
lengths at a common geometric scale, and paths with two sites in
the same ordinary graph. No assertion of an optimal exponent is
needed. The bound holds also with the inner condition for a strict
supremum below $q-\epsilon$.

## Opposite orientation

Use $M,X,Y,P,Q$ from [the equality construction](middle.md).
An index word such as $w$ acts by concatenation, including all
the digits of each listed block. Tilde means digit reversal,
including reversal of the order of the blocks. Set
$$
 A=3322312233,\qquad B=11311213311311,\qquad
 X'=XA,\qquad Y'=YB,\qquad
 M^*=\begin{pmatrix}89&15\\-14&110\end{pmatrix}.
$$
This last matrix is projectively $M^{-t}$. Direct multiplication
checks
$$
 R F_{X'}=F_{Y'} M^*,\qquad M^* F_{\widetilde{P_i}}
                          = F_{\widetilde{Q_i}}M^* .
$$
For the second identities one may also transpose the original
ones, since the digit matrices are symmetric. The map $M^*$ is
finite on $[0,1]$ and sends 0 into this interval. Hence infinite
concatenations also give exact equality in this orientation.

More importantly, in the same 78-vertex component $G$ with
the detector of [the first theorem](plateau.md) we have
$$
 41\xrightarrow{\widetilde X\,3\,Y}52,\qquad
 52\xrightarrow{\widetilde {Y'}\,3\,X'}41 .
$$
There is one hit on each arrow, exactly at the site of the marked 3.
The surrounding loops can be taken arbitrarily as
$\widetilde P_i$ at 41 and $Q_i$ at 52. Thus in any concatenation
of this form between bi-infinite loop paths **only those two
marked heights** can exceed 4.30. The states and hit on the second
arrow are tested by the finite function
[second](middle.py), including the reversal on $B$.
For the isolated second orientation one can also use
$30\to42$ on $\widetilde{X'}\,3\,Y'$ with loops $P_i$
at 30 and $\widetilde{Q_i}$ keeping the set $\{42,59\}$.

## Marks just below the threshold

Write $s_0>0.13$ for the exponent in the
[mass proof](middle.md#dimension-of-the-equality-set).
For small $r>0$ take all index words $w$ stopping at the first
$\ell_{P_w}\le r$. Each scale, including $\ell_{Q_w}$, is
comparable to $r$. Constants can depend on the list.
The probability of each stopped word is at most $C r^{s_0}$.
Hence there are $\gg r^{-s_0}$ such words. The $Q_w$ are
distinct since the right labels form a prefix code.
There are $O(\log(1/r))$ possible lengths, by exponential
contraction. Retain a common length losing at most that factor.
All retained $P_w$ have the same parity of length as these
$Q_w$, by the matrix identities.

Designate the first two rows as symbols 0 and 1. Write $D,E$
for choices of `01` or `10`, and $D',E'$ for the opposite
choices. Let $a,b$ be positive even constants to be fixed, with
$$
               H=0^a D 0^b,\qquad J=0^b E 0^a.
$$
Use the following digits between the two marked 3s and outside them.

* Middle from left to right, $Y Q_H Q_w Q_J \widetilde{Y'}$.
* Left exterior, read outward, $X P_H P_w P_{0^b E' 0^a}$.
* Right exterior, read outward,
  $X'\widetilde{P_J}\,\widetilde{P_w}\,\widetilde{P_{0^a D' 0^b}}$.

For the lower inclusion complete the outer ends by any allowed
loops at 41. This gives exactly the paths of the first section.
All estimates at the two marks will hold even with arbitrary
exteriors on four digits, on the invariant interval
$[1/5,5/6]$ whose first-digit images are disjoint.
A digit at least 5 is impossible for $q+\epsilon$ small enough.

Compare at the first mark to the exact choice $HwJ$ with an
infinite continuation of matched blocks. With
$L=\ell_{Y Q_H}$, the change from the switch $E\to E'$ on
the left has absolute size comparable to
$$
                   L r\,\ell_{P_{0^b}}.                 \tag{1}
$$
This uses uniform scale comparison of $P$ and $Q$ on any product
and digit separation at the two distinct switched words. The
choice of $E$ can make the change negative. The effect of the
interior continuation beyond $Q_J$ is at most a constant times
(1) times $\ell_{P_{0^a}}$. At the second mark use the corresponding
reversed comparison with $L'=\ell_{Y'\widetilde{Q_J}}$.
The exterior switch $D\to D'$ can independently be made negative
with size comparable to $L' r\,\ell_{P_{0^b}}$.
The parity in either choice does not depend on the order in the
other switch. The constants are uniform in $a,b,r$, since the
number of pieces being joined in the estimates is bounded.
Choose $a$ large enough to make both deficits positive and
comparable to their indicated sizes. With $b$ also fixed, the two
deficits are bounded below by a common positive multiple of $r$.

## Forcing many different binary productions

Use the fixed-block transformation in the
[grammar argument](../2026-12-28-language/lower.md#3-grammar-interchanges).
Designate the two blocks
$\widetilde X\,3\,Y Q_H$ and $Q_J\widetilde{Y'}\,3\,X'$
and replace them in order by new single terminals. Their lengths
are independent of $r$, with at most two choices of parity.
The construction allows all possible placements. In a grammar
with at most two right-hand symbols per rule, copying variables
with a pair of states of the fixed transducer costs only a
constant factor. Expanding the two new terminals in any output
recovers a word of the original language.

In one accepting parse per transformed word take the lowest common
ancestor of the two new terminals. Record its binary production
and the cut position in $Q_w$, including the two end possibilities.
Suppose two distinct words have the same record. If their suffixes
after the cut differ, exchange the two right subtrees. In one word
the interior contribution at the first mark increases by at least
$c L r$ for a constant $c>0$. The first difference is inside
$Q_w$, since the lengths agree. The common prefix at that mark
has scale at least $\ell_{YQ_H Q_w}$, and all later digits are
allowed in the separation bound. The left exterior stays fixed
through the last retained block. If the suffixes are identical
the prefixes must differ, so the left subtrees can instead be
exchanged and the same estimate from the second mark gives
$c L' r$. Both increases dominate the deficits for $b$ large,
fixed after $a$. This gives excess $\gg r$ for every completion,
even accounting for arbitrary digits beyond the finite factors.

Take $r=K\epsilon$ for a sufficiently large fixed $K$. Every
original factor is required by the inner condition. The exchange
above would force a factor forbidden by the outer one. Hence all
records are distinct. The number of cut positions per rule is
$O(\log(1/r))$. Including the earlier length selection, this gives
$$
             g_q(\epsilon)\gg
             \frac{\epsilon^{-s_0}}{(1+\log(1/\epsilon))^2}.
$$
Take any $\beta$ strictly between $0.13$ and $s_0$. In particular
the exact factor language is not context-free, a qualitative
conclusion already known here from the
[uniform argument](../2026-12-28-language/dual.md).
