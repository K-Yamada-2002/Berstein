# Localizing the estimate for a nearly maximal site

Take a fixed gap $(a,b)$ of $M$, with $4<a<b$, and the alphabet
$1,\ldots,A$, $A=\lfloor b\rfloor$. Use the marker $F$ of
[the gap endpoint proof](../../theory/verified/gap-endpoint-fibers.md#1-a-finite-local-marker-and-the-left-endpoint).
It is a finite collection of radius-$k$ windows invariant under
reversal. Choose its height tolerance small enough that unmarked
sites have height $\le a+2\eta<b$ and marked sites have height
$>a+\eta$. The central site above $a+2\eta$ is necessarily marked.

The following two facts hold for **finite** stretches of a bilateral
word $w$, with no restrictions on the heights outside the stretch.
They use the [entropy and covering theorem](../../theory/verified/gap-endpoint-fibers.md)
for a genuine gap. We give the locality argument to avoid
presupposing that the stretch extends to a word in $X_b$.

## Prediction near markers

Let $H_1$ be a finite union of shifts of $F$. For a fixed $L$
and $\epsilon>0$ there are finitely many tables predicting the
next $L$ digits from a bounded past with this property. In a
sufficiently long interval of consecutive cuts where the heights
are all $\le b$, one table makes at most $\epsilon$ times the
interval length errors **at cuts in $H_1$**. The table need not
identify which cuts are in that set. Here cut $i$ reads its
past through digit $i$, and predicts starting at $i+1$.

Use the tables from
[the finite prediction argument](../../theory/verified/gap-endpoint-fibers.md#2-uniform-prediction-at-marked-windows).
The restriction of an invariant measure on $X_b$ to the complement
of $X_a$, when nonzero and normalized, has zero entropy.
This gives the finite open subcover of invariant measures on
$X_b$ by the clopen error tests, with strict error bound
$\epsilon$. If the stated finite version failed on intervals
of length tending to infinity, empirical measures of those very
intervals would have an invariant limit along a subsequence.
That limit is supported on $X_b$ since each fixed translated
height constraint holds except for a vanishing fraction of end
positions. The same clopen tests then give a contradiction.

## Near the height of the endpoint

There is a constant $C$ with the following property. For
$0<r<1/2$, consider bilateral words with
$$
 |h_0-b|\le r,\qquad h_i\le b
     \quad(|i|\le C\log(1/r)).
$$
The possible pairs of arms in continued-fraction coordinates
can be covered by $r^{-o(1)}$ balls of radius $r$ as $r\to0$.

Here are the details of the reduction to
[Sections 3–5 of the earlier proof](../../theory/verified/gap-endpoint-fibers.md#3-stopping-scales-and-why-simultaneous-changes-fail).

* At stage $j$ stop on each arm at the first prefix with
  $\ell\le R_j=2^{-Kj}$. Use a fixed large $K$ and continue
  through the largest $j$ with $R_j\ge16r/(c_0\gamma)$, where
  $c_0=(A+1)^{-2}$ and $\gamma=2^{-K}$. The two stop lengths
  are at most $2+\log_2(1/r)$, by the elementary continuant
  bound. All fixed additional lengths in the proof are allowed
  to depend on $K$. A single $C$, for instance 10 with natural
  logarithms, suffices for all sufficiently small $r$ depending
  on $K$.
* The simultaneous-change contradiction in Section 3 tests
  the original heights only between the two stops, including a
  bounded neighborhood of zero. Outside them **the replacement**
  has no markers by definition, so the new word has height
  strictly between $a$ and $b$ if both changes are possible
  and the close neighbors pass (3) there. A failure of that
  test bounds the number of pairs at the failed stage by
  $O_K(1)$ using the two nearby heights. The two-center
  calculation is local in its height hypotheses.
* For the non-changeable arm, the interval in Section 4 uses
  the cap for the indices up to the stop. Alternative (C)
  concerns a bounded additional number of sites and does not
  need a cap beyond the stop. Indeed when those markers are
  absent the proof constructs an infinite unmarked exterior
  by repeating a path. All tests in this trichotomy thus
  remain valid. The only use of long stretches elsewhere
  is to predict at (C), and the preceding finite version
  applies separately in the two orientations.
* Consequently the same encoding by the last failed stage,
  the tables and the choice or correction symbols in Section 5
  has at most
  $C(K)(1+j)C_0^j(A^{K+2})^{2j/(K+2)}$ leaves, with $C_0$
  independent of $K$. Here one uses error tolerance $(K+2)^{-2}$
  in prediction, since the number of possible cut positions
  per arm is at most $(K+2)j$. Each leaf needs only $O_K(1)$
  balls at resolution $r$. Let $r$ tend to zero and then $K$
  to infinity.

In particular fix $C_2>0$. There is $C_3$ such that for
$n\to\infty$ the number of different strings $w_1\ldots w_n$
arising from
$$
 b-h_0\le C_2\ell_{w_1\ldots w_n},\qquad
                    h_i\le b\quad(|i|\le C_3 n)
                                                                    \tag{6}
$$
is $\exp(o(n))$ as an upper bound. Indeed group the actual
scales in dyadic ranges. There are $O(n)$ ranges with
$(A+1)^{-2n}\le\ell\le2^{1-n}$. Use $r$ equal to a fixed
multiple of the upper edge in each range. Each ball allows a
bounded number of such prefixes by cylinder separation at a
first crossing and bounded extension length. Taking $C_3$
large enough ensures the required local window in every band.
