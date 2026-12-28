# The same leading contribution at two scales and both orientations

Let $r/2\le r'\le 2r$ and let $f$ be Lipschitz supported
on $[-3,3]$. Write $f^\vee(t)=f(-t)$. We prove
$$
   |M_r(f)-M_{r'}(f)|+|M_r(f)-M_r(f^\vee)|
                           \ll r^c\|f\|_{\rm Lip}               \tag{7}
$$
for some $c>0$. Take $l$ as in
[the local tests](guards.md#2-local-tests-for-varying-prefix-lengths).
The smooth stopping function and the comparison by a common
residue follow the plan in [the earlier renewal proposal](https://github.com/K-Yamada-2002/Berstein/blob/c44a2df4b09d279c50dedd4b72c3fb8ed66b6523/research/2026-12-25-revisable/profile/renew.md).

## 1. Separate a suffix of the path

Split $U=P_*vZ$ where $P_*$ is the fixed left word of an
accepted decorated entry, and $Z$ denotes the last $6l$
edges of the path or their left word. These lengths fit
after the entry for small $r$ by the scale lower bound.
At least $3l-1$ right digits are emitted in these last
steps since the original paired graph has at most two
successive outputs on either side. Hence $J_l$ is fixed
by the suffix path and the two residual words. Let
$i_0$ be the decorated state after entry, $i_1$ the state
at the start of $Z$ and $j$ its end state. Choose any
surviving continuation at $j$ and let $z_*$ be its left
fraction after prefixing $Z$. This is a survivor at $i_1$.

The following bounds hold as in the [short-window proof](../../theory/verified/short-window-410.md):
$$
       |p_U-p_Z|\le\ell_Z,\qquad
       \left|\log\frac{\ell_U}{\ell_Z |F_{P_*v}'(z_*)|}\right|
                         \le 2\ell_Z .
$$
Here $p_Z=F_{Z^{\rm rev}}(0)$ and $\ell_Z\le2^{1-6l}$.
For the first estimate reverse the words. For the second
the exact identity uses $F_Z(0)$ in place of $z_*$ and
the log derivative has derivative bounded in absolute value
by 2. The sum of $\ell_Z^\delta$ over all suffix paths is
bounded by a constant via the pressure-zero Gibbs bound on
the primitive decorated graph. In particular paths are
counted with the full lookahead states.

Use [the exact formula (4)](reduction.md#2-exact-scaled-formula).
After the replacements in the local tests, fix the entry,
suffix, both residual words (whose fractional values are
denoted by $x,z$), and parity of $|U|$. Let
$\sigma=(-1)^{|U|}$. Up to the common factor
$a_q q^{-2s}/B(q)$, the two residual probabilities and the
two fixed indicators $J_l,L_j$, the summand in (5) can be
replaced by
$$
 r^\delta\, g_\sigma\!\left(e^L|F_{P_*v}'(z_*)|\right),\qquad
 L=\log(\ell_Z/r),
$$
where
$$
 g_\sigma(h)=\Omega(h,p_Z)h^{2s}\Gamma_j(p_Z,x,z)^{-2s}
                 f\big(\sigma h\Psi_j(p_Z,x,z)\big).            \tag{8}
$$
The $g_\sigma$ have a common compact support band inside
$(0,\infty)$ and Lipschitz norm at most $C\|f\|_{\rm Lip}$.
The replacement costs $O(2^{-6l}\|f\|_{\rm Lip})$ in total.
For this estimate include paths on which either the original
or replacement cutoff is nonzero. The ratio and reversal
bounds put all of them in a fixed enlarged band $\ell_U\asymp r$
with $O(r^{-\delta})$ paths. Every suffix extends backwards
to the given entry by the primitive graph, so the uniform
bounds for $\Gamma,\Psi$ near $p_U$ also apply at $p_Z$.
There is no sharp boundary error since $\Omega$ is smooth.
One can now sum the replacement over **all** middle paths
with the prescribed parity between $i_0,i_1$.

## 2. The residue with parity prescribed

For any Lipschitz $g$ on this same support band, either
parity of $|v|$, and all the preceding data,
$$
 e^{-\delta L}\sum_{v:i_0\to i_1}
        g\!\left(e^L|F_{P_*v}'(z_*)|\right)
   =C(P_*,i_0,i_1,z_*)\int_0^\infty g(h)h^{-\delta}\frac{dh}{h}
             +O(e^{-c_0 L}\|g\|_{\rm Lip}).                    \tag{9}
$$
The constant is independent of $L$ and the parity. Here are
the details of this version of the count to make the equality
of coefficients explicit.

Use the [logarithmic path transform and strip proof](../../theory/verified/short-window-410.md#2-high-frequency-transfer-and-a-uniform-short-logarithmic-counting-window)
on the same map and roof. At complex parameter $z$ the
transform of the path counting measure on the numbers
$t_v=-\log|F_{P_*v}'(z_*)|$ is
$$
        \big(\mathcal L_z^e (1-\mathcal L_z^2)^{-1}
                  f_{P_*,z}\big)(i_1,z_*),\qquad e=0,1 ,
$$
using the decorated coordinate convention there.
It has polynomial growth off the single simple pole at
$\delta$ on a fixed two-sided strip, uniformly on the
terminal survivors. The eigenprojection at the pole has
image in the eigenspace for eigenvalue **one**. Consequently
$\mathcal L_\delta^e$ acts as the identity there for both
parities. The same residue occurs in both transforms.
No aperiodicity of the original two-stream graph is required.

For smooth $g$ use the test $g(e^{L-t})$ in the Laplace
inversion and subtract the residue by shifting the contour
a fixed distance to the left. Its main term after the
normalization is as in (9), by $h=e^{L-t}$. Integrating by
parts in $t-L$ more times than the polynomial growth degree
plus two bounds the remainder by $C e^{-c_1 L}\|g\|_{C^j}$
for some fixed integer $j$. For Lipschitz $g$ smooth on
scale $e^{-c_1 L/(2j+2)}$, with support in a fixed slightly
larger band. The normalized mass of that band is uniformly
bounded by the same calculation with a smooth majorant.
The smoothing error in the sum and the integral is therefore
bounded by the smoothing scale times $C\|g\|_{\rm Lip}$.
This proves (9).

## 3. Comparison

Both $\log(\ell_Z/r)$ and $\log(\ell_Z/r')$ are at least
$0.9\log(1/r)$ for small $r$, since $\ell_Z\ge16^{-6l}$.
Multiply (9) by $\ell_Z^\delta$ to recover the normalization
in (8). Sum the errors over suffix paths by their bounded
$\delta$-weight sum, over the two residual laws of mass one,
and over finitely many entries and signs. The main terms
agree between the two scales. Replacing $f$ by $f^\vee$
interchanges the two parity contributions without changing
their sum. All earlier errors are also
$O(r^c\|f\|_{\rm Lip})$. The fixed-ceiling comparison (3)
then proves (7).
