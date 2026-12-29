# A lower bound at resolution better than the inverse trace

Keep [the weighted block experiment](local.md) and the notation
of [the two heights](codes.md). All convolutions here use real
heights. For $a>0$, put $\phi_a(x)=a^{-1}\phi(x/a)$, with
$\phi$ a fixed smooth nonnegative probability kernel supported
in $[-1,1]$. Define $\rho_T^r,\rho_T^m$ by using **only** pairs
satisfying (2), with the original positive weights, at the
actual numbers $r,m$ given by (1), respectively. For the count
of $r$ the seam assumptions are needed only to deduce spectral
membership.

**Claim.** For some $\sigma_0,\xi,c>0$,
$$
      \|(c p_0-\phi_l*\rho_T)_+\|_1\ll T^{-\xi},
           \qquad l=T^{-1-\sigma_0},                           \tag{12}
$$
for both choices of $\rho_T$. In particular this is a one-sided
estimate. We do not assert that the proportion passing (2)
is a constant at each height.

## Coupling at the middle

Fix the two stops $v,v'$. In (9) use
$$
      z_{v,v'}=F_{vJ(v')^*}(\alpha),\quad
      z'_{v,v'}=F_{v'Jv^*}(\alpha),\qquad \alpha=\sqrt2-1.
$$
The two stops are **not** required to agree. Differences in
either inner argument after those three parts affect (9)
by at most $O(h\eta^2)$, by multiplying derivative bounds.
Using $F_{(u')^*B^*}(0)$ in place of the first $\alpha$ and
$F_{u^* A^*}(0)$ for the second gives
$k+F_W(0)+F_{W^*}(0)=r$ exactly. By (1), $m$ is within
$O(T^{-2})$ of $r$. Thus either atom differs from (9)
by $O(h^{1+2\beta})$.

The advantage is that, given just the stops, the two arguments
in (9) are fixed **before** the outer words $u,u'$ are chosen.
We gain a factor $\eta$ over the individual cylinder scales
$h\eta$ with no restriction on the outer words.

## Smoothing with matrix classes

Choose $0<a<1/2$ sufficiently small. For a fixed Schwartz
kernel $\psi$ supported **in frequency** in a compact annulus
away from zero, there exist $c_1,\xi_1>0$ such that
$$
        \|\psi_{1/B}*\nu\|_1\ll p^3 h^{\xi_1}
        \qquad (h^{-a/2}\le B\le h^{-1-c_1}).                  \tag{13}
$$
Here $\nu$ places the weights of (9) at a **fixed** pair
$v,v'$, without their probabilities, and may restrict $[u],[u']$
to one specified pair of classes modulo any prime $p$.
The estimate is uniform in the two classes, the stops,
and the evaluation arguments in $[0,1]$. Without classes omit $p^3$. No uniform
congruence renewal theorem is needed.

Here are details of the adaptation of the
[band estimate (4)](../2026-12-29-zooms/stops.md#a-band-estimate).
Use the symbols $i,j,s,H,H',k,\rho,T,\lambda$ just in this
paragraph and the next two as there, so in particular $T=B\rho^2$
is a frequency and $H$ is now a word. Neither denotes the size
parameter or the cutoff width. Replace the earlier exponent $D$
by our $s$ in formulas for measures. The earlier cut
$u=v i s H$ uses a prefix $v$ unrelated to our fixed stop.
Use the two (possibly different) arguments of (9) on the two
arms. Every occurrence of $z$ in the proof on one arm uses
only that arm's argument. The renewal input on $[0,1]$ is
[the same one](../2026-12-28-slices/renewal.md#renewal-input).
Bounded multiplicity and the finite ball estimates use only
that an evaluation is inside its cylinder, so no assumption of
membership in $K$ is needed.

* Replace each derivative filter by the fixed smooth cutoff
  (6). In the notation of the earlier proof, if
  $\sigma(w,z)=-\log |F_w'(z)|$, the filter argument in the
  first arm is $L-\sigma(v i s H,0)$, $L=\log(1/h)$.
  Factor this as $L-\sigma(i s H,0)-\sigma(v,F_{i s H}(0))$.
  Replace the last term by $k+t_0=\sigma(v,F_i z_s)$ with
  $z_s=F_s(z)$ as there. The error is $O(\rho)$ since
  $L_s\asymp\rho$ and the derivative of the cocycle is
  uniformly bounded. Thus the Fourier separation leaves the
  phase depending on $H$ via $\sigma(i s H,0)$, and a factor
  of modulus one independent of $H$. The Fourier $L^1$ cost
  is fixed. On the second arm the cutoff is absorbed in the
  residual law $Q_j$ just as before.
* For the second-arm matrix condition, given $j$ simply keep
  the permitted $H'$ in $Q_j$. For the first arm, with
  $i,s$ fixed, **sum over** the possible classes of the
  residual $H$. For each such class the condition on $u$
  restricts the prefix $v$ to one class. In taking the
  nonnegative sum (5) of the earlier proof, we can drop that
  last condition. To bound the sum over residual classes one
  can pay their total number $|\mathrm{SL}_2(\mathbb F_p)|<p^3$.
  In particular the bound needed below and proved here is
  $O(p^3 h^{\xi_1})$ in (13) with restrictions. Without them
  take the factor to be 1. All finite ball estimates for the
  restricted residual measures follow by domination in total
  variation. The estimate does not differentiate any indicator
  of a matrix class.

For precision, the summands after the last removal are those
for which the scale average can be taken in $v$. Before paying
the factor $p^3$, their **sum for one residual class** is
bounded as at the end of that proof by a constant times
$$
 \rho+T\rho+T^{-1}
       +e^{-\xi' k} T^{2(q'+1)}
       +T^{1/2-s}(1+Bh)^s .
$$
Here $s$ is again the measure exponent and $\xi',q'$ are the
renewal constants. The only Fourier input on the two residual
measures is the Gaussian bound $O(T(1/T+\lambda)^s)$ for their
squared transforms integrated over a fixed multiple of $[-T,T]$.
The compactly supported time cutoff and its derivatives now
cost constants. With $B=e^{(2+b_0)k}$ first take $b_0>0$
sufficiently small that $b_0<1$ and $2b_0(q'+1)<\xi'$.
Then choose $c_1<b_0/2$ with
$c_1s<a b_0(s-1/2)/(4(2+b_0))$. This makes every term a positive
power saving, as claimed with the indicated class factor.

For $E_p$ sum the class bounds over at most $p^6$ class pairs.
For fixed stops the condition is indeed specified by these
classes. Restore the stops with their probabilities, whose sum
is one. Thus for the signed measure $\omega$, (13) costs at
most a further $O(h^{-10\tau})$ over the unrestricted bound.
Take $\tau$ sufficiently small to leave a power saving.

## Passage from the coarse test to the actual atoms

Return to the original symbols. Take $\beta>0$ small with
$2\beta<c_1$ and take
$$
          0<\sigma_0<\beta/(1+\beta).
$$
Thus $h^{1+2\beta}=o(l)$ by a power and
$l h^{-1-c_1}$ tends to infinity by a power.
Let $K$ here be a nonnegative Schwartz probability kernel
of compact Fourier support, for example the normalized squared
modulus of an inverse transform of a smooth bump. We claim
$$
          \|\phi_l*\omega-K_{h^a}*\omega\|_1
                                       \ll h^{\xi_2}            \tag{14}
$$
for some $\xi_2>0$. Below frequency $h^{-a/2}$ smooth with
a fixed rescaled low-frequency cutoff. The difference costs
$O((l+h^a)h^{-a/2})$ times $\|\omega\|_{\rm TV}=O(h^{-\tau})$
by the first moments and kernel derivative. Use the smooth
dyadic decomposition of the [band proof](../2026-12-29-zooms/stops.md#summation)
and (13) up to $h^{-1-c_1}$, convolving each term with the
difference of the two probability kernels. Above this there
is only the $\phi_l$ term, costing
$O_M((lB)^{-M} h^{-\tau})$ for each dyadic band at $B$
by rapid Fourier decay. These costs are summable with the
required power saving if $\tau$ is sufficiently small.

By (11) at scale $h^a$ and the $L^1$ translation modulus of
$p_0$, $K_{h^a}*\omega$ dominates $c_H p_0$ up to a positive
part with integral $O(h^{1-C_1\tau-a}+h^{a\gamma})$, where
$\gamma>0$ is the modulus exponent. The indicator of (2)
dominates the signed weight defining $\omega$ minus the sum
of the bad indicators for larger primes. Their original mass
is $O(h^{\tau(2s-1)/2})$ by (7). Use the nonnegative kernel
$\phi_l$ and (14). Finally moving the **positive** good atoms
from (9) to the actual positions costs $O(h^{1+2\beta}/l)$ in
$L^1$, since their total mass is bounded. This proves (12).
