# A profile for the derivative and for marked heights

Use (1)–(11) in [the endpoint calculation](profiles.md).
Let $T>0$ be fixed. Put $z=\log(1/r)$, and define a finite
measure on $[0,T]$ by
$$
 \mathcal G_z=\frac{t^{-2s}}{BZ}
    \sum_{v\in E}(u+w)_*
       \big(1_{\{u+w\le T,\ a_v u\le w\le b_v u\}}
                    M_{x_v}^{[z]}\otimes M_{y_v}^{[z]}\big).
                                                               \tag{13}
$$
Here $(u+w)_*$ denotes projection by addition. We also allow
the phases to vary independently in this definition, writing
$\mathcal G_{\boldsymbol z}$, and identify any such measure
with its density when available. The following statements
concern (1), without any further arithmetic assumption.

**Claim.** For some $p>1,\epsilon_1>0$ all these measures
have uniformly bounded $L^p$ densities, continuous as a
family in $L^p$. Moreover
$$
 \big\|r^{1-2s}d'(t-r\,\cdot)-\mathcal G_z\big\|_{L^p[0,T]}
                                     =O(r^{\epsilon_1}).       \tag{14}
$$
In particular all subsequential limits are given by (13)
with phase vectors in the closure of the one-parameter orbit,
and each such vector gives a limit. For degree four this
contains distinct limits by [the averaging argument](frequencies.md).
The powers in the claim may be small.

We will use smooth kernels $\psi$ supported in a fixed compact
interval with integral zero, $\psi_R(u)=R\psi(Ru)$, $R\ge2$
dyadic. All measures on a bounded interval are extended by
zero. Constants may depend on $T,t,\psi$.

## Smoothing inside the fixed graph

First, for the Hausdorff measures $m_1,m_2$ of the two arm
sets in (2), and real $C^2$ maps $f,g$ on their intervals
with bounded derivatives through order two and absolute
first derivatives bounded below, we have
$$
        \|\psi_R*(f_*m_1)*(g_*m_2)\|_1\ll R^{-\eta}            \tag{15}
$$
for some $\eta>0$, uniformly with fixed bounds. We can
include an arbitrary restriction by the first $\epsilon k$
digits on each side, with no normalization, where $k=\log_2 R$
and $\epsilon>0$ is sufficiently small. For maps on a fixed
neighborhood of an arm piece one may first prescribe a
fixed prefix there, and extend the maps over the rest of the
interval with the required bounds.

