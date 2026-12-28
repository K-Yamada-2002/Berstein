# Fixing the upper ceiling and stopping on the equality graph

Use $q,s,\delta,P$ as in the [statement](README.md).
Let $\nu$ be the Stieltjes measure of $d$, $b=q+4r$ and
$s_b=d(b)$. Use the equilibrium probability $\omega_b$ on
$X_b$ and its one-site law $\rho_b$ from the
[comparison theorem](../2026-12-28-ceiling/README.md).
We will work in scaled coordinates $S_r(t)=(t-q)/r$.
Set
$$
    M_r=r^{-P}(S_r)_*\nu,\qquad
    N_r=\frac{r^{-P}}{B(b)}(S_r)_*\rho_b ,
$$
where $B$ is the mean log derivative there. Restrict $\nu$
to $[4,5]$ if necessary. For some $c>0$,
$$
    \|(M_r-N_r)|_{[-3,3]}\|_{\rm TV}\ll r^c,\qquad
    M_r([-3,3])+N_r([-3,3])\ll1 .                               \tag{3}
$$
Indeed the error in the whole window $(q-4r,q+4r]$, after
normalization, is $O(r^{2s_b-P}\log(1/r))$ with $2s_b-P\ge\delta$.
Use the [sharp powers](../../theory/verified/sharp-pressure-410.md)
for its mass. In all local estimates positive power exponents
may decrease. Heights in this window have center digit 3,
and all digits in $X_b$ are ternary since a 4 would force
height at least 4.4. The end laws used below are ternary too,
by their minimum tests on the alphabet of four digits.

## 1. A partition counting each actual pair once

