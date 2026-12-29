# Actual words, rival positions and finite exits

Use $A,B,Z,P,T$ from [the fold](fold.md). Each assertion below
permits independent codes on the two sides. All its heights are
in $S\cap L_3\cap M_3$, where $S$ is the support of the variation
of the arm dimension function $d$. See the final step below.

## Short examples without a graph

For $q=41/10$ start with $A=12122,B=21221$. For $q=43/10$ start
with $A=12111111122,B=112132221$. Append any finite succession
of paired strings
$$
          (21122,12221),\qquad (1122122,2211221).
$$
The matrix identity is preserved by the two intertwining tests
in [the checker](marks.py). For the short examples use just one
resulting pair per list and both choices of the free digit.
For the first $q$ all noncentral digits are binary. For the
second $q$ the only noncentral 3s are in the displayed $B$ or its
complement `22132221`, including reversals. For any exterior
they have height below $4.14$ by the finite tests. These bounds
persist after continuing with constant 2s at either outer block
boundary. The right and left arms at the mark start with the
displayed $A,B$, which can be continued to exact $q$ by the
first periodic pair. The height is within $\ell_A+\ell_B<.01$
of $q$ by the continuant bounds. This gives a strict margin
in both examples.

Here are explicit sequences using just $j$ copies of the first
pair. The integer $m_j$ in (3) of the fold obeys
$$
       m_{j+2}=36m_{j+1}+m_j,\quad
       (m_0,m_1)=
       \begin{cases}
         (10,360) & (41/10),\\
         (182,6556)&(43/10).
       \end{cases}
$$
This follows by Cayley–Hamilton from the trace and determinant of
$[12221]$. The values alternate as
$q+(-1)^{j+1}/(105m_j^2)$. In particular even $j$ for the first
sequence gives heights **below** the target interval.
The [output](verification.json) includes the first four pairs
for each starting point.

## Returning from all marks at 4.1 and 4.3

Use the [two accepted paired graphs](../2026-12-29-tangencies/pasts.md).
Here $A$ is stream 0 and $B$ is stream 1. The two initial
two-digit words always consist of `12` and one of `21` for $4.1$
or `11` for $4.3$, in either order. Orient by reflection so $A$
starts with `12`. There are 101 or 19 such entrances. At the end
of a path to the indicated recurrent vertex, complete both periods
as in the cited calculation and append 12 or 13 further periods
of $(21122,12221)$. Thus $[B]H=C[A]$, the pair with infinite
periods is an actual $q$-pair, and the last 60 or more digits on
both sides are binary. In this construction use one resulting
pair per list with the two free digits.

We check the noncentral sites of both seam types
$$
                            B^* 3 A,\qquad Z^* s A.
$$
First suppose that the original outward paths go on to infinity
as in the paired graph. At the marked seam the
[mixed estimate](../2026-12-28-double-430/mixed.md)
gives $A_q<q-1/50000$ at all rivals. At the ordinary seam
use the following finite test, independently on each side.

1. Follow the indicated stream from each entrance. On the $A$
   side keep its emitted prefix $w$ as $z$. On the $B$ side
   take $z=\bar w$. Starting at the seam, the inner continuation
   before this word has a digit $s$ followed by any tail in $J$.
   At each visible 3 use both actual finite prefixes on its
   sides, including $s$ on the inward side, with the two exterior
   fractions bounded independently by $J$. The other visible
   digits have height below 4.
2. For sites farther out use the common suffix $v$ of $z,w$ made
   by deleting the first two digits of $z$ (just the first one on
   the complemented side at $4.3$). The two possible inward tails
   after reading that suffix in reverse lie in $F_{v^*}(J)$.
   Any further common digits contract. The original height
   bound $A_q$ plus twice the diameter of that interval therefore
   suffices. The spare factor of two is harmless.