We give the details relating this to the
[finite-length argument](../2026-12-28-absolutely/smoothing.md).
That proof uses a distribution of slopes on stopped words and
an ordinary $L^2$ average over the slope. The
[slope estimate with an extra map](../2026-12-28-absolutely/slopes.md#an-extra-smooth-map)
applies with weights $\ell_p^s=Q(p)^{-2s}$ at fixed length
to **any** subset of arm prefixes in $P$. They are all
minimum-test words at $t$ by existence of a true extension,
with reversal allowed. Use exactly the scales there, with
our fixed alphabet size $A$, $c=\lceil\log_2((A+1)^2)\rceil$,
$\beta=1/(10000c)$,
$$
        \delta=R^{-1+\beta},\quad \rho=R^{-2\beta/3},
        \quad H=R\delta\rho=R^{\beta/3}.
$$
On the first side stop $p$ at scale $\delta$ and its continuation
$j$ at relative scale $\rho$ (stop the new word by its own
continuant). Stop $k'$ on the second side at $\delta\rho$.
Both initial restrictions are then determined. Stop scales
are comparable to the thresholds. Work separately for each
length of $p$ and its terminal boundary state. After a fixed
long enough $p$, the arm continuations $v$ are determined by
a bounded suffix of $p$ in this finite overlap graph. That
is, their **set** is determined by the suffix because the
shift has finite memory. Use these suffixes for the states.
There are $O(k)$ possible lengths and all are at least
$k/(2c)$.

For $x_v=F_v(0)$ on finite words, replacing the first measure
after $p$ by the measure on allowed continuations uses
the exact Jacobian $|F_p'|^s$. On a fixed $j$ replace it by
$|F_p'(x_j)|^s$ at total $L^1$ cost $O(\rho)$ after summing.
Linearize $f\circ F_p$ there, with derivative of size
$\asymp\delta$ and second derivative $O(\delta)$. The kernel
error is $O(R\delta\rho^2)=O(H\rho)$. Thus after division by
$\delta\rho$ and translation the two inputs have the form
$$
       a\,\frac{v'-x_j}{\rho},
       \qquad \frac{g(y)-g(x_{k'})}{\delta\rho},
       \qquad a=(f\circ F_p)'(x_j)/\delta,
$$
where $v'$ is the infinite continuation value in the
$j$ cylinder. Normalize their measures by $\ell_j^s$ and
$\ell_{k'}^s$ respectively. These measures have bounded mass
and bounded support, and mass $O(|I|^s)$ on intervals, by
regularity, including in the finitely many continuation
states. They are independent of $p$ at fixed state, $j,k'$.
The remaining scalar is bounded by $C\ell_p^s\ell_j^s\ell_{k'}^s$.

By the [average in a slope](../2026-12-28-absolutely/smoothing.md#averaging-in-a-slope)
and its [zero-integral version](../2026-12-28-absolutely/smoothing.md#extensions-used-for-lower-estimates),
the resulting $L^1$ kernel norm at frequency $H$ has integral
$O(H^{1/2-11/20})$ on the bounded range of slopes and is
$O(H)$-Lipschitz. Partition that range into intervals of length
$H^{-2}$. The slope estimate gives mass $O(H^{-2})$ to each,
so summing in $p$ costs $O(H^{1/2-11/20}+H^{-1})$. The remaining
two sums of stop weights are bounded. Including the $O(k)$
lengths and the errors gives (15).

## Two nearby laws

Define the measure $\mathcal A_r$ by projecting (2) on the
event $A_{Tr}$ to $(t-h_0)/r$, and multiplying by
$r^{-2s}/B$. Thus it counts only the selected sites, keeping
the actual smooth height map. We have for some $\gamma>0$
$$
   \|\psi_R*\mathcal A_r\|_1+
   \sup_{\boldsymbol z}\|\psi_R*\mathcal G_{\boldsymbol z}\|_1
                                    \ll R^{-\gamma}.           \tag{16}
$$
To see this for $\mathcal G$, take a fixed small neighborhood of
each arm maximum where the linearizing coordinate is defined.
Using (9), each argument on the required bounded range is a
linearizing coordinate times a bounded scale factor with bounded
inverse. Indeed one may shift its phase by integer multiples of
its period so the physical interval is contained in that fixed
neighborhood, with factors in a fixed compact range. The
measure differs from the original arm measure by a bounded
smooth weight there after this change. For $\mathcal A_r$
the same procedure applies with scale $r$, using (9) first
and then undoing the linearization in the evaluation of the
deficit. In the scaled variable $u$ this last map has the
form $u+O(r)$ with uniformly bounded derivatives through order
two and derivative close to one. The weight from the inverse
Jacobian and (2) is bounded and uniformly Lipschitz on each
fixed box. These statements use finite arm neighborhoods only,
which can be taken to be cylinders around the maxima.

For (13) the remaining restrictions are by finitely many lines.
For $\mathcal A_r$ the comparisons are the smooth inequalities
of (3) in the scaled variables. Their gradients differ from
those of the linear forms by $O(r)$ uniformly on the box.
They have at least one partial derivative bounded away from
zero, since the finite nonzero comparison indices have
$L_j\ne1$. One can include fixed side cutoffs outside the
needed box. Replace the weight by its value on cylinders of
$\lfloor\epsilon k\rfloor$ initial digits and keep or discard
each product by a single decision. The error in mass and
therefore in the convolved $L^1$ norm is $O(2^{-s\epsilon k})$
by the interval bound in one variable. Now (15) applies to
each of at most $A^{2\epsilon k}$ terms. Choose $\epsilon$
small enough. This proves (16).

## From the selected sites back to variation

Let $\nu$ be the Stieltjes measure of $d$, and
$\mathcal V_r$ its restriction to $(t-Tr,t]$ pushed by
$x\mapsto(t-x)/r$ and multiplied by $r^{-2s}$. Thus
$r^{1-2s}d'(t-r\,\cdot)$ is its density. We show for some
$\gamma'>0$
$$
                 \|\psi_R*\mathcal V_r\|_1\ll R^{-\gamma'}.
                                                               \tag{17}
$$
First fix a large $K$, and consider $2\le R\le r^{-K}$.
For **any** fixed smooth compactly supported kernel $\psi$,
even of nonzero integral, in this range
$$
       \|\psi_R*(\mathcal V_r-\mathcal A_r)\|_1\ll r^{\xi'}
                                                               \tag{18}
$$
for some $\xi'>0$. We give the argument since ordinary site
counts in the presence of clusters need not have this error.

Use $n=\lfloor r^{-\epsilon}\rfloor$ as in (8). Multiply $\nu$
by $B(x)/B(t)$ before the projection. This costs $O(r^{\xi'})$
by Hölder continuity and the order estimate. Replace $B(x)\nu$
by [the periodic maxima measure $P_n^*$](../2026-12-28-ceiling/two.md)
with interval errors $O(e^{-cn})$. After scaling and convolution
the error is $O(r^{-2s}(1+R)e^{-cn})$ by integration by parts
on the scaled interval. Freeze the weights on these maxima at
$s$. The relative cost $O(n r^{2s})$ follows from the order
estimate and $\lambda(w)=O(n)$, and the total scaled mass is
bounded. What remains is the periodic law of maxima in the
window under $X_t$ at weight exponent $s$, multiplied by
$r^{-2s}/(Bn)$, using starting points.

Replace this by the corresponding law of the highest among
$n$ sites under $\omega$, with the same overall factor.
As in (8), dropping the boundary costs
$O((\log n)/n)$ after scaling. To include the kernel norm,
choose $D=\lceil C_K\log n\rceil$ sufficiently large. The
truncated highest value in the interior differs from the
true one by $O(2^{-D/2})$. A change of the threshold test
costs the sum of the single-site band masses as before,
and translating the kernel costs at most
$O((R/r)2^{-D/2})$ before scaling. Periodic marginal error
on the one remaining block is exponentially small in $D$.
With this choice all of these are acceptable.

Replace the law of the highest site by the expected counting
measure on **winning** sites in this block with $h_i>t-Tr$.
If the highest is in the interior, its earliest occurrence
is a winner unless an earlier equal site outside the block
can enter the comparison, which is impossible there.
Extra winners cost at most the pair bound in (8). A highest
site at the boundary costs $O(r^{2s})$ for its own mass and
one additional winner, with all further winners again
bounded by the pair count. This is a total variation argument
before convolution. After scaling the error is
$O(1/n+n r^{\xi_0})$, with fixed factors for the change
from $r$ to $Tr$. By stationarity the result is $\mathcal A_r$.
This proves (18).

For the larger frequencies use the
[global power modulus in $L^1$](../2026-12-28-ceiling/smoothing.md#4-densities-and-moduli)
for $\nu$. The same estimate with possibly smaller power holds
uniformly when restricting to an interval, since its density
is in $L^{p_0}$ for some $p_0>1$, bounding losses at the
endpoints by Hölder's inequality. Zero integral and scaling
therefore give $O(r^{-2s}(R/r)^{-\gamma_1})$, $\gamma_1>0$,
for the left side of (17). Choose $K>4s/\gamma_1$.
For $R>r^{-K}$ this is $O(R^{-\gamma_1/2})$.
Below that threshold use (16),(18) and
$r^{\xi'}\le R^{-\xi'/K}$. This proves (17).

## Strong convergence

For fixed smooth compactly supported $\phi$ of integral one,
the change to the linearized measure gives
$$
    \|\phi_R*(\mathcal A_r-\mathcal G_z)\|_1
                        \ll r^s+Rr .                          \tag{19}
$$
Use the strip argument following (11) on the full box of size
$T$ for the changed restrictions, and the $O(r)$ change of
the scaled output for translating the kernel.
The bounds (16),(17) applied to
$\psi=\phi-2\phi(2\,\cdot)$ give summable dyadic increments
in $L^1$, hence densities and uniform $L^1$ approximation by
$\phi_R$ with error $O(R^{-\gamma_2})$ for some $\gamma_2>0$.
The same increments have $L^\infty$ norm $O(R)$ by the uniform
mass bound, so the densities have uniformly bounded $L^{p_1}$
norm for some $p_1>1$ by interpolation. Take $R$ dyadic comparable
to $r^{-1/2}$ in (18),(19), increasing $K$ if needed. This
gives the $L^1$ statement in (14) with a power error, and
interpolation proves (14) for $1<p<p_1$ after decreasing the
power. Finally the same approximation and continuity after
smoothing show $L^p$ continuity in the independent phases of
(13), using zero mass on each boundary. This proves the claim.