Use all accepted entries of the
[exact paired graph](../../theory/verified/sharp-pressure-410.md#1-independent-exact-reconstruction-of-the-41-witness-fiber).
Stop first when both arms have at least 14 letters in that
graph and then advance to the next state reading left (use
the state itself if it already reads left). Keep the full
entry paths, decorated by each allowed next left triple.
Continue on the [primitive graph](../../theory/verified/short-window-410.md#1-expand-the-synchronous-equality-chart)
$\mathcal B$ reading one left digit per edge and the ensuing
right-only outputs up to the next state reading left.
The terminal state includes three digits of future left
lookahead. Write $(U,V)$ for the two emitted words including
the entry. Use $p_U=F_{U^{\rm rev}}(0)$ and
$\ell_U=Q_U^{-2}$. The denominators on the two sides have
ratio between $1/12$ and $12$.

Take a smooth nondecreasing $\theta$ equal to zero up to
1 and to one from 2 onwards. Choose a large fixed $K$.
For nonempty $U$ put
$$
 \begin{aligned}
  \Omega(h,p)&=\theta(h/(Kp^2))-\theta(h/K),\\
  \omega_r(U)&=\Omega(\ell_U/r,p_U)
     =\theta(\ell_{U^-}/(Kr))-\theta(\ell_U/(Kr)),
 \end{aligned}
$$
where $U^-$ deletes the last digit. The identity uses
$p_U=Q_{U^-}/Q_U$. For nonzero weight we have
$Kr/16\le\ell_U\le2Kr$. In a summand require the actual arms
to begin with $U,V$, and the **next three left digits** to
agree with the terminal decoration. Denote this last test by
$L_j(x)$ for the residual left argument $x$ and terminal
state $j$.

For every sequence in $X_b$ with $|h_0-q|\le3r$ these summands
have weights adding to **one**. Here are both parts of the
justification.

* The exact proximity theorem places the two arms within
  $C r$ of a common accepted pair. On that exact path take
  successive left steps until the scale first falls to
  $Kr$ or below. All needed prefixes through that step,
  their right partners and their three extra left digits
  have scales at least $c_0 K r$ for a fixed $c_0>0$.
  The one-step cost on these digits is at most a factor 16.
  The ternary one-digit hulls are separated and the absolute
  derivative of a prefix is at least one fourth of its scale.
  Thus a first difference in one of the indicated prefixes
  would separate the actual and exact arms by at least
  $c_1 Kr$. Take $K$ large enough to exclude it.
* At a prescribed left length there cannot be a second
  matching path. Indeed the paired rule chooses the active
  stream, and the next digit on that stream determines the
  edge. The initial stopping rule is deterministic as well.
  The length and the requirement to reach the next state
  reading left specify the stop, and the actual left stream
  specifies each decoration, including the terminal one.
  Thus inclusion of all entries gives no extra multiplicity.
  The weights on the exact path telescope from 1 to 0 for
  small $r$, with no positive weights after the stop.

For each fixed band $\ell_U\asymp r$ the total number of such
paths, with no actual tails specified, is $O(r^{-\delta})$.
This follows by the Gibbs cylinder estimate or the
[bounded multiplicity count](../2026-12-28-scales/prefixes.md#choosing-the-families).
All pairs extend to exact equality and the matched prefix
scales are comparable. In particular each of $U,V$ has
length between $c\log(1/r)$ and $C\log(1/r)$.

## 2. Exact scaled formula

For a path ending in $j$ use a representative
$T_j^{-1}=\left(\begin{smallmatrix}a&b'\\c&d'\end{smallmatrix}\right)$
of determinant magnitude 100 for the inverse of
$T_j=F_V^{-1}\circ(11/10-\cdot)\circ F_U$. The finite chart
uses this normalization. For residual arguments $x,z\in[0,1]$
define
$$
 \begin{aligned}
 \Gamma_j(p,x,z)&=(1+px)\,|p(az+b')+cz+d'|/10,\\
 \Psi_j(p,x,z)&=\frac{x(cz+d')-az-b'}
                  {(1+px)(p(az+b')+cz+d')}.
 \end{aligned}
$$
At $p=p_U$,
$$
  \Gamma_j=(1+p_U x)(Q_V/Q_U)(1+p_V z),\qquad
  Z_r:=\frac{3+F_U(x)+F_V(z)-q}{r}
             =(-1)^{|U|} h\,\Psi_j(p_U,x,z),\quad h=\ell_U/r.
                                                               \tag{4}
$$
Indeed $M_U T_j^{-1}$ equals, up to sign,
$\left(\begin{smallmatrix}-10&11\\0&10\end{smallmatrix}\right)M_V$
for these representatives, by the determinant normalization
and the projective identity. Take the bottom row for $\Gamma$,
then subtract the two fractions for $\Psi$. The identity holds
through poles of the inverse since the cleared denominator
is separated from zero. Thus both functions are uniformly
bounded and Lipschitz near the relevant triples, and $\Gamma$
is bounded below. In particular
$|F_U'(x) F_V'(z)|=\ell_U^2/\Gamma_j^2$.

For any bounded Borel $f$ supported on $[-3,3]$, apply
[the exact two-arm formula (10)](../2026-12-28-ceiling/arms.md)
to each path with $O=U^{\rm rev}3V$. With $\kappa_b$ the
open end law and $a_b$ its mass normalization we get
$$
 \begin{aligned}
 N_r(f)=\frac{a_b}{B(b)}r^{2s_b-P}
 \sum_{\rm paths} \Omega(h,p_U) h^{2s_b}
 \int & f(Z_r)\,(q+rZ_r)^{-2s_b}
          \Gamma_j(p_U,x,z)^{-2s_b}\\
       &\cdot L_j(x) 1_{\rm safe}
                  \,d\kappa_b(x)d\kappa_b(z).                  \tag{5}
 \end{aligned}
$$
Here safety tests **every noncentral site** against $b$ with
the indicated infinite exteriors. The center is automatic
on the support of $f$. Each summand including the prefactor
is $O(r^\delta\|f\|_\infty)$, with $O(r^{-\delta})$ paths.
The normalized output $Z_r$ is bounded for all these paths
and all $x,z$, since some continuations give exact equality
and $\ell_U,\ell_V\asymp r$. Its two summands in $x,z$ are
uniformly $C^2$ up to translation, with absolute first
derivatives bounded away from zero.
