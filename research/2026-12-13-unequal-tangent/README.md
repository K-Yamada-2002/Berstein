# A weighted sum at an asymmetric Markov maximum

Put $s=\sqrt5$, $\alpha=(s-1)/2$, $\varphi=1+\alpha$,
$r=\alpha^2=(3-s)/2$, and $S=L_3\cap M_3$. Write $[w]=[0;w_1,w_2,\ldots]$
for fractional values and read the two arms away from the mark. Set

$$
 U=111112112,\qquad V=1111233,\qquad
 R=3+[U1^\infty]+[V1^\infty]
   =\frac{413864378-10200\sqrt5}{97744919}
   =4.233893427305715012\ldots .
$$

* $R$ belongs to $S$. Its marked maximum is unique up to reversal.
  We characterize **all** bi-infinite words with every height at
  most $R$. Their factor language is not regular.
* A compact weighted sum $C_R$ controls the distance to the spectra
  near $R$ to second order. One missing point in a fixed test
  interval would disprove Berstein's inclusion on both sides of $R$.
* Independently, [two different placements of one table](projection.md)
  give $\operatorname{dist}(R\pm t,S)\le t/(2\cdot10^9+1)$ for
  $0<t\le2.8\cdot10^{-7}$. The existence of a gap remains open.

[Exact tests](audit.py) · [Results](audit.json) · [Reproduction](experiments.md).
A [separate result at the golden ratio](nested.md) allows any finite
number of successively constrained scales.

## Classifying the sublevel set

Use $J=[5/19,19/24]$, which contains every ternary fractional tail,
and put $\epsilon=10^{-9}$. For heights bounded by $R+\epsilon$
the alphabet is ternary. A digit at least 5 is impossible and
a 4 on the remaining alphabet gives at least $4+2/5$.
Digits at most 2 now give at most $2+2\max J<R-\epsilon$.
Any 3 with a neighbor at least 2 gives at most
$3+\max f_1(J)+\max f_2(J)=4369/1032<R-\epsilon$,
where $f_i(z)=1/(i+z)$. This applies to both 3s in $V$.
Consequently the displayed word realizes $R$ as a maximum.
Increasing centered blocks separated by twos give the same limsup.

For a supremum or a limsup near $R$, take a subsequential
limit along shifts at positions tending to that value. Bounded
digits (eventually for the limsup) and continuity give an
attaining marked word with every height bounded by the value.

At any 3 follow the tree in `classify()`. Start with empty
outward prefixes $x,y$. Bound each tail by applying its prefix
map to $J$. Use the first applicable test.

1. The upper height at the central digit is below $R-\epsilon$.
   Call the leaf low.
2. Some 3 in $\operatorname{rev}(x)3y$ has lower height above
   $R+\epsilon$ using the visible digits and $J$ beyond them.
   Call the leaf high.
3. The prefixes start with $U1^5,V1^5$ in either order. Call
   this a core.
4. Extend the wider tail interval by each of the three digits,
   choosing the first arm at a tie.

There are 319 nodes, 97 low leaves, 114 high leaves and just
the two stated core leaves, with maximum radius 14. Every word
with all heights at most $R+\epsilon$ avoids the high words
and their reversals. At a marked maximum within $\epsilon$
of $R$ only a core is possible.

## The sign at a core

