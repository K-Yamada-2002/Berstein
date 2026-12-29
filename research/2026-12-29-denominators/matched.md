# The same coefficient in a growing rational window

Take $q=4.1$ or $4.3$, $s=d(q)$, $\delta$ the dimension of the
full marked fiber at $q$, and put $P=2s-\delta$, $\gamma=P-1>0$.
Use $C_q$ for the common positive coefficient of
$d'(q+R v)/R^\gamma$ in the integral limit at
[4.1](../2026-12-28-tangent/README.md) or
[4.3](../2026-12-28-rational-variation/tangent.md).
Use $W$ as in [(15)](variation.md) and $A$ for the
[finite-order profile](../2026-12-29-survivors/law.md).
For some $\alpha,\beta>0$, either sign $\varepsilon$ and
$1\le X=N^2 R\le R^{-\beta}$, $R\downarrow0$, we obtain
$$
 \begin{aligned}
 N^{4(1-s)} |S_N(q+\varepsilon R)|
     &= R^\gamma\big(W(q) C_q+O(X^{-\alpha})\big),\\
 A(\varepsilon X)&=X^\gamma
                    \big(W(q) C_q+O(X^{-\alpha})\big)
                         \qquad(X\to\infty).                  \tag{20}
 \end{aligned}
$$
The last line holds on the whole real tail with no parameter
$R$. In the first line $s$ can be replaced in the left hand
side by $d(q+\varepsilon R)$, using its Hölder bound.
The constant in (20) is the same on both sides. A mean
estimate like (15) alone would not give this conclusion.

## 1. Partition and density along each line

