# A finite return estimate

This argument uses no invariant measure or asymptotic choice of a
recurrence time. It applies to the [marked rational graph](marked.md)
and the [two simultaneous continued fractions](simultaneous.md).
All logarithms on this page are to base two.

## Input

Use a finite directed graph with at most $P$ vertices. At a vertex
the arm to read is fixed and a digit in $\{1,\ldots,A\}$ determines
at most one edge. The label records both arm and digit.
An infinite path determines two infinite continued fractions.
$Q(w)$ is the continuant, $Q(\varnothing)=1$. Fix
$h\ge16$ integral with $2A\le 2^h$.

There are scales $S_i$ after the first $i$ edges, known from the
prefix. For two cuts $i\le j$ and **either** intervening arm word $w$
assume
$$
 \begin{split}
 (j-i-2)/2\le S_j-S_i\le h(j-i),\quad S_i\le S_j,\\
 |2\log Q(w)-(S_j-S_i)|\le 3h.                         \tag{1}
 \end{split}
$$
A finite sample consists of infinite paths with one common prefix
through cut $a$, and distinct extensions by $n$ edges. We only
count these extensions. Put $b=a+n$. At the digit read at edge
$i$, let $H_i$ denote its height (one digit plus the two fractional
tails). Use numbers
$$
              D_i=t-H_i+e_i\ge0,\qquad 1\le i\le b,
$$
where $e_i\ge0$ is known from the prefix through $i$.
For the two applications we will verify three elementary conditions.

* If two paths with a common prefix of $j$ edges first diverge
  within the next $m$ edges, at least one of the two remaining
  fractional values at $j$ differs by at least $2^{-hm-10h}$.
  The differences in these two values are within a factor $2^h$
  of one another.
* Fixing the prefix through cut $j$, for $i\le j$ the height
  $H_i$ is strictly monotone in the remaining fractional value
  on the arm of $i$, with absolute differences at least
  $2^{-8h-(S_j-S_i)}$ times differences in that value.
  The orientation can depend on $i$ and the prefix.
* Put $C=64h$. If an interval of edges $(l,r]$ in any reference
  path is reproduced with the same $k$ labels immediately before
  and after it, then for $l<i\le r$ the change in its height is
  at most
  $$
      2^{C-k/2}\left(2^{-(S_i-S_l)}+2^{-(S_r-S_i)}\right).       \tag{2}
  $$
  For an entrance in the marked problem, retained through $l$
  and followed by $k$ matching labels, the corresponding bound
  for $i\le l$ is $2^{C-k/2+1}2^{-(S_l-S_i)}$.

Here $S$ in a comparison is always measured on the reference.
In the simultaneous problem we use no entrance bound. We only
paste the loops themselves.

## Parameters and claim

Take any integer $m\ge64h$, and set
$$
 u=hm+3C,\quad s=2hm,\qquad k_1=8(u+C).
$$
For $1\le v\le s$ define
$$
 \ell_v=16\left(h+\lceil\log P\rceil+2hk_v+m+C\right),\quad
 L_v=2^{\ell_v},\qquad k_{v+1}=16h(L_v+1),\qquad L=L_s .
$$
We assume $n\ge L$. The tolerance must satisfy either of the
following bounds, respectively for the marked or simultaneous case.
$$
 e_i\le 2^{-u-2+S_i-S_b},\qquad
 e_i\le 2^{-u-2-hL}.                                        \tag{3}
$$

