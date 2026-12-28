# Two cuts at a prescribed scale

Use the [notation and hypotheses](README.md). Choose a graph $Y=A(u,k)$
from the [split lemma](../2026-12-28-bands/check.md#the-graph-argument)
at $t$, in both directions. Thus $u>t$, $X_u\subseteq Y$,
and all its bilateral paths use digits at most 3. At a split into
two outward continuations with a **common infinite past** in $Y$,
a limiting separator lies between their fractions, possibly at one
endpoint. It has arbitrarily long initial segments with finite endings
followed by $2^\infty$. With the given past every newly added position
of each of these versions has height at most a fixed $c<t$.
This uses the interval-specific verifications in the split lemma.

Choose $R_0>0$ sufficiently small. We may require
$10^6 R_0^2<1/2$, $t+R_0<u$, $4R_0<t-c$, and
$[t-3R_0,t+3R_0]\subset (4.082,4.52173)$.
Two ternary fractions at distance $\le 2R_0$ must share at least
$2k+2$ digits. The latter holds after shrinking $R_0$ by separation
of the finitely many disjoint cylinders. In particular, the center
digit of any witness under consideration is 3, since a 1 or 2 has
height below 4.

## Claim

Fix $0<R\le R_0$,
$$
                 \max(10^6 R^3,32\epsilon)\le r\le R.
$$
Take a finite sample of $D_t(\epsilon)$ with first coordinates $x_i$
in some interval of length $R$ and pairwise distances
$|x_i-x_j|\ge r$. Put $h=\lceil\log_2(1024 R/r)\rceil$.
If its size exceeds
$$
                2+ 6(1+2h)(1+\lfloor\log_2(R/r)\rfloor),          \tag{1}
$$
there are two words, equal to 2 outside finite blocks, with maxima
respectively in
$$
       (t-2R,t-r/4),\qquad (t+r/4,t+2R).                        \tag{2}
$$
For the second word the central digit is the strict maximum site and
all other heights are less than $t-r/4$.

Write the second coordinates as
$y_i=t-3-x_i+\xi_i$, $|\xi_i|\le\epsilon$.
They are in the opposite order and are separated by at least $15r/16$.
Their diameter is at most $2R$. Choose one entire witnessing word
per pair. We use $h_i$ for a site height and $h$ for the integer in (1).

## Prefix estimates

For a digit $d$ let $F_d(z)=1/(d+z)$, and compose a word in order
from the left. For a prefix of length $j$ let $q_j$ be its continuant
denominator, $q_0=1$. On $[0,1]$ the absolute derivative is between
$1/(4q_j^2)$ and $1/q_j^2$. The interval $J=[1/4,4/5]$ contains
the ternary fractions. Its three digit images are disjoint with
smallest gap $9/182>1/25$.

For **either** coordinate, a subcollection with longest common prefix
of length $m$ and at least two members therefore satisfies
$$
              \frac{1}{100q_m^2}\le 2R.                         \tag{3}
$$
Indeed two fractions split immediately after that prefix. Since
$q_{m+h}\ge 2^{\lfloor h/2\rfloor}q_m$, each cylinder another $h$
levels down has diameter at most $400R\,2^{-h}<15r/16$.
Thus the prefix tree of the subcollection needs at most $h$ levels
after the common prefix to distinguish all its members.
If no split has two different children each containing at least
two members, at each step there is at most one nonsingleton
child. There are then at most $1+2h$ leaves, by induction
with at most three children at each step.

## Choosing cuts with room on both sides

Order the sample by $x$. Let $a_0,a_1$ be its minimum and maximum.
Apart from the two extremes, each point is at distance at least $r$
from both. Group these other points by the nearer endpoint (break
ties in any fixed way) and by the dyadic range $[d,2d)$ of that
distance, $d=2^j r$ with $j\ge0$.
There are at most $2(1+\lfloor\log_2(R/r)\rfloor)$ groups.
In each group the first coordinates belong to an interval of
length $\le d$ in $[a_0+d,a_1-d]$. By (1) one group has more than $3(1+2h)$
points, so it can be divided into two consecutive parts, lower and upper,
of size $>1+2h$ each.

For the downward construction use the **first** coordinates in
the lower part and the **second** coordinates in the upper part.
For the upward construction interchange the parts.
For each chosen arm use a split in its own prefix tree with two
children having at least two members each. Retain the common prefix
through this node, cutting just before the differing digits. Of
these two children order their coordinate intervals from small
to large, including the parity reversal due to the prefix.
Apply the separator to the largest sample value in the lower
child and the smallest in the upper. The limiting coordinate
after prefixing the separator lies between these values. Hence
on each arm we have two original coordinates, one below and
one above the new one by **at least $15r/16$**, sharing the
whole retained prefix. Indeed we can use a second element of
each of the same two children. This is why equality with a
separator is harmless.

At either cut the selected witnesses agree on the last $2k+2$
retained digits. We may give the second continuation the entire
past of the first. All crossing windows of the graph test agree
with windows of the second word, and the rest occur on one of the
two words. Thus the common-past hypothesis really holds.
Use the first word's past in the separator lemma. Changing the
opposite fraction later by $\delta$ affects each new position
by at most $|\delta|$, by the 1-Lipschitz prefix maps.

Write $X,Y'$ for the new left and right fractions with limiting
separators. They satisfy
$$
 X\in\operatorname{hull}\{x_i:i\text{ in the chosen left part}\},
 \quad Y'\in\operatorname{hull}\{y_i:i\text{ in the chosen right part}\}.
$$
Consequently $3+X+Y'$ is in $[t-R-\epsilon,t-r+\epsilon]$
for the downward choice, or $[t+r-\epsilon,t+R+\epsilon]$ for
the upward choice. We next show that *every other retained site*
has height at most $t-r/2$ in both cases.

## Every retained noncentral height

On one arm write $U$ for its coordinate and $V'$ for the opposite
one. Write $u_1,\ldots,u_p$ for the retained digits
of this arm in outward order. At distance $1\le j\le p$ from
the center the height is
$$
  u_j+P_j^{-1}(U)+Q_j(V'),\qquad
  P_j=F_{u_1\ldots u_j},\quad Q_j=F_{u_{j-1}\ldots u_1 3}.
$$
The subscript of $Q_1$ is just the central 3. Its general
denominator is at least $3q_{j-1}$ by invariance of the
continuant under reversal. In particular
$$
 |(P_j^{-1})'|\ge q_j^2,\qquad
 |Q_j'|\le \frac{1}{9q_{j-1}^2}
        \le \frac{16}{9q_j^2},
$$
using $q_j\le4q_{j-1}$. These bounds apply between any two
arguments we compare, because the corresponding own-arm
prefixes coincide through $j$.

Choose an old pair $(U_i,V_i)$ with the same prefix, on the
side which makes the first term $P_j^{-1}(U_i)$ larger
(above $U$ for even $j$, below it for odd $j$). The height
decreases by at least
$$
       q_j^2 |U-U_i|-\frac{|V'-V_i|}{9q_{j-1}^2}.              \tag{4}
$$

* For $j$ up to the common prefix of the **whole sample**
  on this arm, choose the relevant extreme of the whole sample.
  The two cut coordinates come from the same dyadic group.
  In particular $|3+X+Y'-t|\le d+\epsilon$,
  $|U-U_i|\ge d-2\epsilon$, and
  $|V'-V_i|\le |U-U_i|+d+2\epsilon\le3|U-U_i|$.
  Thus (4) is at least $2(d-2\epsilon)/3$.
* For larger $j$ through the cut use the appropriate one of
  the two comparison points at this split. By (3) for the
  whole sample, $q_j^{-2}\le200R$. Since $|V'-V_i|\le 2R$,
  the expression in (4) is at least
  $$
   q_j^2 \left(\frac{15r}{16}-\frac{32}{9}(200R)^2R\right)
            > \frac{3r}{4}.
  $$
  Here the lower restriction $r\ge10^6 R^3$ is essential.

Old heights are at most $t+\epsilon$, so the required upper
bound $t-r/2$ follows in both cases and on both arms.

Use the finite endings to approximate both limiting choices
with errors less than $r/16$ per coordinate at the center and
less than $r/8$ in each retained height. There are only
finitely many retained sites and both limiting expansions are
infinite. At all added sites the opposite change from the past
used for that separator affects height by at most $2R+r/16$.
Even with this error the bound $c+2R+r/16$ is below $t-r/2$.
This proves (2), including the global upper bounds on all positions.
For the downward choice the largest height may have moved to a
different site. It is attained, since the two tails are eventually
all 2 and the central height exceeds 4 (shrink $R_0$ if necessary).

The two resulting maxima are in $S$. In fact, repeat each finite
core periodically with longer and longer runs of 2 between copies.
For every fixed radius all windows then occur on the single padded
word, and a maximizing site is approximated. Thus the periodic maxima
converge to the padded maximum. Apply the
[principal height criterion](../2026-12-28-components/support.md#2-principal-heights).
This concludes the proof of the claim.
