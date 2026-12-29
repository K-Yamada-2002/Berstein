# An endpoint test with one free shape

Use the [notation](README.md) of the two tails and the
[transfer hypothesis (H)](../2026-12-21-transfer/README.md).
The interval in (H) is common to a real open neighborhood
of a configuration whose two pasts are realizable. The
proof below does not require a recurrence assumption or an
estimate on a renewal remainder. It does require a genuine
interval in its third condition.

## Producing one cancellation of either sign

Write
$$
 X_r(x)=p_r(x)-p_r(\alpha),\qquad
 Y_s(y)=p_s(y)-p_s(m).
$$
Both $\alpha$ and $s_*$ are realizable pasts, by the two
loops, since the past shape is evaluated with the most
recent digit first. Their forward limits are respectively
$\alpha$ and $m$. The first $K_o$ contains points on both
sides of $\alpha$, using its outgoing digits 3 and 1. The
second contains a point above $m$ by (1) of the
[loop calculation](obstacle.md).

Assume (H). We use the
[transfer lemma](../2026-12-21-transfer/README.md#2-形と幅比を独立に合わせる)
that for any pair of terminal states, any two shapes
in $[0,1]$, and either sign of any nonzero coefficient, the
two-tail projection contains some fixed nontrivial interval
throughout a real parameter neighborhood. Its proof appends
connectors and two independent loop counts followed by long
terminal words realizing the pasts of (H). Only the existence
of this interval will be needed, not its location.

For any fixed $r,s$ and desired sign choose $x_0,y_0$ with
$Y_s(y_0)>0$ and $X_r(x_0)$ nonzero of the opposite sign.
Set $u=-X_r(x_0)/Y_s(y_0)$. Cut the two addresses at the first
prefixes $A,B$ with positive scales
$$
 l_A=(d_A+r b_A)^{-2},\qquad l_B=(d_B+s b_B)^{-2}
$$
below a common threshold tending to zero. Here $a_A,b_A,c_A,d_A$
are the four entries of the continued-fraction matrix of $A$
in row order. The exact identity is
$$
 X_r(F_A z)=X_r(F_A 0)+(-1)^{|A|}l_A p_{r_A}(z),
 \qquad r_A=(c_A+r a_A)/(d_A+r b_A),
$$
and similarly for $Y$. Appending digit $d$ multiplies scale by
$(d+r_A)^{-2}\in[1/16,1]$ and replaces $r_A$ by $1/(d+r_A)$.
Thus $l_B/l_A$ stays in a compact positive range. Take a
subsequence fixing terminal states and parities and making the
two resulting shapes and the ratio converge.

Apply the transfer lemma at these limiting shapes and the
limit of $(-1)^{|B|-|A|} u l_B/l_A$. Let $h$ be strictly inside
the resulting common interval. Choose
$$
   u_{A,B}=-\frac{X_r(F_A 0)+(-1)^{|A|}l_A h}{Y_s(F_B 0)}.
$$
This tends to $u$, so the common interval is valid at the
actual parameters including the changed ratio for all sufficiently
late members of the subsequence. Fix one such pair. At
$u_{A,B}$ the normalized target is exactly $h$.
By continuity the same construction covers a neighborhood of
zero in $D(r',s',T')$ throughout a neighborhood of
$(r,s,u_{A,B})$. This tunes a cancellation with the prescribed
center. Merely knowing that intervals accumulate there would
not suffice.

## Moving between arbitrary scales

Take $r=\alpha$, $s=s_*$ in the preceding construction, getting
one such open neighborhood for each sign. Put
$\xi=\alpha^4,\ \eta=\Lambda^{-2}$. Then $\log\xi/\log\eta$
is irrational. Otherwise nonzero integer powers of the two
would coincide in $\mathbb Q(\sqrt2)\cap\mathbb Q(\sqrt{26})
=\mathbb Q$. Neither unit raised to a nonzero integer power is rational, by applying its quadratic conjugation.

For arbitrary $r,s,T$ with $T\ne0$, prepend $2^{2k}$ and
$V^n$ with $V=323111$. Both centers are fixed, so the image
from the restricted tails is exactly
$$
             l_A D(r_A,s_B,T l_B/l_A).                           \tag{1}
$$
The shapes tend to $\alpha,s_*$ as $k,n\to\infty$. The scales
are asymptotic to $C_r\xi^k,E_s\eta^n$ with strictly positive
constants, by diagonalizing the two fixed positive matrices
for $22,V$. By irrationality we can take $k,n$ simultaneously
arbitrarily large while placing the new ratio inside the open
range already obtained for that sign. Explicitly, density of
$k\log\xi$ modulo $\log\eta$ gives arbitrarily late hits in a
smaller open interval. The required $n$ then tends to infinity
as well. In (1) one fixed pair of counts suffices for an open
neighborhood of the original parameters. We have proved a
locally uniform two-sided interval about zero.

On the compact parameters $0\le r,s\le1$,
$16^{-6}\le |T|\le16^6$, take a finite subcover and the smallest
of the positive radii, say $R$. For larger $|T|$ prepend the
smallest number of **whole** second loops with $|T|l_B\le1$.
For smaller $|T|$ prepend the smallest number of whole first
loops $22$ with $l_A\le |T|$. An empty prefix has scale 1.
Each new loop multiplies its scale by at least $16^{-6}$,
so (1) has a ratio in the compact range. Also
$l_A\ge16^{-6}\min(1,|T|)$. Thus $c=16^{-6}R$ works. This
implies the one-sided condition in the [statement](README.md).

## One-sided sufficiency

Hold $s=s_*$ fixed. For $k\ge 10$ let $Z_k$ consist of
positive $T$ such that
$$
     [-1/k,0]\subset D(r,s_*,T)\qquad (|r-\alpha|\le 1/k).
$$
This is relatively closed in $(0,\infty)$ by compactness of the
two tail sets. One can pass to a subsequence separately at
each fixed shape and height. If the third condition holds on a
nonmeagre set, some $Z_k$ has nonempty interior, by the definition
of meagreness and the Baire theorem for open intervals.
For this $k$, any $T$ in that interior, and an interior target,
the equation has a contact on an open set in $(r,T,h)$, where
$h$ is now the **uncentered** right-hand side
$$
                         p_r(x)+T p_{s_*}(y)=h .
$$

To vary the second shape as well, use coordinates $v=p_{s_*}(y)$.
The map from $v$ to $x$ is
$$
        x=\frac{h-Tv}{1-rh+rTv}.
$$
These are local coordinates on projectivities. For a matrix with
top row $(a,b)$ and bottom row $(c,d)$ in this convention
one recovers $r=-c/a$ and then normalizes $d+rb$ to 1 before
reading off $T=-a,h=b$. Both operations work in a neighborhood.
Varying $s$ simply precomposes the displayed map with
$v\mapsto v/(1+(s-s_*)v)$. It still has a contact for all nearby
parameters. All fractional expressions from the original
equation have positive denominators at $x,y$ in the tail sets.

Choose the first shape at the **realizable** point $\alpha$
and retain a smaller common interval. This is precisely (H).
This step is why the one-sided test asks for some neighborhood
of $\alpha$ at each good $T$. An interval at a single value of
$r$ with no control over nearby shapes is not used.

The contrapositive has a useful quantifier. If (H) fails,
outside a meagre set of $T>0$, for *every* neighborhood of
$\alpha$ and every $\epsilon>0$ one can choose $r$ in that
neighborhood and some $0<e<\epsilon$ with $-e\notin
D(r,s_*,T)$. Each nonmembership persists for small perturbations
of all four parameters. The explicit exclusion in
[the finite test](obstacle.md) proves only one range of errors.
