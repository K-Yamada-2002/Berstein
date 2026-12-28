# Four witnesses force a higher value

A one-sided distinction improves the estimate substantially.
Work at $t$ in the [range of the split lemma](README.md#theorem).
Assume $(t,t+g)$ misses $S$. Then the number of **all** centered
representations $D_t(0)$ is finite. In fact
$$
              \sup_{0<r\le1} N_r(D_t(r))<\infty.               \tag{1}
$$
This includes representations which are neither periodic limits
nor supported on the principal component. Compare the earlier
[finite graph assertion](../2026-12-28-conjugates/README.md#3-which-endpoint-words-have-quadratic-arms)
for recurrent components at a left endpoint of a Lagrange gap.

## The four-point argument

Choose $R_0$ as in the [two-cut lemma](splits.md), with $2R_0<g$.
Write $\epsilon$ for the error of the witnesses. We prove that in
any first-coordinate interval of length $R_0$ there cannot be
four ordered witnesses
$$
     x_1<x_2<x_3<x_4,\qquad x_{i+1}-x_i\ge s,\qquad
                  32\epsilon\le s\le R_0,\quad s>0 .
$$
Indeed $y_1>y_2>y_3>y_4$. Take the first split of $x_3,x_4$ for
the left arm, and the first split of $y_1,y_2$ for the right.
As in the two-cut lemma the finite agreement on the past suffices
to apply the split lemma, and we may use the two limiting
separators. The resulting coordinates satisfy
$$
       x_3\le X\le x_4,\qquad y_2\le Y'\le y_1,\qquad
       s-\epsilon\le\Delta=3+X+Y'-t\le R_0+\epsilon .
$$

At any retained noncentral site use the comparison (4) of the
[two-cut lemma](splits.md#every-retained-noncentral-height).
On its own arm, of coordinate $U$, one of the two witnesses
shares all retained digits and gives the correct sign, possibly
with equality. Put $d=|U-U_i|$ for this choice. On the opposite
arm we have $|V'-V_i|\le d+\Delta+\epsilon$. Therefore
$$
 h_{\pm j}\le t+\epsilon-q_j^2 d+
               (d+\Delta+\epsilon)/(9q_{j-1}^2)
           \le t+\epsilon+(\Delta+\epsilon)/9
           \le t+\Delta/4 .
$$
The last inequality follows from $\Delta\ge31\epsilon$.
Here the allowance is a fraction of the **upward** displacement.
We need no lower bound on $d$ or on $s/R_0^3$.

Use finite padded versions to approximate each new coordinate
within $\Delta/16$ and each retained noncentral height within
$\Delta/8$. All newly added positions still have height below
$t$, since their original bound $c$ increases by at most
$2R_0+\Delta/16$. The resulting strict central maximum is
in $(t,t+2R_0)$, and is in $S$ by periodic padding. This is
impossible.

For exact pairs take any four in the interval and their minimum
spacing. For $0<r<R_0/32$ use $\epsilon=r$ and $s=32r$.
A maximal separated set has at most three members in the interval.
Each covers a rectangle of side lengths at most $64r,66r$, by
the central relation. A fixed finite number of initial intervals
suffices. Larger $r$ cost only a bounded covering of the unit
square. This proves (1). In particular neither a positive
dimension hypothesis nor a lower bound uniform in $t$ on the
length of a possible gap is required.

## A direct estimate in the middle range

The [pressure argument](middle.md) gives, under the same upper
gap hypothesis for $t\in[4.127328,4.216371]$, its local estimate
with exponent **$\sigma_0=.05999999$ itself**. To see this, let
$0\le\epsilon\le r$ and $32r<R\le R_0$. In a first-coordinate
interval of length $R$, take a $32r$-separated sample. Divide
it as evenly as possible into a lower and an upper part, without
dyadic groups. Use the first coordinates of the upper part and
the second of the lower. If both have usable cuts as defined
in that proof, the preceding comparison applies unchanged. For
each site take a witness sharing its retained prefix on the
required side. Here the separation between parts gives
$\Delta\ge32r-\epsilon$. Thus at least one part has no usable cut.
The discarded-point estimate gives $O((R/r)^{\sigma_0})$ for
that part, hence for the whole sample. The argument needs no
scale iteration. A fixed initial subdivision and the same final
rectangles as above give the claim for all ratios. The exponent
does not by itself imply finiteness in the middle range.
