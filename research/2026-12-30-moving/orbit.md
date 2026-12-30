# A pair of integer changes with controlled parameter derivative

Use $G_0=\mathrm{SL}_2(\mathbb R)$, $\Gamma_0=\mathrm{SL}_2(\mathbb Z)$.
Let $g$ be a $C^2$ map from a neighborhood of a compact parameter
box in $\mathbb R^p$ to $G_0$. Suppose $\partial_1g$ is nowhere
zero there. We can shrink the box so that one matrix entry has
first partial bounded away from zero with fixed sign.
Fix any $H_0\in G_0$.

## Lemma

There are $\kappa>0$ and $B>0$ with the following property.
Take $R$ sufficiently large and $T=R^B$. Except on a set covered
by $O(R^2 R^{b(p-1)})$ cubes of side $R^{-b}$, with some $b>4$,
at **each** parameter $z$ one can choose $\gamma_1,\gamma_2\in\Gamma_0$
so that
$$
 H(w)=\gamma_1^{-1}g(z+w/T)\gamma_2
       = u_{\ell(w)} H_0 + O(R^{-\kappa}),\qquad |w|\le1.          \tag{1}
$$
Here $u_t=I+tE_{12}$, $\ell$ is real linear with bounded
coefficients, $|\ell(e_1)|$ is bounded below, and the error
is in $C^2$. Constants can depend on the box and target.
$B$ can be chosen arbitrarily large after a fixed lower bound.

## Effective input

Use [Lindenstrauss, Mohammadi and Wang, Theorem 1.1, p. 3](https://arxiv.org/pdf/2211.11099v2#page=3)
on $Z=(G_0/\Gamma_0)^2$ with the arithmetic product lattice.
The acting group is the diagonal $G_0$. For $x_0$ in a fixed
compact set, large $R$ and $T\ge R^A$, either the averages of
smooth test functions on
$$
 a u_t x_0,\qquad 0\le t\le1,\qquad
 a=\operatorname{diag}(\sqrt T,1/\sqrt T)
$$
differ from Haar integrals by at most a fixed Sobolev norm
times $R^{-\kappa_1}$, or $x_0$ is within
$R^A(\log T)^A/T$ of a periodic diagonal orbit of volume at most $R$.
We use only this alternative. In the first case choose a nonnegative
smooth bump on a fixed chart about $(\Gamma_0,H_0\Gamma_0)$,
supported at radius $R^{-\kappa}$ and equal to 1 on half that ball.
Its integral is $\gg R^{-6\kappa}$ and its Sobolev norm
is $O(R^{C\kappa})$ by rescaling on a compact chart. Choose
$(6+C)\kappa<\kappa_1$. The segment must hit the support.

## Fixing the direction before the hit

Write $Z_j=(\partial_jg)g^{-1}$ at $z$. These are traceless.
Choose $L$ from a bounded set so that
$$
       |(\operatorname{Ad}_{u_t L} Z_1)_{12}|\gg1
                       \quad(0\le t\le1).                     \tag{2}
$$
Indeed for $Z_1$ with rows $(a_1,b_1),(c_1,-a_1)$ the upper-right
entry after conjugating by $u_v$ is
$b_1-2a_1 v-c_1v^2$. At one of $v=-1,0,1$ it is uniformly
bounded away from zero by interpolation. Now set
$L=\operatorname{diag}(D,D^{-1})u_v$ with $D$ a fixed sufficiently
large number. The polynomial is evaluated at $v+t/D^2$ and
multiplied by $D^2$.

Take $x_0=(L\Gamma_0,Lg(z)\Gamma_0)$. At a successful hit we have
$$
 M_1=a u_t L\gamma_1=I+O(R^{-\kappa}),\qquad
 M_2=a u_t Lg(z)\gamma_2=H_0+O(R^{-\kappa}).
$$
The quotient metric and matrix coordinates are comparable on
these two target charts. Both integer matrices and their inverses
are $O(\sqrt T)$. At $w=0$ the lifted value is $M_1^{-1}M_2$.
Its derivative in $w_j$ there equals
$$
       M_1^{-1} T^{-1}\operatorname{Ad}_{a u_t L}(Z_j) M_2
       =(\operatorname{Ad}_{u_t L} Z_j)_{12} E_{12}H_0
          +O(R^{-\kappa}+1/T).
$$
The second derivatives on the unit box are $O(1/T)$.
With these leading coefficients for $\ell$ this proves (1),
using (2). In particular density without control of the
approach directions would not suffice for this argument.

## The periodic alternative

If $(g_1\Gamma_0,g_2\Gamma_0)$ is on the indicated periodic orbit,
$h=g_1^{-1}g_2$ commensurates $\Gamma_0$ because the stabilizer,
conjugated by $g_1^{-1}$, has finite covolume and is contained in
both $\Gamma_0$ and $h\Gamma_0h^{-1}$. Thus $h=M/\sqrt n$ with
$M$ a primitive integer matrix of determinant $n>0$.
For example, the two unipotent powers in the finite-index
subgroup imply that conjugating the two elementary off-diagonal
matrices by $h^{-1}$ gives rational matrices. Their kernels
give rational column directions for $h^{-1}$. The ratio
between the column factors is rational by either conjugation.
Clear denominators and use determinant one.

By elementary integral row and column operations $M$ has Smith
form $\operatorname{diag}(n,1)$ with both base changes of
determinant one, using a simultaneous reflection if needed.
The index of the intersection in $\Gamma_0$ is at least $n$.
Indeed in this form its upper-right entries must be divisible by
$n$, distinguishing $u_0,\ldots,u_{n-1}$. The orbit volume is
this index times a fixed covolume, up to a fixed normalization
of Haar measure. Thus $n\ll R$.

Take lifts of the close point with
$g_1=L+O(R^{-b})$, $g_2=Lg(z)+O(R^{-b})$ where
$b=B-A-1>4$. These exist by compactness and the distance
in the second alternative. It follows that
$g(z)=M/\sqrt n+O(R^{-b})$. On the compact box the four entries
of $M$ are $O(\sqrt R)$, so there are only $O(R^2)$ choices.
For each matrix, divide the last $p-1$ coordinates into cubes of
side $R^{-b}$. On each such cube monotonicity in the first
coordinate and bounded derivatives in the rest confine the
parameters to boundedly many full cubes of that side. This
proves the exceptional cover. Its sum of $(p-\eta)$ powers tends
to zero for every $0<\eta<1-2/b$.
