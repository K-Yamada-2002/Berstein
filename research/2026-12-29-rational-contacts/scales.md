# A common list of denominators

Use a finite set of forbidden words on $\{1,2,3\}$, closed under
reversal and each containing a 3. Use the live suffix automaton,
whose states remember enough to test further forbidden words.
Suppose that this graph is strongly connected. Let $o$ be its
vertex after sufficiently many 2s, so that 2 is a loop. Put
$K_i=\{[0;w_1,w_2,\ldots]: w\text{ can be read from }i\}$ and
$d=\dim_H K_i>1/2$. These conditions apply in particular to
[the nine exclusions](../2026-12-23-short/README.md) and
[cp35](../2026-12-20-levels/README.md). Write
$$
 [U]=\prod_{j\in U}\begin{pmatrix}0&1\\1&j\end{pmatrix}
          =\begin{pmatrix}a_U&b_U\\c_U&d_U\end{pmatrix},\qquad
 F_U(z)=[U]\cdot z,\quad L_U(z)=c_Uz+d_U.
$$
Here $[U]\cdot z$ denotes the Möbius action. Derivatives have magnitude
$L_U(z)^{-2}$. On $[0,1]$ one has $d_U\le L_U(z)\le2d_U$.

## Narrow windows for prefix extensions

We record the version of [the counting lemma](../2026-12-29-transpose/count.md#counting-on-small-windows)
that we use. For a fixed prefix $A$ ending at $o$ (including the
empty prefix from $o$), fix a word $E$ and $z\in[0,1]$ so that
$F_E(z)$ is in a length-two starting interval at $o$, with $E$
readable from $o$. Require the end of $E$ to be $o$ too. We
will use just finitely many such $(E,z)$. For $S/d_A=B\to\infty$
and any sufficiently small fixed $\sigma>0$, there are
$$
  \gg B^{2d-\sigma}\quad\text{even loops }D\text{ at }o,\qquad
                  |L_{A D E}(z)/S-1|\le B^{-\sigma}.           \tag{1}
$$
The loops can be taken prefix-free, uniformly even if $A$ varies.
All digit lengths are $O(\log(2S))$ by continuant growth.

Indeed take two steps as one edge. This graph is primitive because
the original is primitive by the 2 loop. It is right resolving
with distinct length-two outgoing words at each vertex, so it
has unchanged tail fractions. Apply the [diagonal renewal formula (2)](../2026-12-29-diagonal/operator.md#the-two-argument-operator)
there with $x=y=F_E(z)$, $L=2\log B$ and the test
$$
       \Phi(u,u,v)=
       \varphi\big(B^\sigma[v+2\log(L_A(u)L_E(z)/d_A)]\big).
$$
Use this same formula independent of the second spatial argument.
Here $\varphi$ is a smooth nonnegative bump supported in $[-1,1]$
with positive integral. The bracket evaluated after $D$ is exactly
$2\log(L_{ADE}(z)/S)$, by multiplication of denominators.
The offset is uniformly bounded in $C^1$, and the integral of
the test in $v$ is a fixed positive constant times $B^{-\sigma}$.
The error in (2) there is $O(B^{-2\eta'+(N+1)\sigma})$, negligible
if $(N+2)\sigma<2\eta'$. Each contributing weight is $O(B^{-2d})$.
These bounds prove (1), with the stated precision by exponentiation.
Nested contributing words can differ in length by only a bounded
number of digits by the scale bounds. Keeping a largest class of
lengths modulo a sufficiently large fixed integer gives prefix
freedom. The analytic input is the transfer estimate of
[Naud, Theorem 2.3](https://www.numdam.org/article/ASENS_2005_4_38_1_116_0.pdf#page=6),
under the non-local integrability check in the linked renewal proof.

## Exact translations with a positive-dimensional set of solutions

For each $\nu>0$ and sufficiently small fixed $\sigma<\nu$,
every large $T$ has a set $\mathcal M_T$ of integers with
$$
   |m/T-1|\le T^{-\sigma},\qquad
   \#\mathcal M_T\gg T^{d-\nu},\qquad
   \dim_H\{x\in K_o:x\pm1/m^2\in K_o\}>
                              \tfrac{2d-1}4-\nu .                \tag{2}
$$
The last assertion holds for each sign separately. The list is
chosen **once**, independently of the contacts to be approximated.

Use the [rank-one construction](../2026-12-29-transpose/multipliers.md#the-transpose-choice)
with the actual graph. Take $W=ADE$ in (1), where $A,E$ consist
of fixed even runs of 2s longer than every forbidden word, and use
$z=1/2$, $S=T/2$. Thus $m=2L_W(1/2)=c_W+2d_W$. To allow for the
fixed factor in the width, apply (1) with the bump narrowed by a
constant. The words are prefix-free. Their rational values
$F_W(1/2)$ are distinct by first differing digits, have denominator
$m$ in lowest terms, and lie within $O(T^{-2})$ of $K_o$.
For a single $m$ the spacing is at least $1/m$, so there are
$O(T^d)$ such words by the [Ahlfors bound](../2026-12-29-diagonal/operator.md#graphs-and-measures).
Since there are $O(T^{1-\sigma})$ integers in the window, retaining
only classes of size $\ge c T^{2d-1}$ for small fixed $c>0$ leaves
$\gg T^{d-\sigma}$ integers.

For each such class put $P=W\,1112\,W^*$, the star denoting
reversal. Then
$$
         d_P=2m^2,\qquad b_P-c_P=2,\qquad
             F_{P2}(z)-F_{P^*2}(z-1/m^2)=1/m^2 .
$$
This follows by multiplying $[W]\left(\begin{smallmatrix}2&5\\3&8\end{smallmatrix}\right)[W]^t$
and [the translation identity](../2026-12-29-transpose/fold.md#blocks).
Both $P2$ and $P^*2$ are loops at $o$. Indeed their junctions
are binary with long 2s, and internal legality in the reversed
word follows by reflection. Repeating either list with the same
choices gives the difference $1/m^2$, also with reversed sign
by interchange. On either side the maps have disjoint images
of the invariant interval, since the words $P$ have the same
denominator, are distinct and cannot properly prefix one another.
Their minimum absolute derivatives there are $\ge(8m^2)^{-2}$.
The [equal-weight estimate](../2026-12-29-transpose/fold.md#using-a-common-difference)
thus gives dimension at least
$$
       \frac{(2d-1)\log T+O(1)}{4\log T+O(1)}
$$
for both signs, as required.