3. Require a bound below $q-1/50000$ in both steps. Otherwise
   extend by all possible single digits on the chosen stream,
   retaining every reachable paired state. This terminates by
   length 21 for $4.1$ and 18 for $4.3$. For each of $s=1,2$
   the two sides visit 160 and 166 cases at $4.1$, or 41 and
   43 at $4.3$. The least remaining margin over all these tests
   exceeds $2^{-45}$. These bounds only use the digit before
   $z$, with any remaining past. At the left outer end use
   an extra 2 before $A$ and at the right outer end a 2 before
   $Z$, in the respective outward readings.

All new digits in $U$ or the long terminal pairs are binary.
Changing a continuation after the terminal pairs affects any
earlier 3 through at least 60 unchanged digits in that direction,
a cost at most $2^{-59}$. At the marked seam use this on both
sides, together with $A_q+10^{-6}<q-1/50000$ from the parent
test. At an ordinary seam only the outward direction needs this
allowance. The bound $q-1/50000$ thus holds throughout and the
marked height differs from $q$ by at most $2^{-58}$. The same
proof works at any truncation beyond one complete ordinary block
on each side with constant 2s outside.

## A larger family at 31/7

Use the lower paired graph for $31/7$ from the
[small-denominator slope tests](../2026-12-28-steep/graphs.md).
The live graph has 1,193 states. Starting from the eight-digit
entrance, its state 201 is reached by the full prefixes
$$
 A_0=1221121111131,\qquad B_0=121111121122113.
$$
At this state $H$ is exactly the matrix in (4) of the fold.
From there take arbitrary paired returns to that same state.
They preserve the residual up to sign by propagation of the
bilinear equation. The [checker](marks.py) compares that
convention at every edge using one first path per state.
The negative sign is impossible since the first identity in (2)
would make $7D$ negative.

The single-word bans in this graph are symmetric under reversal
and have length at most nine. Every legal radius-four window
centered on 3 gives an upper bound $377849/85340<q-1/1100$.
At the join $A\,2\,B^*$, both single states at 201 have longest
proper-prefix suffixes `31` and `13` respectively. It suffices to
test `31`, `2`, and `13` reversed as a single word. Indeed a ban
crossing the inserted 2 has any nonempty part on either arm
equal to an active proper prefix in the outward reading, by
reversal. Those suffixes are contained in the longest ones.
The same check applies with $Z$ in place of $B$ since its last
eight digits are unchanged. Away from the join, any new ban
in $Z$ would have to occur within $\bar B_0$, also checked.

The other ordinary joins are covered by
$\bar B_0^* s A_0$, $2^{10}A_0$, and $\bar B_0^* 2^{10}$, since both
prefixes have at least nine digits even after complementation.
In these expressions the star reverses the **complemented**
word. This checks arbitrary successive blocks and the two
outer exits. Within four sites of the marked 3 the finite
prefixes give a direct strict bound even with arbitrary exterior,
except for the mark itself. Other windows lie wholly on one side
of the mark. Consequently every noncentral site has the asserted
strict ceiling.

The original paired prefixes can be continued to an exact pair
at $q$ by infinite returns. Therefore any marked height obtained
here is within $\ell_{A_0}+\ell_{B_0}<10^{-6}$ of $q$. This
argument still works with different blocks or digits on the
two sides. Thus all heights in the mixed set of the fold are
strict maxima.

## Passing to the spectra

For each choice of the infinite codes, truncate in both directions
at complete ordinary blocks and then use all 2s. The finite exits
above still bound all competitors. The heights converge to the
specified maximum, so it is in the [support of variation](../2026-12-28-components/refinement.md#results)
by the characterization with finite 2-padded words. It belongs
to $M_3$ by the actual infinite codes and to $L_3$ by concatenating
increasingly long such finite blocks separated by growing runs
of 2s. Every fixed-radius window at sufficiently late noncentral
positions is one in a padded word off the mark, or a window of
2s. Uniform convergence as the window radius grows bounds the
limsup away from the marks.
