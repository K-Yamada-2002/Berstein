# Renewal in the continuant and in the cyclic derivative

Keep [the frequency notation](frequency.md). We give two versions
of one estimate. Use $p=2$ for open words and $p=1$ for
periodic words. Take $n\ge n_0=\max(1,pm)$ and set
$$
  \begin{array}{c|c|c|c}
   &\text{words} & L(w) & \mathcal L_m(F)\\ \hline
   p=2 & w\in\mathcal V_n(t)&2\log Q_w
        & a_t\int F\,d(\kappa_t^{(m)}\otimes\kappa_t^{(m)})\\
   p=1 & |w|=n,\ H(w)\le t &\lambda(w)
        & \int F\,d\omega_t^{(m)} .
  \end{array}
$$
The laws and the pressure slope $B(t)=-P_t'(s)>0$ are from
[fixed digit lengths](../2026-12-28-periods/README.md).
The periodic count uses every starting word once at every
length. Write $L(w)=\lambda(w)$ even for imprimitive words,
so $L(w^k)=kL(w)$ in that row.

There are constants $c,C>0$ independent of $t$ such that for
every interval $I\subset[-M,M]$ with any endpoint convention,
$T\ge1$ and $|F|\le1$ as above,
$$
 \sum_{n\ge n_0}\ \sum_{w}
   1_{\{L(w)-T\in I\}}e^{-sL(w)} F(w)
     =\frac{|I|}{B(t)}\,\mathcal L_m(F)
                      +O_M(e^{Cm-cT}).                         \tag{4}
$$
The same estimate holds after restricting to either parity
of $n$, multiplying the main term by $1/2$.
In particular, even fixing $m$ proportional to $T$ with a
sufficiently small constant, the absolute error in total
variation of the digit projections decays exponentially.
Intervals may be singletons.

## 1. Summing in digit length

Use the Laplace series
$$
       G(z)=\sum_{n\ge n_0} Z_{n,m}(z;F)
$$
with real part of $z$ positive, changing to the periodic sum
in the second case. For parity impose that restriction on
the sum. We claim in a fixed strip about $\Re z=0$,
$$
       G(z)=\frac{r}{z}+G_0(z),\qquad
       |G_0(z)|\le C e^{Cm}(1+|z|)^C,\qquad
       r=\frac{\mathcal L_m(F)}{B(t)}                          \tag{5}
$$
with $G_0$ holomorphic, halving $r$ for parity.

Near zero use ordinary blocks of a sufficiently large fixed
**odd** length $b$ and end blocks of length in $[m+b,m+2b)$
as in [Section 3](frequency.md#3-corrections-and-the-full-sum).
We recall the details needed for large $m$. The perturbation
estimates of [the cut proof](../2026-12-28-periods/cuts.md)
hold on a fixed small disk here, allowing the extra length
$m$ at the one or two distinguished blocks at multiplicative
cost $e^{C|z|m}$ per such block. In fact all scale differences
over three or more blocks still have their original bounds.
Only the singleton ratios can grow with the end lengths,
bounded by $e^{C|z|(m+2b)}$, appearing once per special block.
In the circular comparison use the same bound for the full
uncut weight. The absolute estimates and the passage to
$L^2$ therefore incur at most $e^{C|z|m}$ with an enlarged
constant. Ordinary blocks retain the original bounds.

For each residue of $n$ modulo $b$ leave fixed end lengths
as indicated, with $k$ ordinary blocks between or following.
By the [open formula](../2026-12-28-periods/open.md)
and [distinguished cyclic formula](../2026-12-28-periods/cycles.md)
we obtain
$$
                 Z_{n,m}(z;F)=e^{nP_t(s+z)} J(z)
                               +O(e^{Cm-c' n}).                \tag{6}
$$
Indeed the ordinary string contributes the rank-one term
$z_*^{-k}Q$ with $z_*=\exp(-bP_t(s+z))$, and an exponentially
small remainder. The end operator series, now weighted by
$z_*^{i+j}$, converge absolutely on a fixed small disk, even
in the norms used for the joint test or the cyclic trace.
The omitted tails decrease exponentially in $k$.
Converting to $n$ costs $e^{Cm}$ at most. This gives a
holomorphic $J$, possibly depending on the residue, bounded
by $C e^{Cm}$. By the fixed-length limits $J(0)=\mathcal L_m(F)$
in every residue. The finitely many lengths per residue too
short for the construction also satisfy (6) by enlargement
of $C$.

Now sum (6) along residues, taking step $b$ or $2b$ as
appropriate. The denominators are $1-\exp(bP_t(s+z))$ or
$1-\exp(2bP_t(s+z))$. The pressure is uniformly holomorphic
near zero in $z$ with slope bounded away from zero. Thus on
a smaller fixed disk these denominators vanish simply at
zero alone. There are $b$ residue sums in either case since
$b$ is odd. Their total residue gives (5), with the bound
on the holomorphic part by the maximum principle.

Away from zero use [(1)](frequency.md). To extend it to a
strip, fix a small constant $a>0$ and $|\xi|\ge\epsilon$.
At either line $\Re z=\pm a$ the trivial bound is $C e^{C a n}$
by real masses and $L(w)\le C n$. Multiply the length sum by
$\exp(D n(z-i\xi)^2)$ with fixed $D>0$. On $\Re z=0$ use
(1) with $\epsilon/2$ and use the trivial bound for
$|\Im z|<\epsilon/2$, absorbing that part by the Gaussian.
The resulting bound is $C(1+|\xi|)^C e^{Cm-c'n}$ there,
and $C e^{C' n}$ on the outer lines. The three-lines theorem
in each half gives the first form with a smaller exponential
rate at $z=x+i\xi$, $|x|$ sufficiently small, since the
multiplier has modulus $\ge1$ at these points. The length
series therefore converges normally there. Choose $\epsilon$
within the small disk of the preceding argument. Agreement on
the right gives (5) throughout a common strip.

## 2. Sharp intervals

For a smooth test $f$ supported on $[-M-1,M+1]$ invert the
Laplace transform against $f(L-T)$ on a line of small positive
real part. The integrand is
$G(z)e^{zT}\int f(v)e^{zv}\,dv$ with factor $1/(2\pi i)$.
Move to a line of small negative real part, picking up
$r\int f$. Estimate (5) and repeated integration by parts
give an error $O_M(e^{Cm-cT}\|f\|_{C^k})$ for some fixed $k$.
For nonnegative tests $F$ majorize and minorize $1_I$ by
smoothing after enlarging and shrinking $I$ at both ends by
$h=e^{-\nu T}$. Use a nonnegative mollifier of radius $h/2$
and take the minorant zero for short intervals. The mass
errors in the main term are $O(h)$, and $\nu>0$ sufficiently
small absorbs $h^{-k}$ after decreasing $c$. Split general
$F$ into bounded nonnegative parts. This proves (4).
By integration in the interval endpoint the same conclusion
holds with $1_I$ replaced by a fixed bounded-variation test
of $L-T$, with its integral replacing $|I|$.
