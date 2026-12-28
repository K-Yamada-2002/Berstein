# Two tails with a constant rational difference

Use $f_h(z)=1/(h+z)$, with $F_w$ the composition in written order,
first digit outermost. Write $w^*$ for reversal and $Q(w)$ for the
bottom right entry of
$$
   M_w=\prod_{h\in w}\begin{pmatrix}0&1\\1&h\end{pmatrix}.
$$
The empty word has $Q=1$. Then $M_{w^*}=M_w^T$,
$Q(u)Q(v)\le Q(uv)\le2Q(u)Q(v)$ and
$\operatorname{diam}F_w([0,1])\le Q(w)^{-2}$. All infinite ternary
continued fractions are in $I=[5/19,19/24]$, an invariant interval.

For a word $x$ of length at least two replace an initial $1,b$ by
$b+1$, or an initial $b\ge2$ by $1,b-1$. Write the result as
$\bar x$. Then $F_{\bar x}=1-F_x$ on $[0,1]$ and
$Q(\bar x)=Q(x)$, by the two matrix formulas. The operation leaves the
rest of the digits alone. Only choices avoiding the digit 4 will be used.

## 1. Pieces and heights

Here are the inputs supplied by the [height and coverage checks](guards.md).
For the given $t$ we have a height $t_0$ at a marked 3, its two infinite
ternary arms beginning, in outward order, with $w,x$. The orientation
can be chosen. Use initial pieces $U=wA$, $V=xB$ of those arms, a
word $C$ and a set $\mathcal D\subset\{1,2,3\}$ with at least two elements.
Set
$$
 D_0=ACB^*,\quad P=UC(\bar V)^*=wD_0(\bar x)^*,\quad
 T=UCV^*=wD_0x^* .
$$
The two kinds of blocks, written from left to right, are
$$
             P s\quad(s\in\mathcal D),\qquad T3.                 \tag{1}
$$
Any bilateral concatenation has every height outside the marked 3s
of the second kind below $t_0-1/28000+2/377^2$.
Any marked 3 agrees with the original at least through $U,V$.
Consequently every marked height differs from $t_0$ by at most $2/H^2$,
where $Q(U),Q(V)\ge H\ge2^{30}$. We have
$$
 \frac1{28000}-\frac2{377^2}-\frac2{2^{60}}>\frac1{50000},
 \qquad |t-t_0|+\frac2{H^2}<5\cdot10^{-14},\qquad Q(P)<2^{98}.
$$
The last two inequalities use the separate choices of $H$ in the checks.
A finite string of these blocks can also be continued outwards at
the outermost seams by suitable paths ending in all 2s, with the
same bound on nonmarked heights. At a marked seam kept inside the
string one retains at least $U,V$.

## 2. The exact difference

Write $M_P=\left(\begin{smallmatrix}a&b\\c&d\end{smallmatrix}\right)$
and $\Delta=(b-c)/d$. For $s\in\mathcal D$ put
$\phi_s=F_P\circ f_s$, $\psi_s=F_{P^*}\circ f_s$. Directly,
$$
 \phi_s(z)-\psi_s(z-\Delta)
 =\frac{a+b(s+z)}{c+d(s+z)}
    -\frac{a+c(s+z-\Delta)}{b+d(s+z-\Delta)}
 =\Delta.                                                       \tag{2}
$$
The denominators are equal. Start with $b/d,c/d\in[0,1]$,
apply a common finite string of substitutions, and pass to the
limit by contraction of CF cylinders. For every code
$\alpha=(s_1,s_2,\ldots)$ we obtain
$$
 X_\alpha=[0;P s_1 P s_2\ldots],\qquad
 Z_\alpha=[0;P^* s_1 P^* s_2\ldots],\qquad
 X_\alpha-Z_\alpha=\Delta .
$$

Take the single marked block and independent codes $\alpha,\beta$,
giving the word
$$
 \ldots P s_2^\beta P s_1^\beta T\,3\,P s_1^\alpha P s_2^\alpha\ldots .
