# Delaying the switch

This section improves the bound for a fixed switch time in
[the radius proof](radius.md). Write $I_{m,N},R_{m,N}$ for the
two radii for the switched future $C_N$. For all sufficiently
large $m$, **uniformly in $N\ge24$**, we have
$$
 \frac{L^2-O(L)}{e\rho}\ \le\ \log(1/I_{m,N})
 \ \le\ \log(1/R_{m,N})+O(1)
 \ \le\ \frac{L^2+O(L+N^2/L)}{e\rho}.                       \tag{19}
$$
In particular the same leading constant works even when
$N=o(L^{3/2})$. There is no assertion of a positive lower
bound for $R_{m,N}$ as $N\to\infty$ with $m$ fixed.

The proof tunes a scalar at a point of a specified small square.
Two isolated symbols separated by $j-1$ zeros interact at order
$\rho\xi^{j-1}$ for a fixed $\xi\sim\rho$. Moving just the second
one by a single place allows successively finer adjustments. The
estimates below are uniform even for arbitrarily large $j$.

## 1. Accuracy needed at the terminal square

Use the notation $G,\delta,g_0$ and the first two bits from
[section 4](radius.md#4-lower-bound-on-the-radius). For $g_0>0$
take the two identical cylinders $B2^M$ and for $g_0<0$ take
$2^M$. Here $M=N+M_0$ with $M_0$ a sufficiently large **fixed**
integer. Their two hulls in normalized coordinates have a common
midpoint $z$ and a common width $v$ with
$$
  v\asymp\omega^N,\quad \omega=(1+\sqrt2)^{-2}.
$$
This follows from the eigenvalues for the run of twos, the fixed
exterior prefix and the fixed positive Hazel state width.
Put $z_0=(z,z)$. Then $|E(z_0)|\asymp1$ with sign opposite to $g_0$.
As before, either choice is possible regardless of the first two
bits, since all the return words end in `3`, and the runs inside
them have fewer than two consecutive twos.

For a full string starting with the two selected bits, put
$$
    F_\sigma = E+G\circ T_\sigma/D_\sigma,\qquad
    b(\sigma)=\log\frac{|G(T_\sigma z_0)|}
                          {D_\sigma(z_0)\,|E(z_0)|}.
$$
The form $F_\sigma$ is bilinear. If $|b(\sigma)|\le c_0v$
with $c_0$ sufficiently small, there is a solution on the two
terminal cylinders. Indeed $F_\sigma(z_0)=O(c_0v)$ and both
partial derivatives are $1+O(\rho)$ throughout the square.
For the latter bound, the perturbation term has size $O(1)$
and oscillation $O(\rho)$ on the full square by the relative
error for $G$ on the first two bits and the bounded oscillation
of $\log D_\sigma$. Use bilinearity to bound its derivatives.
On writing the two hulls as $z+vX,z+vY$ and dividing by $v$,
the equation is within $O(c_0+\rho)$ in coefficients of $X+Y=0$.
The normalized Hazel tails on $[-1/2,1/2]$ have shape tending
uniformly to $\sqrt2-1$ as $M_0$ increases. The
[all-2 interval](../2026-12-21-transfer/README.md) contains
the normalized midpoint in its interior with a neighborhood of
the parameters. As for (9), clearing a bilinear coefficient by
a small change of one shape is continuous. Choose $M_0$, then
$c_0$ and the upper bound on $\rho$, independently of $N$.

## 2. Effect of a move inside a string

The two one-coordinate matrices, with the same upper left entry
$u=(\lambda+ag)t$, are
$$
     \begin{pmatrix}u&a\\ gt&1\end{pmatrix},\qquad
     \begin{pmatrix}u&b\\ dt&1\end{pmatrix}.
$$
Both have determinant $\rho$ and trace $1+u$. Write $\xi$ for
the ratio of the smaller to the larger eigenvalue. Thus
$\xi=\rho(1+O(\rho))>0$. For a product matrix let $s$ be the
first entry of its bottom row divided by the second. On appending
one letter the two possibilities are
$$
       S_U(s)=gt+\frac{\rho s}{1+as},\qquad
       S_W(s)=dt+\frac{\rho s}{1+bs}.
$$
They map $[-C\rho,C\rho]$ into itself for $\rho$ small and $C$
large and fixed. All prefixes start with bottom ratio zero
before any letters are read. On this interval for the two $S$
maps and on $[0,1]$ for $U,W$, every $k$-th iterate of a single
map has derivative
$$
                         \xi^k(1+O(\rho)) .                   \tag{20}
$$
Indeed the derivative at its attracting fixed point is $\xi$
by the equal traces and determinants. For $S_U,S_W$ the
log derivative has Lipschitz constant $O(1)$ on an interval of
length $O(\rho)$. For $U,W$ it has Lipschitz constant $O(\rho)$
on the unit interval. In either case sum the deviations along
the orbit using the upper bound $2\rho$ on first derivatives.

For $j\ge2$ consider changing a block, after the two fixed
initial bits, as follows:
$$
       1\,0^{j-1}1\,0^{j+2}\quad\longmapsto\quad
       1\,0^j1\,0^{j+1}.
$$
Both lengths are $2j+3$. With arbitrary surroundings the change
**decreases** $b(\sigma)$ by
$$
                 2e\rho\,\xi^{j-1}(1+O(\rho)).               \tag{21}
$$

To prove this, first keep the initial 1 and take all the other
bits of the displayed block zero. When flipping a zero to one
the change in $\log D_\sigma(z_0)$ equals
$$
    f(s,x)-f(r,y),\quad
    f(s,x)=\log\frac{1+as+(gt+us)x}{1+bs+(dt+us)x}.
$$
Here $s,r$ are the two bottom ratios just before that bit, and
$(x,y)$ is the pair supplied by the suffix just after it acting on
$z_0$. This follows by factoring the two full matrix denominators
at that position. The term $f_s=a-b+O(\rho)$ uniformly and
$f_x=O(\rho)$.

After the initial 1, the two bottom ratios are
$dt+O(\rho^2),gt+O(\rho^2)$, interchanged from their fixed
values $s_*,r_*$ under a long run of zeros, which are
$gt+O(\rho^2),dt+O(\rho^2)$. At the nearer flip position (20)
therefore gives
$$
 s-s_*=(d-g)t\,\xi^{j-1}(1+O(\rho)),\quad
 r-r_*=(g-d)t\,\xi^{j-1}(1+O(\rho)).
$$
At the farther position these errors are $O(\rho\xi^j)$.
Both suffix pairs are within $O(\xi^{j+1})$ of their common
limiting pair for all zeros. Thus the nearer change of $\log D$
minus the farther one is
$2(a-b)(d-g)t\,\xi^{j-1}(1+O(\rho))$, with leading term
$-2e\rho\,\xi^{j-1}$.

Finally the change in $\log|G(T_\sigma z_0)|$ between the two
variants is $O(\rho^2\xi^{j-1})$. The images differ by at most
$O(\rho^3\xi^{j-1})$, since the $j-1$ common zeros have (20)
and there are at least three further common bits including the
initial 1 of the block. Divide the change of $G$ by its lower
bound $c\rho\delta$. This proves (21) with no dependence on the
other blocks or on $N$.

## 3. Coarse choice followed by successively smaller moves

Choose $J\ge2$ minimally so that
$3e\rho\,\xi^{J-1}\le c_0v$. Thus $J=O(1+N/L)$.
At the end of the word reserve $\lceil C_3/\rho\rceil$ blocks
at each $j=2,\ldots,J$, all initially in the nearer configuration.
Their total length $s$ is $O(C_3 J^2/\rho)$. Choose $C_3$ large
and fixed as specified below.

Before this fixed portion use the coarse argument of
[the radius proof](radius.md#4-lower-bound-on-the-radius), with
$n$ **unreserved** symbols including the first two. It gives
$$
                    0\le b(\sigma)\le C_4\rho                  \tag{22}
$$
whenever
$$
       \log(1/\delta)\ \ge\
       \frac{L^2+C_5 L}{e\rho} + s(L+C_6\rho) .                \tag{23}
$$
Here the constants are independent of $s$ and $J$. In more
detail the reserved suffix contributes a fixed term
$\log(1/D_{\rm suffix}(z_0))\le s(L+C_6\rho)$. It supplies a
fixed pair in the unit square to the unreserved part. The term
$\log|G(T_\sigma z_0)|$ is $\log|g_0|+O(\rho)$ with the same
$g_0$ for all the words. Thus the endpoints for constant and
alternating unreserved strings have the same overlap bounds as
before, translated by a common constant. Taking $C_5$ large,
the first interval starts to the left of zero under (23).
The intervals then cover arbitrarily large positive values.
A single flip in the unreserved part changes $b$ by at most
$C_4\rho$, including the two error terms. Take the nonnegative
side of a crossing.

Now for $j=2,3,\ldots,J$, make moves in the reserved blocks
of index $j$ while preserving nonnegativity. Each decreases $b$
by between $e\rho\xi^{j-1}$ and $3e\rho\xi^{j-1}$ by (21).
Choose $C_3$ so large that the full available decrease exceeds
$C_4\rho$ at $j=2$ and $3e\rho\xi^{j-2}$ at every $j>2$.
This is possible since $\xi/\rho\to1$ and $C_4$ is independent
of $C_3$. At each index the residual is therefore at most
$3e\rho\xi^{j-1}$. At $J$ it meets the required tolerance.
We have proved a contact for every perturbation under (23),
including the unperturbed equation by (1). Since
$sL=O((L+N^2/L)/\rho)$, (19) follows.

## 4. An estimate without the switch

There are constants $c,C>0$ such that, on the original product,
for $\delta>0$ with $\log(1/\delta)\ge C L^2/\rho$,
$$
 \min_{z\in C^2}|(E+G)(z)|
   \ \le\ C\delta\exp\!\left(-c\sqrt{\rho L\log(1/\delta)}\right). \tag{24}
$$
Indeed choose $N$ to be the integer part of a sufficiently small
positive constant times $\sqrt{\rho L\log(1/\delta)}$. Increase
the fixed threshold $C$ and the lower bound on $m$ if necessary.
The preceding construction through (23) yields a terminal
solution with the chosen bits and the specified runs of twos.
Replace the two terminal Hazel tails by all twos. These give
points of $C$, since the original graph permits the initial run
after either chosen prefix and continuing with twos. The change
at the terminal square is $O(\omega^N)$ and $F_\sigma$ has
bounded derivatives there. To return to the original equation
multiply by $D_\sigma$ at the replacement point, which is
$O(\delta)$ by (22) followed by the moves, $|E(z_0)|\asymp1$
and the bounded oscillation. This gives (24). It is a bound on
the residual, with no assertion that the residual can be made
zero at a fixed nonzero perturbation.
