# The finite tests on the upper part of a gap

For every fixed gap $(a,b)$ with $4<a<b$, $a<c<b$ and $P>0$,
we have for all sufficiently large $Q$
$$
             M[Q]\cap[c,b]\ \subset\
                    [b-(\log Q)^{-P},b].                        \tag{7}
$$
Thus convergence on this side is faster than every inverse
power of the logarithm. The constants are not uniform in the
gap. In particular the assertion does not imply that the
known finite cutoff suffices on the Berstein interval.

## If a finite solution remains below the endpoint

Suppose $t\in M[Q]\cap[c,b)$ and put $\Delta=(b-t)/2$.
By compactness $\Delta$ tends uniformly to zero as $Q\to\infty$
in this problem. Otherwise a subsequence of solutions would give
a member of $M$ in a compact subinterval of the gap.
Use [the long segment](left.md#a-long-segment-from-any-finite-solution)
and [the local marker](local.md) with $a+2\eta<c$. If
$\Delta\le C Q^{-\xi}$ we already have (7). Otherwise, with
appropriate constants, we have a bilateral word over $1,\dots,A$
with a central marker and
$$
              h_i\le b-\Delta\quad(-N\le i\le N),
                     \qquad N\gg\log Q .                        \tag{8}
$$
We show that $N$ can be at most $(1/\Delta)^{o(1)}$,
uniformly over such words.

Take an integer $m=\lceil\log_2(128/\Delta)\rceil$ throughout.
We can assume $m$ large and $N$ larger than any fixed multiple
of $m$ needed below. Otherwise the desired bound already holds.
A right continuation means keeping all digits through position
$m$, including the entire left half, and obtaining
$h_i\le b-\Delta/2$ for every $i\ge0$. Use the reflected
definition on the left. If both continuations exist, combine
their two halves. On each side including zero, the opposite
change affects height by at most $2^{1-m}<\Delta/4$. The
central marker stays unchanged. This gives a bilateral word
of Markov value in $(a,b)$, which is impossible. Reflect if
necessary so that no right continuation exists.

We will prove that only $\exp(o(m))$ different words of length
$2m$ occur at cuts $i$ on this side with
$$
                  D m\le i\le N-D m,                             \tag{9}
$$
where $D$ is a sufficiently large constant independent of $m$.
The word at a cut consists of the next $2m$ digits. The count
holds even over all the words with these hypotheses.
It gives the claimed bound on $N$. Indeed otherwise two such
cuts have identical words. From the first cut repeat periodically
the segment up to the second cut. This is a right continuation.
To check it, each centered window of radius $m$ on the altered
side copies a window within (8). If its first position is before
or at the first cut, the original continuation agrees for $2m$
more digits by the repeat. Otherwise translate by a multiple of
the period to start in the copied segment and use the same
agreement. This works also for periods shorter than $2m$ by
iterating the equality of the blocks. The change in the
corresponding height is at most $2^{2-m}<\Delta/2$.

## What prevents continuation at a cut

Fix a large integer $L$ and let
$B=\lceil2L\log_2(A+1)\rceil+6$.
Set $V=A^{2k}+1$, where $k$ is the
marker radius. At a cut $n$ within a block in (9), call
the cut marked ahead if a marker occurs at any position
$n+1,\ldots,n+B+V$. When this fails there exists an infinite
extension beyond $n$ agreeing on the first $B$ digits and
having no marked sites after $n$. Indeed use the graph of
overlapping $2k$-windows, with edges the unmarked centered
windows. Repeat a cycle after the first $B$ steps of the given
path. In particular this retains at least the desired digits
and the windows crossing the cut. Every site beyond the cut
has new height $\le a+2\eta<b-\Delta/2$ for small $\Delta$.

For each such cut choose one of these extensions. Since it
cannot give a right continuation, there is an index
$0\le j\le n$ with $h'_j>b-\Delta/2$ in the extension.
In the original word,
$$
 \Delta\le b-h_j <\Delta/2+
       2^{1-B}\ell_{w_{j+1}\ldots w_n}.
$$
The derivative bound on the intervening prefix gives the last
term. Thus every such obstruction satisfies
$$
 n-j\le m,\qquad
             b-h_j\le 2^{2-B}\ell_{w_{j+1}\ldots w_n}.           \tag{10}
$$
Call $j$ a blocking index for the chosen extension.

## Coding one block

Fix $i$ as in (9). We encode the digits $i+1,\ldots,i+2m$.
There is a separate first step to take care of arbitrarily
long dependence on the past.

Set $C_4=\lceil 2\log_2(A+1)\rceil$. Call a cut $n$ remote
if it is not marked ahead and has a blocking index $j$ with
$$
                       j-i<C_4(n-j).                            \tag{11}
$$
This includes dependence on digits before $i$, and also
dependence on somewhat later digits if their distance from
the cut is large.

* Within the block take the **last** remote cut $n$ and
  choose one such $j$. Record their offsets, using $O(m^2)$
  possibilities by (10). By (6) of
  [the local estimate](local.md#near-the-height-of-the-endpoint),
  the substring $w_{j+1}\ldots w_n$ has at most
  $\exp(o(n-j))$ possibilities as $n-j$ grows. Here $D$ in
  (9) is large enough for the local cap in (6), which can
  use $C_2=4$ independently of $L$. Record this substring
  and the **next** digit separately. This encodes all required
  digits from $\max(i,j)+1$ through $n+1$.
* Repeat on the still unencoded prefix through $j$ if $j>i$,
  keeping the same initial cut $i$ in (11). By (11) each
  repetition leaves a prefix of length less than $C_4/(C_4+1)$
  times the previous length. Thus there are $O(\log(2m))$
  repetitions. All offsets and extra digits together cost
  $\exp(O(\log^2(2m)))$ possibilities. The selected substrings
  are disjoint and have total length at most $3m$, including
  any portion before $i$. The product of the dictionary sizes
  is $\exp(o(m))$ by bounding each size by
  $C_\epsilon\exp(\epsilon(n-j))$ and taking $\epsilon$
  arbitrarily small.
* What remains is a union of $O(\log(2m))$ stretches of digits
  whose preceding cuts are not remote. Read from left to right,
  inserting recorded pieces when reached. Record a bounded
  initial past through $i$ as specified below, at cost depending
  on $L$ only. In each unrecorded stretch start with the cut
  preceding it and advance $L$ positions at a time, recording
  any final shorter part literally.

If a visited cut $n$ is marked ahead, use the
[finite prediction](local.md#prediction-near-markers) with
this event, length $L$, and $\epsilon=L^{-2}$ over the full
interval of $2m$ cuts. Record the table once and indicate
success or failure at each such step, giving $L$ digits at
failure. The total number of failures is at most $2m/L^2$.

Otherwise a blocking index exists, and it satisfies
$j-i\ge C_4(n-j)$ since the cut is not remote. Consider all
indices satisfying that reversed inequality with $i\le j\le n$.
Let $v\in[0,1]$ denote a candidate fractional tail after $n$.
Calculate the functions $g_j(v)$ giving $h_j$, replacing the
past before the recorded digits through $i$ by all ones.
Record enough digits for the prediction table and at least
$B+6$ past digits. Then the past error at $j$ is at most
$$
 2^{-B-4-(j-i)}\le 2^{-B-4}(A+1)^{-2(n-j)}
                  \le 2^{-B-4}\ell_{w_{j+1}\dots w_n}.
$$
Thus the interval of $v$ satisfying
$$
        g_j(v)\le b+2^{-B-4}\ell_{w_{j+1}\dots w_n}
                         \quad\text{for all these }j             \tag{12}
$$
contains the actual fractional tail $z$ by (8). Each function
is monotone with derivative of magnitude at least
$\ell_{w_{j+1}\dots w_n}/4$.

At the tail $z'$ of the marker-free replacement, one of these
constraints is violated or has slack at most
$\Delta/2+2^{-B-3}\ell_{w_{j+1}\dots w_n}$, by the choice
of the blocking index. This is at most
$3\cdot 2^{-B}\ell_{w_{j+1}\dots w_n}$ by (10).
The decoder now needs only $b$.
As $|z-z'|\le2^{1-B}$, the value $z$ is within
$16\cdot 2^{-B}$ of one of the two endpoints of the interval
(12). This includes the possibility that moving in the
direction of increasing $g_j$ reaches the end of $[0,1]$ first.

By the choice of $B$ the length $16\cdot 2^{-B}$ is smaller
than $(A+1)^{-2L}$, a lower bound on the scales of length-$L$
words. Distinct strings of
length $L$ then have gaps at least a fixed positive multiple
of this last scale, by separation of the first unequal digit on
the invariant interval. Thus at most $C_5$ possibilities for
the next $L$ digits remain, with $C_5$ independent of $L$.

For clarity, prediction and (12) need not be selected by a
decoder from unknown digits. Record one symbol for the case
used, including the choice among these $C_5$ possibilities
or the predictor's success or failure. The decoder has the
required past at each use. Once $L$ is fixed, the number of
words is bounded by
$$
                \exp(o_L(m))\,(C_5+2)^{2m/L}\,A^{2m/L}.
$$
The short literal tails of the unrecorded stretches cost only
$A^{O(L\log(2m))}$, included in the first factor. First let
$m$ tend to infinity and then $L$ to infinity. This proves
the subexponential bound, hence $\log N=o(\log(1/\Delta))$.
Together with $N\gg\log Q$ this proves (7).
