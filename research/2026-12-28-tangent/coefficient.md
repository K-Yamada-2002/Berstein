# A nonnegative integral for the common coefficient

The [identification of the limit](limit.md) does not require
a formula for $C$. We give one to specify the normalization,
including the factor of two due to the parity filter.
It uses a backward probability on the equality chart and
the one-sided equilibrium end laws at the single cap $q$.

Use the [decorated transfer operator](../../theory/verified/short-window-410.md#2-high-frequency-transfer-and-a-uniform-short-logarithmic-counting-window)
at $\delta$ with positive eigenfunction $H$ and eigenmeasure
$m$, normalized by $m(H)=1$. Let
$$
        \chi=\int\log|\mathscr T'|\,H\,dm>0,\qquad
        E=\sum_{(P_*,Q_*,i_0)}
                  \int_{I_{i_0}} |F_{P_*}'(x)|^\delta\,dm .
$$
Here $x$ is the local coordinate, $I_{i_0}$ the decorated
entry interval and the sum is over the [accepted entries](reduction.md#1-a-partition-counting-each-actual-pair-once)
including their decorations. Use any fixed survivor $z_j$
in local coordinates at each terminal state $j$. Starting
there and reading into the past, give an incoming path $Z$
from $i_1$ probability
$$
       |F_Z'(z_j)|^\delta H(i_1,F_Z(z_j))/H(j,z_j).
$$
Here $Z$ in a fractional map denotes the left output word.
These cylinder probabilities are consistent by the eigenfunction
equation. Use $\mathbf E_j$ for expectation in this law.

The reversed past digits on the two sides are infinite since
there are at most two consecutive outputs on one side. Let $p$
be the fractional value of the reversed left past. Attach
independent exterior tails $x,z$ with law $\kappa_q$ to the
left and right output strings respectively at their terminal
ends. This gives **two separate** bi-infinite digit strings
with a junction in each, one side of each string read towards
the past. Let $J_\infty$ require heights at most $q$ on the
last seven past positions and all exterior positions in both
strings. Use $L_j(x)$ for the terminal three-digit lookahead
test. With $\Psi=\Psi_j(p,x,z)$ and $\Gamma=\Gamma_j(p,x,z)$
from [(4)](reduction.md#2-exact-scaled-formula), we obtain
$$
 \begin{aligned}
 C={a_q q^{-2s} E\over 2 B(q)\chi}
   \sum_j H(j,z_j)\,\mathbf E_j
   \int & (1+p z_j)^{2\delta}
        \Gamma^{-2s}\, L_j(x)\,J_\infty\\
      &\quad\cdot|\Psi|^{-P}\Omega(1/|\Psi|,p)
                  \,d\kappa_q(x)\,d\kappa_q(z).                \tag{15}
 \end{aligned}
$$
The last factor is defined as zero at $\Psi=0$, consistent
with its vanishing on a neighborhood of zero since $\Omega$
has bounded scale support. Thus (15) involves no singular
integral. The coefficient is independent of the auxiliary
survivor choices and of the allowed smooth cutoff since it
equals the unique density coefficient in (1).

To verify (15), use the main term in
[the comparison proof](renewal.md). The residue for a specified
parity in (9) is
$$
       \frac{H(i_1,z_*)}{2\chi}
            \int_{I_{i_0}}|F_{P_*}'|^\delta\,dm ,
$$
because of the projection at the simple eigenvalue and the
derivative $2\chi$ of $1-\lambda(z)^2$ at $\delta$, where
$\lambda$ is the leading eigenvalue. Take $z_*=F_Z(z_j)$.
The factor $\ell_Z^\delta H(i_1,z_*)$ is exactly the
probability of that past suffix times
$(1+p_Z z_j)^{2\delta}H(j,z_j)$. Sum over entry choices
and both parities. As $l\to\infty$ in that proof, $p_Z$
tends to $p$ on every past, as the suffix lengths $6l$
increase. The local tests $J_l$ decrease to $J_\infty$
on the two separate strings because the tested lists grow
and their windows expand. The exterior arguments truncated
at $2l$ letters converge. Thus bounded convergence gives
the limiting functional with the last factor in (15)
replaced by
$$
           \int_0^\infty h^{P-1}\Omega(h,p)
                   \big(f(h\Psi)+f(-h\Psi)\big)\,dh.
$$
Indeed the $h^{2s}$ in (8) is multiplied by
$h^{-\delta}dh/h$. For tests $f$ supported in $(1/2,3/2)$
only one of the two signs can contribute. Substituting
$v=h|\Psi|$ gives the density $v^{P-1}$ times the expression
in (15) with $\Omega(v/|\Psi|,p)$. It is continuous on this
open interval by the same uniform bounds. Comparing with
the unique limit $C v^{P-1}$ there and evaluating at $v=1$
gives (15).