For each $i=U,V$ let $F_i(z)=(a_i z+b_i')/(c_i z+d_i)$ be its
prefix map. The two matrices are

$$
 \begin{pmatrix}31&80\\50&129\end{pmatrix},\qquad
 \begin{pmatrix}27&89\\44&145\end{pmatrix}.
$$

Both have determinant $-1$. Write
$$
 e_i=c_i\alpha+d_i,\quad b_i=1/s-c_i/e_i,\quad
 A=e_U^{-2},\quad \lambda=(e_U/e_V)^2,\quad
 T(z)=\frac{s(\alpha-z)}{\varphi+z}.
$$

We have $0<b_i<0.192$ and $0.862<\lambda<0.863$.
For the fractional tails $z_i$ **after** the words $U,V$ the
height $H$ satisfies the exact identity

$$
 \frac{H-R}{A}=
 \frac{T(z_U)}{1+b_U T(z_U)}
 +\lambda\frac{T(z_V)}{1+b_V T(z_V)}. \tag{1}
$$

Indeed $z-\alpha=-T(z)/(1+T(z)/s)$ and the change in $F_i$
is $-(z-\alpha)/(e_i(c_i z+d_i))$.
We have $T(f_1(z))=-rT(z)$, and $0.191<T(z)<0.422$
at a departure digit 2 or 3. An all-ones tail contributes zero.

Count the initial ones of $z_U,z_V$ and let $k$ be the lesser
count. If finite it is at least 5. The two terms either have
the same sign or the later one pays an extra factor of $r$.
With $\rho=0.192\cdot0.422r^5$,

$$
 \frac{(-1)^k(H-R)}{Ar^k}>
 \frac{0.862\cdot0.191}{1+\rho}-\frac{r\cdot0.422}{1-\rho}>0.003. \tag{2}
$$

Thus equality to $R$ requires two infinite counts. This proves
the uniqueness assertion. It also characterizes the sublevel
set $X_R$ of bi-infinite ternary words of height at most $R$
at every position. Avoid the high words and their reversals,
and at **every** core require an odd or infinite minimum.

This shift is not sofic. In fact a word of the form

$$
 2\,1^i\,\operatorname{rev}(U)\,3\,V\,1^j\,2,\qquad i,j\ge5,
$$

occurs in $X_R$ exactly when $\min(i,j)$ is odd. Necessity
follows from (2), and for sufficiency fill both ends with twos.
The other 3s are adjacent. For any two odd lengths $i<k$ choose
an even $j$ strictly between them. Appending the same suffix
$\operatorname{rev}(U)3V1^j2$ distinguishes the prefixes $2\,1^i$
and $2\,1^k$. A finite automaton cannot have that many distinct
states. This obstruction concerns recognition of the entire
sublevel language. A smaller regular language could still
suffice to construct an interval.

## A fixed test for relative holes

Extend a one-sided ternary sequence on the left by infinitely many
ones and require the resulting word to belong to $X_R$. Let $K_R$
be the set of its fractional values. Put

$$
 C_R=T(K_R)+\lambda T(K_R),\qquad
 D=[0.00275,0.019],\quad E=[0.0027,0.0191],\quad
 q_n(d)=R+A(-r)^n d .
$$

Compactness follows from continuity and closed height inequalities.
Adding or stripping initial ones preserves the left extension,
so $-r C_R\subset C_R$. For $n\ge18$, $d\in D$ and
$X=S,L_3,M_3,L,M$ we have

$$
 \left|\operatorname{dist}(q_n(d),X)
       -Ar^n\operatorname{dist}(d,C_R)\right|\le 4Ar^{2n}. \tag{3}
$$

### Passing between an attained maximum and the sum

For a marked maximum in $q_n(E)$, the digit is a core because
$0.0192Ar^n<\epsilon$. By (2) the minimum count has parity $n$.
If it were at most $n-2$, then $0.003>0.0192r^2$ would give a
contradiction. Strip $n$ ones from each side after $U,V$.

Take $b$ to be the largest odd integer below $n$, so $b\ge17$.
On each remaining arm keep the initial run of ones intact.
After the first non-1 digit cap every run of ones at $b$. End a
terminal infinite run there by appending infinitely many twos.
Leave an all-ones arm unchanged. This operation has the following
properties in both directions.

* Every remaining 3 has the same radius-14 neighborhood in the
  arm with infinite left padding as in the arm preceded by the
  $n$ ones. Shortening longer runs cannot affect these windows.
  At a core, the non-1 digit ending the inward $U$ or $V$ lies
  within the arm. Its subsequent inward count can change from
  at least $n$ to infinity or conversely at the initial boundary.
  Every outward count becomes at most $b$, since both fixed words
  end in a non-1. A minimum below $b$ is preserved, and any
  larger minimum becomes $b$.
* In the direction from the maximum, a finite even minimum below
  $b$ was impossible. It would be at most $n-2$ and violate the
  upper height bound by (2). High leaves were also impossible.
  The changed arms therefore lie in $K_R$.
* In the reverse direction start with any $d\in C_R\cap E$.
  Cap its two arms and insert them after $U1^n,V1^n$ about the
  mark. The other cores now have odd minimum at most $b$.
  All remaining positions outside the marked core are low or
  have digit at most 2, including the safe pair of 3s in $V$.

The first change on an arm leaves at least $b$ ones after a
non-1. At that run each of the two tails differs from $\alpha$
by less than $0.455r^b$ by the
[one-digit estimates](../2026-12-13-golden-tangent/README.md#sign-and-scale).
The preceding non-1 map contracts by at most $(2+\min J)^{-2}$.
Earlier digit maps are 1-Lipschitz. Since $|T'|\le5/(\varphi+\min J)^2$
and $\lambda<1$, the cost in the weighted sum is at most

$$
 \frac{2\cdot5\cdot0.91r^b}{(\varphi+\min J)^2(2+\min J)^2}<3.6r^n.
$$

After division of (1) by $(-r)^n$, replacing its denominators
by 1 costs at most
$2\cdot0.192\cdot0.422^2r^n/(1-0.192\cdot0.422r^n)<0.07r^n$.
This gives $\operatorname{dist}(d,C_R)\le4r^n$ for the forward
direction and an error at most $4Ar^{2n}$ at the constructed mark.

For even $n$ the constructed height is above $R$. For odd $n$
it is above $R-0.0192Ar^n$, and $b=n-2$ bounds the minimum at
each other core. By (2) they are all below that latter threshold.
The low leaves have even more clearance. Thus the mark is maximal.

### Returning to the mark

Here a generic cut at a non-1 may change a core. Use the following
two cases separately on each capped arm. We can finish arbitrarily
long prefixes by twos while preserving the upper bounds at the
unmarked positions.

* If there are infinitely many cores, cut at a distant core and
  change its central 3 to 2. The known suffix just before it is
  $1^5\operatorname{rev}(W)$ with $W=U$ or $V$. Any 3 there belongs
  to an adjacent pair. Any still earlier 3 cannot read the changed
  digit in its classification. Indeed for each distance $j$ greater
  than the suffix length and at most 14, `classify()` checks that
  neither arm of any leaf of length at least $j$ has this suffix
  ending at position $j-1$. Greater distances are automatic.
  Thus each earlier low leaf stays low and each earlier core
  keeps its two fixed words and five following ones. Its outward
  count stops no later than the cut and a 2 is still a stop.
  Appending twos therefore preserves the required bounds.
* If there are finitely many cores, start an ordinary tail well
  beyond the last such core, its outward stop and the fixed stems.
  The tail avoids all high and core words and their reversals.
  In `pad()` these give 131 forbidden words. Use the longest
  suffix which is a legal proper prefix of a forbidden word.
  Of 947 states, 904 admit a pad of length at most four followed
  by 30 twos. The others are removed in four rounds of sink
  deletion (28, 9, 4, 2), so none can occur along an infinite
  continuation. Cut arbitrarily far into this tail, at least
  30 places beyond its beginning, and use the pad. Thus no new
  high or core word appears and every earlier core keeps both
  counts. This includes an arm eventually consisting of twos
  or an all-ones arm.

Take longer and longer such blocks about the mark. Reverse the
incoming arm when joining and separate blocks by growing runs of
at least 30 twos. The ordinary forbidden words are shorter than
the separator. A cut at a core ends in the changed 2 and all
bounds proved there hold with arbitrary continuation beyond
the separator. At any retained core away from the cuts the
relevant stops have been kept. All near-mark heights converge
to those of the original word. Thus the limsup equals the
marked value. We have obtained
$\operatorname{dist}(q_n(d),S)\le4Ar^{2n}$ for $d\in C_R\cap E$.

### Localization and equivalences

The [projection at zero](projection.md) puts every $d\in D$
within $1/(270\cdot10^9)$ of $C_R$. A nearest point is in $E$.
Apply the reverse construction there. For the other inequality,
apply the forward estimate to every Markov value inside $q_n(E)$.
Values outside the window are at least $0.00005Ar^n$ from the
target. Since $S\subseteq X\subseteq M$, this proves (3).

In particular the following statements are equivalent.

1. $D\subseteq C_R$.
2. $0$ is interior to $C_R$.
3. $\operatorname{dist}(R\pm t,M)=o(t)$ for both signs as $t\downarrow0$.
4. $\operatorname{dist}(R\pm t,S)=O(t^2)$ for both signs.

Indeed $0.019r^2>0.00275$ makes consecutive ranges of each
parity overlap. Together with $-rC_R\subset C_R$ and $0\in C_R$
this gives 1 implies 2. Conversely take a realization of
$r^{2j}d\in C_R$ for large $j$ and $d\in D$. The sign comparison
for the linear sum works at every count with lower coefficient
$0.862\cdot0.191-r\cdot0.422>0.019r^2$. Hence both initial counts
are at least $2j$. Removing those ones gives $d\in C_R$.
Equation (3) gives 1 implies 4, which gives 3. Finally if
$\delta=\operatorname{dist}(d,C_R)>0$ for some $d\in D$,
(3) gives actual gaps around $q_n(d)$ of radius
$Ar^n(\delta-4r^n)$ whenever positive and $n\ge18$. These
contradict 3 and would refute Berstein's inclusion. The tests
leave the four equivalent statements undecided. Even a quadratic
upper bound would allow finer gaps.