$$
The right arm has value $X_\alpha$. The left one, read outwards,
starts $VC^*U^* s_1^\beta\bar V C^*U^* s_2^\beta\ldots$.
It has value $1-Z_\beta$. Thus for
$$
      r=4+\Delta,\qquad K=\{X_\alpha:\alpha\in\mathcal D^{\mathbb N}\}
$$
the actual marked values are precisely $r+K-K$. All these values
are attained as strict maxima, with the margin of Section 1. Taking
$\alpha=\beta$ proves the approximation and reduced-denominator
claims. The matrix identity holds for the full continued fractions,
without truncating the code or rounding its value.

## 3. Repetition, padding and dimension

The values are in $M_3$. For a Lagrange realization repeat longer
and longer finite strings around the given marked block, each with
a single mark and with both numbers of ordinary blocks tending to
infinity. These strings concatenate without a new type of seam.
Marked heights converge to the required value, and the other sites
satisfy the uniform strict bound. This proves membership in $L_3$.

Alternatively keep the middle of such a string, continue on both
sides to a constant 2 tail as above, and repeat the finite part
periodically separated by increasingly long 2 runs. In windows of
radius 13 about a 3 the padding introduces no new cases. The
maximum of each periodic word tends to the required value, and
the lengths of the 2 runs tend to infinity. This gives
$r+K-K\subset S$ by the [principal component criterion](../2026-12-28-components/support.md#2-principal-heights).
The statement on dimension of the Lagrange level set follows from
[the corresponding theorem](../2026-12-28-components/README.md).

The images $\phi_s(I)$ for distinct $s$ have positive distance,
since this holds for $f_s(I)$ and $F_P$ is strictly monotone.
They lie in $I$. On $I$ one has
$$
             |\phi_s'(z)|=(c+d(s+z))^{-2}\ge(5d)^{-2}=:\lambda .
$$
If the least first-level gap is $g>0$, distinct cylinders of $n$
choices have distance at least $g\lambda^{n-1}$. Give the choices
equal independent probabilities. A ball of diameter less than this
gap has mass at most $2^{-n}$. Taking successive $n$ gives
$$
       \dim_H K\ge \frac{\log 2}{\log(1/\lambda)}>1/201
$$
since $(5\cdot2^{98})^2<2^{201}$. The same argument applies to
either projection of the diagonal pairs $(X_\alpha,r-3-X_\alpha)$.

## 4. Finite graphs and the count

Suppose a finite labeled graph presents the whole sublevel shift
at $r$. Choose a bilateral path for each of the diagonal words.
Two distinct $X_\alpha<X_\beta$ use the same vertex just after
the center. Joining the left part for $\alpha$ through that vertex
to the right part for $\beta$ gives a path of height at least
$r+X_\beta-X_\alpha>r$. This is impossible. The argument is
unchanged with the classical alphabet. This is the
[splicing test](../2026-12-25-rational-sublevel/README.md) applied
to the new families.

Write $\rho=5\cdot10^{-14}$. Only finitely many rationals of
denominator below $2^{98}$ lie in $J$. The open intervals of
radius $\rho$ centered at the ones with the asserted properties
cover $[4.1+\rho,4.52-\rho]$. A finite open cover by such intervals
has total length strictly greater than the length $0.42-2\rho$
of this compact interval. Dividing by $2\rho$ gives a count
strictly greater than $4\,200\,000\,000\,000-1$.

## 5. Density on the certified interval

For $E<t<4.52$ use the exact constructions with $t_0=t$ and
increase $H$ without bound. Below $4.312$ allow the window radius
and the intervening run of 2s to grow first so that the two-tail
error is less than $(t-E)/3$. Then take $H$ large enough to keep
that much accuracy at the marked 3 as well. Each fixed construction
still has positive dimension by (2) and Section 3. The resulting
rational heights approach $t$ with strict margins. Every open
subinterval of $[E,4.52]$ contains such an interior point $t$,
which proves relative density including the endpoints. No fixed
denominator bound would be consistent with this last density claim.