We prove the first line for $X$ larger than a sufficiently
large **fixed** constant. The bounded range follows from
the [compact profile](../2026-12-29-survivors/law.md).
Use the smooth telescoping partition
$\Omega(h,p)=\theta(h/(Kp^2))-\theta(h/K)$ of the
[paired path proof](../2026-12-28-tangent/reduction.md#1-a-partition-counting-each-actual-pair-once)
with $h=\ell_U/R$, $p=\rho_U$, and the corresponding
[4.3 conventions](../2026-12-28-rational-variation/tangent.md#2-stopping-transfer-of-weights-and-safety).
Write $U,V$ for the two emitted strings including entry,
$j$ for the terminal state, $p'=\rho_V$,
$L=\ell_V/\ell_U$, $\sigma=(-1)^{|U|}$ and $L_j(x)$
for the left lookahead test at $j$. Set
$$
             t=3+F_U(x)+F_V(z)=q+\varepsilon R .
$$
The [finite localization](../2026-12-29-rational-holes/tube.md)
places every survivor within $O(R)$ of a common exact pair.
Thus with $K$ sufficiently large, all prefixes needed by
the smooth partition, including the final left lookahead,
are forced up to the first $\ell_U\le KR$. Indeed the exact
points are an interior distance $\gg KR$ from the ends of
all these cylinders, by comparable scales and bounded digits.
At each length the path for a pair is unique by the two
streams and actual lookahead. The weights telescope to 1.
The band is fixed and compact in $h>0$ and the number of
paths in any fixed enlargement is $O(R^{-\delta})$.

For the formulas below take
$\Psi=\Psi_j(p,p',x,z)$ from
[(26)](../2026-12-29-survivors/growth.md#1-counting-paths-in-a-narrow-band).
Then
$$
   \varepsilon=\sigma h\Psi,\qquad
   \Gamma=(1+p x)(1+p' z)/\sqrt L,\qquad
   |F_U'(x) F_V'(z)|=R^2 h^2\Gamma^{-2}.                       \tag{21}
$$
Here $L$ is a smooth positive function of $j,p,p'$
by [(3)](../2026-12-29-survivors/law.md#2-scaled-intervals-on-a-single-arm).
These are the same $\Psi,\Gamma$ as in the tangent proof,
by the fractional-linear identity there. In particular the
absolute values of both partial derivatives of $\Psi$ are
bounded above and bounded away from zero on the unit square,
also for limits of admissible pasts.

Write $\mathcal D_\varepsilon(f)$ for integration of
$f(x,z)$ on $[0,1]^2$ with the single density constraint
$\varepsilon=\sigma h\Psi$. Precisely, integrate in $x$
where a solution $z$ exists, substituting it and dividing
by $|h\partial_z\Psi|$. Alternatively interchange the roles
of $x,z$. Thus the ordinary length of the projection onto
the **first root** along $t$ in (21), with test $f$, is
$R\,\mathcal D_\varepsilon(h^2\Gamma^{-2} f)$, by change
of variable. Both projections of the integration measure
of $\mathcal D_\varepsilon$ have bounded densities.

## 2. Attachment tests at a finite denominator

At a fixed path the tested positions on each arm are the
digits up to and including the first crossing of $N$ by its
full continuant, by the cut identity of [one root](root.md).
We ignore rational endpoints, a null set for the line.
All prefix digits are tested since $X$ is large. The test
for a position after an extra word $v$ outside $U$ uses
exactly the threshold
$$
               D_p(v)\le\sqrt{X h},
        \qquad D_p(v)=Q_v(1+p x_v),                            \tag{22}
$$
and for $V$ it uses $D_{p'}(v)\le\sqrt{X h L}$.
If all post-prefix tests pass then a fixed arbitrary number
of initial suffix digits are ternary, by taking $X$ sufficiently
large. The tested digits are at most 4, and each tested digit
with tested successor is ternary as in [the exit proof](exits.md).
This reasoning needs only the prefix digits, already ternary.

Consequently all prefix sites except the last $h_0$ on each
arm pass automatically, with $h_0=7$ at 4.1 and 8 at 4.3.
Use the [radius-seven guards](../2026-12-28-tangent/guards.md)
and the [radius-eight and entrance guards](../2026-12-28-rational-variation/fiber.md#1-exact-guards).
The prefix of each path extends to an exact pair, so all
required windows and inner tests are preserved. Where the
guards use ternary exterior bounds, a fixed number of ternary
digits into the two suffixes suffices, by uniform contraction
and the strictly positive margin over the finite list.
This also justifies omission of the same sites if one starts
from the two remaining lists of tests instead.

For $R$ small take the last $l=\lfloor c_0\log(1/R)\rfloor$
edges of the synchronous left path, $c_0>0$ small. They emit
at least $l/3-O(1)$ digits on each side. Continue this suffix
by **any** admissible infinite path into the past at its
initial state. Denote its two reverse pasts seen from $j$
by $\pi,\pi'$ with fractions $\bar p,\bar p'$. Then
$|p-\bar p|+|p'-\bar p'|\ll R^{c_1}$ for some $c_1>0$.
The inward fractions at the cuts and at the last $h_0$
sites of each prefix differ from these past values at
the corresponding cuts by $O(R^{c_1})$, even when using the
whole actual opposite arm across the central 3.

We replace the two lists of tests by
$$
       E_{\sqrt{X h}}(\pi,x)\ E_{\sqrt{X h L}}(\pi',z)           \tag{23}
$$
at ceiling $q$, using the last $h_0$ sites and the
[one-arm notation](exits.md). Here and below also use the
new past values in $L,\Omega,\Gamma,\Psi$. For precision
about the errors, each arm on a fixed compact band has
only $O(X^{C_2})$ possible tested prefixes. In fact before
a violation or a stop the digits are at most 4 and the
length is $O(\log(2X))$. One can use all words of digits
at most 4 of these lengths in advance and reject a required
digit above 4. The same argument applies to either list
before comparison. With the digits through a site fixed,
the height with the replacement past is a constant plus the
following fraction. On the corresponding cylinder its
derivative in the original suffix argument has absolute
value at least 1. For the last $h_0$ sites the lower
bound is a positive constant. Thus a perturbation of the
past or ceiling by $e$ can change the line integral only
by $O(X^{C_2}e)$, increasing $C_2$ if needed. This bounds
the change from the actual heights even though their inward
terms may depend on the other arm.

For the remaining perturbations the thresholds in (22)
have the form $h=D_p(v)^2/X$ or $h=D_{p'}(v)^2/(XL)$.
Their number and Lipschitz constants in the past fractions
are polynomially bounded in $X$. Away from switches the
accepted suffix arguments on each arm are unions of intervals
with polynomially many endpoints. This follows also by
testing each possible stopping word separately. The lookahead
is a single cylinder. Under perturbations of $h,p,p'$ by
$e$ the solution in $z$ at fixed $x$ moves by $O(e)$
where it exists, the boundary of existence costs $O(e)$
in $x$, and the density varies smoothly. Crossing an endpoint
of either interval list therefore costs $O(e)$ per endpoint,
by the bounded projection densities. This proves a Lipschitz
bound $O(X^{C_2})$ for the line functional with fixed
pasts between threshold switches and the corresponding
perturbation bound after the above height replacement.

## 3. Integrate the path scale first

Use the backward law, terminal point $z_j$, eigenfunction $H$,
entry factor $E$ and mean roof $\chi$ of
[the coefficient formula](../2026-12-28-tangent/coefficient.md),
with its [4.3 version](../2026-12-28-rational-variation/tangent.md#3-comparison-and-limit).
For a function $f_j$ of the backward path define
$$
       \mathcal R(f)=\frac{E}{2\chi}
             \sum_j H(j,z_j)
             \mathbf E_j[(1+p z_j)^{2\delta} f_j] .
$$
From now on $p,p'$ refer to the two infinite pasts in this
expectation. This is the residue for **one** parity.
We obtain, with $h_*=1/|\Psi|$ and zero integrand wherever
the cutoff at $h_*$ vanishes (also at $\Psi=0$),
$$
 \begin{aligned}
 R^{\delta-1}|S_N(q+\varepsilon R)|
    =\mathcal R\left(\int_{[0,1]^2}
        \Omega(h_*,p) h_*^{2-\delta}\Gamma^{-2}L_j(x)
        E_{\sqrt{X h_*}}(\pi,x)
        E_{\sqrt{X h_*L}}(\pi',z)\,dx\,dz\right)
      +O(X^{C_3} R^{c_3}) .                                   \tag{24}
 \end{aligned}
$$
We detail the two operations leading to this formula.

* First apply [path renewal with parity](../2026-12-28-tangent/renewal.md#2-the-residue-with-parity-prescribed)
  in the form of the
  [sharp-cutoff argument](../2026-12-29-survivors/law.md#3-uniform-renewal-with-sharp-cutoffs)
  with scale $R$ and a fixed band. For the suffix $Z$ of $l$
  edges use the replacement
  $\widetilde h=(\ell_Z/R)|F_{P_*v}'(F_Z(z_j))|$ where
  $P_*$ is the left entry and $v$ the middle path.
  Both the $h$ and past errors are $O(R^{c_1})$, decreasing
  $c_1$ if needed. The time $\log(\ell_Z/R)$ is at least
  $0.9\log(1/R)$ for small $c_0$. Exclude strips of width
  $X^{C_2}R^\tau$ about the threshold values for the
  replacement pasts, with $\tau>0$ small compared to $c_1$
  and the renewal error exponent. Their total normalized
  cost for each suffix and entry is
  $O(\ell_Z^\delta X^{C_3}R^{c_3})$, by majorizing with
  cutoffs of slope $O(R^{-\tau})$ and summing the polynomial
  number of strips. This covers exact threshold coincidences
  too. Use the same cutoffs in the line functional, whose
  other Lipschitz costs were bounded in Section 2.
  The total bound follows since $\sum_Z\ell_Z^\delta=O(1)$.
  This gives the integral of
  $\Omega(h,p)\mathcal D_\varepsilon(h^2\Gamma^{-2}L_j
  E_{\sqrt{Xh}} E_{\sqrt{XhL}})$ against $h^{-\delta}dh/h$
  for each parity. The estimates hold for every infinite
  extension of each fixed backward suffix. Average over
  those extensions using the backward law. The residue
  identity of the coefficient formula converts the suffix
  factors $\ell_Z^\delta H(i_1,F_Z(z_j))$ to the suffix
  probability times $H(j,z_j)(1+\rho_Z z_j)^{2\delta}$.
  Replacing $\rho_Z$ there by $p$ costs $O(R^{c_1})$.
  This yields exactly $\mathcal R$ for each parity. For
  all these arguments take $X\le R^{-\beta}$ with $\beta$
  small enough that the strip widths tend to zero.
* At each $x$ substitute $h=1/|\Psi(x,z)|$ in the integral
  of the line constraint, on the region of matching sign.
  The derivative in $z$ is nonzero and on the support band
  $|\Psi|$ is bounded away from zero. Hence $dh/h$
  in absolute value is $h|\partial_z\Psi|\,dz$, canceling
  the denominator of the line functional. Exactly one
  parity contributes for each $x,z$, whichever the sign
  of $\varepsilon$. This proves (24) with no extra factor
  of two. The substitution is valid for the bounded Borel
  indicator factors, since on each sign region the change
  of variable is one-to-one.

## 4. Evaluate the exits

Multiply (24) by $X^{2(1-s)}$. The left side becomes
$N^{4(1-s)}|S_N|/R^\gamma$. Apply (7) to both factors.
Here the two thresholds depend on the two arguments.
The following justification retains a power error.
Partition the unit square into $O(X^{2\nu})$ squares of
side at most $X^{-\nu}$ and comparable size. Keep those
meeting the support of the smooth factor, where $h_*$
is in a fixed enlarged band and has bounded derivatives.
Intersect with the left lookahead cylinder as well.
On each rectangle bound the two thresholds by their separate
extrema, using monotonicity of each exit indicator. Their
relative changes are $O(X^{-\nu})$. Replace the smooth
nonnegative factor by its upper and lower values, differing
by $O(X^{-\nu})$. Apply (7) to each resulting product
on a rectangle. The sum of the errors is $O(X^{2\nu-c/2})$
since both thresholds are comparable to $\sqrt X$.
In the main terms each power of a threshold, after
normalization, varies by $O(X^{-\nu})$ on this rectangle.
These errors sum against probability measures, so are
$O(X^{-\nu})$ overall. Choose $\nu$ small. This proof
is uniform in the past, including when a rectangle boundary
is an endpoint of a test.

The two factors added inside the integral are thus
$$
       D(q)^2 h_*^{2(s-1)} L^{s-1}
                ((1+p x)(1+p'z))^{2(1-s)}
                J(\pi,x)J(\pi',z)
$$
with $d\kappa_q(x)d\kappa_q(z)$ replacing $dx\,dz$.
By (21) the $L$ and inward factors combine to
$\Gamma^{2(1-s)}$. The normalized main term becomes
$$
       D(q)^2\mathcal R\left(\int
          \Omega(h_*,p) h_*^P\,\Gamma^{-2s} L_j(x)
            J(\pi,x)J(\pi',z)\,d\kappa_q(x)d\kappa_q(z)\right).
$$
The joint test here is precisely $J_\infty$ of the
[coefficient formula](../2026-12-28-tangent/coefficient.md).
By that formula the same expression with $D(q)^2$ replaced
by $a_q q^{-2s}/B(q)$ is $C_q$. This gives $W(q) C_q$.
The remaining error is $O(X^{-\alpha}+X^{C_4}R^{c_3})$.
Reduce $\beta>0$ so the second term is absorbed.
This proves the first assertion of (20). Finally with $X$
fixed use $R=X/N^2$, then let $N$ tend to infinity in the
[compact limit](../2026-12-29-survivors/law.md).
The exact power of $X$ left in $A$ is $2s-1-\delta=\gamma$.
This proves the second assertion.

Even a positive normalized leading term throughout this range
does not give survival at **all** orders for a fixed $R>0$.
