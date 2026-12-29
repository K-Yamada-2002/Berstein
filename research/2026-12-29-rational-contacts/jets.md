# Approximating every incident point and projectivity

Use the graph and integer lists of [the scale calculation](scales.md).
Let
$$
 \mathcal I_{ij}=
 \{(g,x,y):g\in\operatorname{PGL}_2(\mathbb R),\
                    x\in K_i,\ y\in K_j,\ g(x)=y\}.
$$
Measure the distance between projectivities by normalizing
absolute determinant to one and minimizing the matrix distance
over the two signs. We call a primitive integer representative
one with greatest common divisor of its entries equal to one.

**Theorem.** Fix $\nu>0$ and any compact family of real
projectivities. There are $\eta,\sigma>0$ such that, for every
sufficiently large $T$, at least $cT^{d-\nu}$ integers
$m\in T[1-T^{-\sigma},1+T^{-\sigma}]$ have the following
simultaneous property.

For every $i,j$ and every $(g,x,y)\in\mathcal I_{ij}$ in the
family, there are at least $c m^{2d-\nu}$ distinct rational
projectivities $f$ satisfying
$$
 \begin{gathered}
        \det[f]_{\rm prim}=\operatorname{sgn}(\det g)\,m^4,
       \qquad  \mathrm{dist}(f,g)\le m^{-\eta},\\
 \dim_H \{z\in K_i: |z-x|\le m^{-\eta},\
               f(z)\in K_j,\ |f(z)-y|\le m^{-\eta}\}
                        >\frac{2d-1}4-\nu .                   \tag{3}
 \end{gathered}
$$
The same bound holds in the second coordinate. In particular
the primitive matrices have entries $O(m^2)$.
The integer **does not depend** on the chosen incident pair
or on the projectivity in this compact family. The matrices do.
This also works at unstable contacts, and at endpoints of a
gap of a fixed projection. The nearby rational projectivities
need not belong to that fixed projection family.

## Matching the image and derivative

Take $\sigma>0$ small enough for (1),(2) in [scales.md](scales.md)
and $0<\sigma<\min(1/10,\nu/10)$. Use all $m\in\mathcal M_T$.
Fix $0<\gamma<\sigma/10$ and $0<\epsilon<\gamma\sigma/4$.
We will prove (3) with any $0<\eta<\epsilon$.

Let $\alpha=\sqrt2-1$ be the fixed point of $F_2$.
For given $(g,x,y)$ take the initial digits of $x$ and $y$
through the first denominator at least $m^{\epsilon/2}$.
Append bounded paths to $o$ and if necessary one digit 2 to
prescribe the parity of each length. The two resulting words
$A,B$ still have denominators comparable to $m^{\epsilon/2}$
and their cylinder images are within $O(m^{-\epsilon})$ of
$x,y$. The compactness of the family and the bounded values
$x,y$ imply uniform upper and positive lower bounds on $|g'(x)|$
and a uniform bound on the coefficient $h$ in
$$
                   g(z)=y+g'(x)p_h(z-x),\qquad p_h(t)=t/(1+ht).
$$
Indeed for determinant-normalized entries $(a,b;c,d_0)$ the
norm of $(a x+b,c x+d_0)$ is bounded below and
$a x+b=y(c x+d_0)$. This also handles poles away from the
specified incidence.

