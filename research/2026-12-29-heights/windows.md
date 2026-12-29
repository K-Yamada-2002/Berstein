# Counting in a window of relative power size

For each $q$ let $\delta_q$ be the primary dimension in
[the construction](construction.md#exact-pairs). There is a
fixed $\beta_0>0$ such that for either sign, any
$0<\beta<\beta_0$, $t=q\pm R$ and $R$ sufficiently small, we get
$$
                  R^{-\delta_q+\beta+o(1)}                       \tag{1}
$$
different rational marks satisfying $|r-t|\le R^{1+\beta}$ and
$\operatorname{den}(r)\asymp R^{-1}$. Here (1) counts a specified
subfamily, without an upper bound on other possible marks.
The exponent and the constants can be taken uniformly over
the finite list. We also give the modification for the two
full equality graphs at the end.

## Reduction to two fixed arguments

Use primary code words of even total digit length in their
variable part. If every letter is even this leaves the full
one-vertex graph. If both are odd, group letters in pairs.
In the mixed case use two states for the parity so far,
updating it at every label. The graph is primitive since the
odd letter changes state and the even one loops at each.
In each case take loops at the initial state. Their outgoing
labels are prefix-free. The infinite paths still give the
full primary code set, and the graph branches. In particular
the [two-argument renewal estimate](../2026-12-29-diagonal/operator.md#the-two-argument-operator)
holds with dimension $\delta_q$.

Use one of the two far joins according to the selected sign.
Denote the primary digit word among $A,B$ by $G$. The quadratic
expression in [(2) of the construction](construction.md#two-choices-at-the-far-end)
can be written
$$
              nD=(c_G,d_G)V_0(c_G,d_G)^{\mathsf T}.
$$
Here $V_0=V$ for $G=B$, and
$V_0=n^2 H^{-1}V H^{-\mathsf T}$ for $G=A$, using the relation
between bottom rows. In both cases the discriminant is positive
by the congruence and the signed skew test. Thus we have a
product of two real linear forms, allowing a factor with
zero first coefficient.

Write $G=L W E$, with $L$ the fixed extended primary stem,
$W$ one of the above loops and $E$ a fixed large even power of
the first letter. In the product formula each linear factor
has the form
$$
               (c_{LW},d_{LW})[E]\,v_j
$$
for a nonzero real column $v_j$, $j=1,2$. Neither column is
on the repelling line of the first letter. Otherwise as the
even power grows with $W$ empty, one factor decays like the
inverse of the dominant eigenvalue to that power, and the
other is at most of the dominant order. Their product stays
bounded, contradicting $D\asymp d_G^2$ by the fixed residual
and fixed far join. The ordinary continued-fraction matrix
has real eigenvalues of distinct moduli, by positivity of its
square and positive trace. Its attracting line gives an
infinite periodic fraction.

Thus, with $E$ sufficiently long, the two transformed columns
are real multiples of $(x,1)^{\mathsf T},(y,1)^{\mathsf T}$
with $x,y$ in outgoing digit intervals at the initial vertex.
Indeed the periodic limit point belongs to the interior of
its interval $F_{\rm label}(J)$ since its remaining tail is
strictly inside $J$. When letters are grouped in pairs
use the repeated first letter twice. The two scalar factors
have positive product $\rho$, since $nD>0$. With
$$
 k_W(x,y)=\sqrt{|F_W'(x)F_W'(y)|},\qquad
     K_0=|k|/\rho
$$
this gives
$$
           |r-q|= K_0 k_W(x,y) k_L(F_W x,F_W y).                 \tag{2}
$$
Choosing $E$ this way does not alter the joins or signs,
since a positive even terminal power is allowed and the
residual is fixed. There is no need for an effective lower
bound on the strip width in this argument.

## The window test

The same proof allows a varying $L$ with $\ell_L\asymp H_0$
and $0<H_0\le1$, provided that the return graph, residual,
terminal choices and sign data range over a fixed finite list.
In the main assertion simply use $H_0=1$. Take $T=H_0/R$
large and test at time $\log T$, using
$v=-\log k_W(x,y)-\log T$ and the smooth test
$$
           \varphi\!\left(
             T^\beta\left[v-\log\big(K_0 k_L(X,Y)/H_0\big)\right]
                    \right)
$$
at $X=F_W x$, $Y=F_W y$. Choose a nonnegative bump one on
$[-1/4,1/4]$ and zero outside $[-1/2,1/2]$. The quantity in
square brackets is $-\log(|r-q|/R)$ by (2). Thus contributing
words satisfy $|r-t|\le R T^{-\beta}$.
The offset is uniformly bounded in $C^1$ by the continuant
formula. The renewal main term is comparable to $T^{-\beta}$
and the error is $O(T^{-\eta'+(N+1)\beta})$. Take $\beta>0$
so small that $(N+2)\beta<\eta'$ and $\beta<\delta_q$.
Each contributing word has $\ell_W\asymp T^{-1}$ and weight
comparable to $T^{-\delta_q}$. Thus we have
$\gg T^{\delta_q-\beta}$ words. Conversely a larger smooth
bump with plateau on $[-2,2]$ gives the matching upper bound
for the whole window $|r-t|\le R T^{-\beta}$.

Since $D\asymp1/R$, the [multiplicity estimate](separation.md)
leaves at least $c_\varepsilon T^{\delta_q-\beta}R^\varepsilon$
distinct heights for every $\varepsilon>0$. This proves (1).
In particular by (1) of the construction, shrinking $\beta_0$
once more, we can require at least $c R^{-1/50}$ different
heights in that window for all members of the finite list.

## Farey neighbors at 4.1 and 4.3

Use the [full marked graph choice](../2026-12-29-transpose/guards.md#returning-from-all-marks-at-41-and-43)
with the **empty** middle word $U$. All the ordinary and marked
guards there still hold, since only the binary portions beyond
60 unchanged terminal digits are affected. Take
$$
              V=H=\begin{pmatrix}-7&8\\9&4\end{pmatrix},
              \qquad G=B .
$$
With $x=c_B,y=d_B$ equation (2) of the construction is now
$$
     10D=-7x^2+17xy+4y^2,\qquad
                      r=q+\frac{(-1)^{|B|}}{10D}.               \tag{3}
$$
The discriminant is 401. Since $|k|=1$, $D$ is the reduced
denominator. Thus $q$ and $r$ are Farey neighbors in the sense
that the absolute cross determinant of their reduced fractions
equals one. This attains the smallest possible distance from
$q$ at that denominator. In particular their distance is
$1/(10D)$ **before** any asymptotic estimate.

Use the word $L$, even-length loops $W$, and completions $E$
of [the earlier count](../2026-12-29-transpose/count.md#return-graphs),
with $\delta_q$ now the full marked dimension at the chosen
rational. The completions end in 12 or 13 copies of `12221`,
choosing the sign by parity. One may increase both numbers
by an even constant if necessary. To justify the outgoing
condition in (2), apply the same growth argument to that
period first. If a column were repelling, taking arbitrarily
many copies at the end of any one fixed initial pair would give
bounded $D$, impossible. After the period there is a fixed
left composition by the remaining completion digits. The
limiting fraction is the periodic continuation at the
singleton, in the interior of its outgoing two-digit interval.

The matrix relation for $H$ holds after completion, exactly
where it is used in (3). There is one lift per chosen $B$
label, so the same bound on repetitions follows directly
from the primitive pair $(c_B,d_B)$. This gives (1) with
$\delta_q=\dim_H\Gamma_q$ for these two base points. For
any prescribed member $z_0$ of that fiber, using
$H_0=R^\theta$, $0<\theta<1$, gives
$$
       R^{-(1-\theta)(\delta_q-\beta)+o(1)}
$$
different Farey neighbors within $R^{1+(1-\theta)\beta}$ of
$t$. Their strict witnesses can all be taken within
$O(R^\theta)$ of $z_0$ by prefix agreement, restoring the
original orientation at the end. Here the counting window
is the one of the varying-$L$ argument. The choices can
depend on $z_0$.

For explicit examples start instead with the
[short pairs](../2026-12-29-transpose/guards.md#short-examples-without-a-graph)
and use any number of copies of the first period pair. The
short guard argument is unchanged since the only 3s away from
the mark have their bounds within the starting words. The
first two $r$ on either sequence are
$$
 \begin{array}{c|cc}
 q & j=0 & j=1\\ \hline
 41/10 &3735/911&4841235/1180789\\
 43/10 &1297684/301787&1683889602/391602233.
 \end{array}
$$
These examples lie on alternate sides of $q$.
