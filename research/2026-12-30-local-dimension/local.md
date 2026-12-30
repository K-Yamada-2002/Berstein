# Passing to local dimensions and to open sets

Use [the finite formula](finite.md) on the graphs $Y_n$ of
[(7)](limits.md#consequences-for-a-single-height), with lower
cuts $a_n=t-\epsilon_n$. Let
$$
 B_T(t)=\lim_n B_T(Y_n,a_n),\qquad T=M,L .
$$
The limits below exist independently of the choices in (7).
Write $U_\eta=(t-\eta,t+\eta)$.

## The local formulas

For either $T$ and all $t>0$,
$$
 \begin{aligned}
 \lim_{\eta\downarrow0}\dim_H Z_T^*(U_\eta)
 &=\lim_{\eta\downarrow0}\dim_{\rm A} Z_T(U_\eta)
   = B_T(t),\\
 \lim_{\eta\downarrow0}\dim_H T^*(U_\eta)
 &=\lim_{\eta\downarrow0}\overline{\dim}_{\rm B}(T\cap U_\eta)
   =\delta_T(t)=\min(1,B_T(t)),\\
 B_L(t)&=2D(t)=2\dim_H G(t)=2\dim_P G(t).
 \end{aligned}                                                  \tag{11}
$$
All intermediate dimensions agree locally. In particular the
values themselves have equal local Hausdorff, packing, lower and
upper box dimensions. These are limits of dimensions of windows.

Indeed, writing $V_n=(a_n,\infty)$, we have for all large $n$
$$
 Z_T(U_{\epsilon_n})\subset Z_{T,Y_n}(V_n)
                   \subset Z_T(U_{\epsilon_n+e_n+1/n}).
$$
For $M$ this follows from the inclusions of shifts in (7).
For $L$ use eventual membership of each realizing ray in $Y_n$
as proved there. After discarding a further finite prefix its
tail admits a left extension in the graph. The original
bilateral limit still occurs. In the opposite direction the
graph supplies genuine one-sided expansions, with the same
limits after forgetting the initial past. Both inclusions
hold for strict witnesses too, and taking $h_0$ gives the
corresponding height inclusions.

By (3), the infimum over windows on the left of the Assouad
dimensions of the triples is at most $\liminf B_T(Y_n,a_n)$,
while the infimum over windows on the right of the Hausdorff
dimensions of the strict triples is at least $\limsup B_T(Y_n,a_n)$.
The opposite ordering of these infima is automatic. The same
squeeze after projection proves the second equality line. Finally
$B_L(Y_n,a_n)=2 f_n$ by (2), so (8) proves the last line.

In fact $B_T(Y_n,a_n)$ decreases, by (3) and the inclusions of
the restricted **graph** triple sets under refinement. When
trimming a larger graph's vertices gives a path in the preceding
one, the same limiting witness works there. The strict end tests
in (2) need not be transported individually through the refinement.

## Arbitrary open sets and exact finite windows

For every open $U\subset(0,\infty)$,
$$
 \begin{aligned}
 \dim_H Z_T^*(U)=\dim_P Z_T(U)&=\sup_{t\in U}B_T(t),\\
 \dim_H T^*(U)=\dim_P(T\cap U)&=\sup_{t\in U}\delta_T(t),\\
 \dim_H(L\cap U)&=\min(1,2\dim_H\lambda^{-1}(U)).
 \end{aligned}                                                  \tag{12}
$$
Indeed take small windows inside $U$ for the lower bounds.
For the upper bounds cover $U$ by windows with packing dimensions
within $\epsilon$ of the local bounds and take a countable subcover.
Use countable stability and then (6). The two kinds of dimension
agree for the unrestricted sets too. We do not infer a global
upper box bound from a countable cover.

If $b\notin M$, use an exact finite presentation of $Y=X_b$,
as in the [gap construction](../2026-12-29-countable/graphs.md#the-two-thresholds).
It has maximum strictly below $b$ when nonempty. For **any** $a<b$
we get the full conclusions of (3) on the open window $(a,b)$
with the numerical exponents (2), since the bilateral paths of
height below $b$ lie in $Y$ and the same eventual-membership
argument applies to the realizing rays. There is no condition
$a\notin M$. In addition,
$$
 \dim_H\lambda^{-1}((a,b))=\dim_P\lambda^{-1}((a,b))
                   =\max_{C:\ p_C>a} d_C .
$$
Use (12) before projecting the triples and use (6), without
truncating the dimension at $1/2$.

## Reading a local formula without a rate

In particular every positive local dimension in (11) is visible
arbitrarily close by strict maxima with products of two loop
alphabets, allowing a fixed periodic end for $M$. The product
dimensions approach the local dimension of the triples, and
those of their images approach that of the values. The claim is
about arbitrarily small **open windows**. At a single height the
pairs obey an exact sum constraint. Replacing a window by its
center inside these dimension formulas would not be justified.