We will select finite lists of loops based at single vertices.
All loops in one list have equal numbers of digits on each
respective arm and the same total length $r-l\le L$. Each has
at least one digit per arm. Arbitrary repeats and mixtures within a
list satisfy $H_i<t$ with a uniform margin. In the marked case
we attach one fixed entrance from the sample and preserve its
guards too. In the simultaneous case use the loops in both
directions. Let $\sigma$ be the largest of zero and the scores
$$
 \frac{\log(\#\text{loops in the list})}
      {\log(4\max Q(w)^2)},                                 \tag{4}
$$
where $w$ denotes the first arm. The loops in a list have distinct
words on that arm in both applications. In particular $\sigma\le1$
by disjoint interiors of the images of $[0,1]$ under equal-length
continued fraction words, each of length at least the reciprocal
of $4\max Q(w)^2$.

**Claim.** If the sample size is $M>0$ and
$B=\max(S_b-S_a)$ over it, then
$$
                     \log M\le \sigma B+(h+12)n/m .            \tag{5}
$$
If no list, even a singleton, can be produced on one path, that
path has at most $2n/m$ good cuts in $[a,b)$, in the terminology
below. The scales are intentionally large. Only their finiteness
and effective dependence on $h,P,m$ will matter.

## 1. Few choices after a bad cut

Write
$$
 U_j=\min\big(\{1\}\cup\{D_i 2^{S_j-S_i}:1\le i\le j\}\big).
$$
A cut is good if $U_j\ge 2^{-u}$, bad otherwise.
With a prefix through $j$ fixed and $j+m\le b$, there are at most
four extensions of length $m$ among sample paths bad there.
Indeed, take any witnessing $i$. The prefix fixes the upper bound
$t+e_i$. By monotonicity the corresponding arm value at $j$ is
within $2^{8h-u}$ of an extreme of all sample values on that arm
through this prefix. Every path sharing the prefix satisfies the
same upper bound. Group by the arm and by the chosen end.
Within a group the other arm varies by at most $2^{9h-u}$.
This contradicts the separation assumption for any two different
extensions in that group. No index of the witnessing site is encoded.

## 2. Removing a small number of good cuts

For a good cut $l$ and a later good cut $r$ consider
$$
              V_{l,r}=\min_{l<i\le r}D_i 2^{S_i-S_l}.
$$
Fix a level $v$ with $k=k_v$ and $L'=L_v$.
If $r-l\le L'$ and $V_{l,r}<2^{-k/4}$, take a witnessing $i$,
then the first good cut $j\ge i$. It exists by $r$.
$$
     h(j-i)\ge S_j-S_i>k/4-u+S_i-S_l
                      \ge k/8+(i-l)/2-1 .
$$
In particular $i$ itself is bad. Its maximal consecutive block
of bad cuts in $[a,b]$ has length $H$ with
$k/(16h)\le H\le L'$. The block lies strictly between $l,r$.
Its start is less than $2hH$ cuts after $l$.

For every bad block in that length range charge the $2hH$ cuts
immediately before it, retaining only good cuts in $[a,b)$.
The ranges $[k_v/(16h),L_v]$ are disjoint across levels.
Blocks ending at $b$ need not be used, since $r\le b$ is good
in the only comparison needed. Thus the total number of charges
over the $s$ levels is at most $2hn$. Choose a level separately
on each path so that at most $n/m$ good cuts are charged.
At every uncharged good $l$ and every later good $r$ within that
block length $L'$, we now have $V_{l,r}\ge2^{-k/4}$.

## 3. Selecting loops and checking all joins

Divide the $n$ cuts in $[a,b)$ into successive blocks of $L'$
cuts with a possible shorter last block. Discard the first
and last $k$ cuts of each block for use as loop endpoints.
Color every other good cut by its vertex and its $k$ preceding
and $k$ following labels. There are at most
$R=P(2A)^{2k}$ colors. For each uncharged, undiscarded good
cut $l$, find the **last** undiscarded good cut $r$ of the
same color in the block. If $r-l>2k$, mark $(l,r]$ as a loop.
The last cut is allowed to be charged. By (1) both arms occur.

Group loops found in the sample by level, color, length,
first-arm length and $j_0=\lfloor S_r-S_l\rfloor$. Retain a
single reference for each distinct word of labels in a group.
Any mixture of these loops is a graph path, with the correct
$k$ labels around every join. In the marked case fix the
entrance up to $l$ from any one reference of the group.
The corresponding estimates for any loop site are
$$
       D_i\ge\max\left(2^{-k/4-(S_i-S_l)},
                       2^{-u-(S_r-S_i)}\right).
$$
The first is the lower bound for $V$, the second follows from
$U_r$. The change (2) is at most
$2^{C-k/4+1}D_i\le D_i/4$. By (3), $e_i\le D_i/4$ as well.
For the fixed entrance use $U_l$, the entrance version of (2)
and the marked bound in (3). Thus every tested site has remaining
margin at least $D_i/2>0$. There are finitely many references
and sites in each list. In the simultaneous case, all these
margins are at least $2^{-u-1-hL}$.

The applications below verify distinctness on each arm, so the
size of a list is at most $2^{\sigma(j_0+3h+3)}$ by (1) and (4).
Selections and lists may depend on the finite sample, but all
reference words have length bounded by $L$ apart from the possible
initial entrance.

## 4. Counting all words

The following binary description is relative to the sample and
its marked lists. They may be used as a dictionary without being
encoded. The only requirement is an injection on the sample.
Give the level in $\lceil\log s\rceil$ bits and start at the
common cut $a$.

1. At a bad cut with at least $m$ edges left, write `00` and
   two bits for the index of the next $m$ edges in the at most
   four possibilities of Section 1. Advance by $m$.
2. At the start of a marked loop write `10`, its color, total
   length, first-arm length, bin $j_0$ and the index of its label
   word in its list. Use fixed sizes within each menu, rounding
   bit lengths up. Advance by that loop.
3. Otherwise write `01` and give the next digit in $h$ bits.
   Advance by one.

Stop after $n$ edges. Graph determinism identifies the next arm
from the known path. The decoder needs no information about the
current slack to read these instructions. No complete description
is a proper prefix of another.

Per block the third instruction at good cuts uses at most
$2k+(2k+1)R$ cuts besides the charged ones. Indeed a same-color
match that is too close to the last occurrence has at most $2k+1$
possible starting positions. A loop instruction jumps to the last
such occurrence and is used at most once per color in a block.
The shorter final block has the same estimates. At bad cuts the
third instruction costs at most $(h+2)m$ bits in total.

For $\ell=\ell_v$, the label of the color fits in $1+\log R$
bits rounded down. The lengths fit in $\ell+1$ bits each,
and $j_0\le hL'$ fits in $\ell+h+1$. By (4) and its consequence
in Section 3 each loop instruction takes at most
$$
             \sigma(S_r-S_l)+6\ell
$$
bits, including the header. Sum the main term over disjoint
intervals to get at most $\sigma B$.
All the following overheads together are at most $n/m$.
$$
 \lceil\log s\rceil+(h+2)m+
 \frac{2n}{2^\ell}
 \left((h+2)(2k+(2k+1)R)+6\ell R\right)\le n/m .
$$
For instance $R\le 2^{\ell/16}$, $k,h,m\le\ell/16$ and $n\ge2^\ell$.
After division by $n$ and multiplication by $m$ the left side is
at most $100\ell^4 2^{-15\ell/16}<1$ for $\ell\ge256$.
This bound on the number of discarded and unmatched cuts also
proves the assertion about good cuts in the absence of loops.

The remaining cost is at most $4n/m$ from the first instruction
and $(h+2)n/m$ from charged cuts. The largest total length is
therefore at most $\sigma B+(h+12)n/m$. Prefix freeness gives
(5), by padding the binary strings to the common maximum length.

## A useful form with a fixed terminal scale

The same estimate holds on any subset of the sample selected by a
bin $j\le S_b-S_a<j+1$, with $B\le j+1$. One may use a common
upper bound $D$ for all the list scores, including the scores in
every such subsample. Thus
$$
  \#\{\text{extensions in bin }j\}
       \le 2^{D(j+1)+(h+12)n/m}.                              \tag{6}
$$
In particular, for $n\ge L$ and $e=(h+12)/m$,
$$
 \sum_{\text{extensions}}2^{-(D+4e)(S_b-S_a)}
   \le (hn+1)\,2^{D-en+8e}
$$
when $0\le D\le1$. We used $j\ge n/2-2$. The last expression
is below one for $n\ge L$. A sample may be empty, in which
case the counting and sum bounds still hold.