Apply (1) to extend $A,B$ by even loops to words $U,V$ with
$$
 L_U(\alpha)=m^\gamma(1+O(m^{-\epsilon})),\qquad
 L_V(\alpha)=\frac{m^\gamma}{\sqrt{|g'(x)|}}(1+O(m^{-\epsilon})).
$$
Use $E$ empty and $z=\alpha$. The power saving follows since
$(\gamma-\epsilon/2)\sigma>\epsilon$. Choose the two parities
so that $v/u$ has the sign of $g'(x)$ where
$u=F_U'(\alpha)$ and $v=F_V'(\alpha)$. Then
$$
 x_0=F_U(\alpha)=x+O(m^{-\epsilon}),\qquad
 y_0=F_V(\alpha)=y+O(m^{-\epsilon}),\qquad
 v/u=g'(x)+O(m^{-\epsilon}).
$$

## Matching the remaining coefficient

For $l=c_U/L_U(\alpha),\ r=c_V/L_V(\alpha)$ we have
$$
 F_U(\alpha+z)=x_0+u p_l(z),\qquad
 F_V(\alpha+z)=y_0+v p_r(z).
$$
Set $C_t(z)=\alpha+p_t(z-\alpha)$. Direct composition gives
$$
        F_V C_t F_U^{-1}(z)
            = y_0+(v/u)\,p_{(t+r-l)/u}(z-x_0).
$$
Thus $t=l-r+uh$ matches the final coefficient exactly.
This $t$ is bounded independently of the approximations.
The resulting projectivity is within $O(m^{-\epsilon})$ of $g$.
Indeed these local coordinates give smooth matrix representatives
of determinant $v/u$, bounded away from zero in absolute value.

We can approximate $C_t$ by conjugating the **same size of
translation** $1/m^2$ used for all contacts. Let
$\tau_\delta(z)=z+\delta$. By the rank-one matrix identity
$$
 F_W\tau_\delta F_W^{-1}(z)=w+p_{\lambda}(z-w),\quad
               w=a_W/c_W,\qquad
              \lambda=-\delta\,\det[W]\,c_W^2 .                 \tag{4}
$$
In fact the matrix is
$I+\delta\det[W]\,(a_W,c_W)^{\mathsf T}(-c_W,a_W)$.
We will take $W$ a loop at $o$ with $c_W>0$.

Choose $t_1$ within $m^{-3\gamma}$ of $t$ and of absolute value
$\ge m^{-3\gamma}$. Start $W$ with a run of 2s of continuant
comparable to $m^{2\gamma}$. End it with four more 2s, inserting
an even loop between. Then $|w-\alpha|\ll m^{-4\gamma}$ since
$w$ is the convergent before the final digit. Apply (1) to
the first run, the loop and $E=222$, $z=0$,
$S=m\sqrt{|t_1|}$. Here $F_E(0)=F_{22}(1/2)$ lies in the
required interval and this denominator is $c_W$. Thus
$B$ of (1) is $\gg m^{1-7\gamma/2}$, giving
$$
 c_W=m\sqrt{|t_1|}(1+O(m^{-3\gamma})),\qquad
 \#\{W\}\gg m^{(1-7\gamma/2)(2d-\sigma)}\ge m^{2d-\nu}
$$
in the exponent comparison, since $d<1$ and $\gamma,\sigma$
were chosen small. Choose $\delta=\pm1/m^2$ to give $\lambda$
the sign of $t_1$. Then $|\lambda-t|\ll m^{-3\gamma}$,
including the case $t=0$.

## Exact contacts and errors

Take
$$
                      f=F_{VW}\tau_\delta F_{UW}^{-1}.
$$
The matrix in (4) is within $O(m^{-3\gamma})$ of the matrix
of $C_t$. On the outside $[V]$ and $[U]^{-1}$ have norm
$O(m^\gamma)$, so the resulting additional error is
$O(m^{-\gamma})$. This proves the distance bound. The
translation has primitive representative
$\left(\begin{smallmatrix}m^2&\pm1\\0&m^2\end{smallmatrix}\right)$,
and all other factors are integral unimodular. Thus the
product remains primitive and has the stated determinant.
Different $W$ give different fixed points $a_W/c_W$ in (4)
because the penultimate convergents end with 2 and have unique
finite expansions with last digit greater than one. The
translations are nonzero, so these projectivities and hence
the resulting $f$ are distinct.

By (2) there is a set of $z\in K_o$ of dimension exceeding
$(2d-1)/4-\nu$ with $z+\delta\in K_o$. Then
$$
     f(F_{UW}z)=F_{VW}(z+\delta)\in K_j,\qquad F_{UW}z\in K_i .
$$
Both points have the prescribed initial digits. The distances
to $x,y$ are $O(m^{-\epsilon})$. These two finite word maps
are bi-Lipschitz on $[0,1]$, so the dimension is preserved.
There is no uniformity claim about their bi-Lipschitz constants.
This completes the proof.
