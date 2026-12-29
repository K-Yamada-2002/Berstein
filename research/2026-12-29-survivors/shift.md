# The cusp and the displacement of the finite maximum

Use $A_N,A,r,\delta$ from [the uniform limit](law.md),
$B_N,\nu_N,\omega_N$ from [the endpoint comparison](endpoints.md),
and $\rho_N,\rho$ from [the denominator count](pairs.md).
In particular $\rho$ is nonzero with bounded density, supported
on $[a,1]$, $a>0$, and has a unique median $z_*$. Set
$$
 \begin{aligned}
    2b&=\rho([0,1]),\qquad
    \Omega(z)=\frac{2}{q^3 z^4},\\
    J(v)&=b v-\int (v-\Omega(z))_+\,d\rho(z),\\
    v_*&=\Omega(z_*)>\frac{2}{q^3}.
 \end{aligned}                                                \tag{20}
$$

## A strict maximum of the limit

For some $u_0>0$ the following estimates hold uniformly
for $|u|\le u_0$. Use $b_N=B_N'(0)$, which exists for large
$N$ as shown in the endpoint comparison. Integrating (12)
and using (11), (13) gives
$$
 A_N(u)-A_N(0)
    = b_N u-\int (u-s)_+\,d\nu_N(s)
                    +O\big(|u|(|u|+r)^\delta\big).             \tag{21}
$$
Indeed $\nu_N$ is on the positive side of 0, and the error
integral over the segment between 0 and $u$ is bounded by
$|u|$ times the variation on that segment. The integral against
$\nu_N$ equals $\rho_N([0,1])u_++O(r)$.

For small $d>0$ compare (21) at $u=d,-d$. By evenness of
the limit and (1), $A_N(d)-A_N(-d)=O(r^{c_0})$ for some
$c_0>0$. Hence
$$
      |2b_N-\rho_N([0,1])|\ll
                     (r^{c_0}+r)/d+(d+r)^\delta.
$$
Take $d=r^\alpha$ with $0<\alpha<\min(c_0,1)$ and use (18).
Thus for some $c>0$,
$$
       b_N=b+O(r^c),\qquad
       A(u)=A(0)-b|u|+O(|u|^{1+\delta}).                       \tag{22}
$$
In particular the maximum of the limit at 0 is strict locally.
The cusp is downward and $b>0$. In contrast, $A_N'(0)$ exists
for all large $N$ and is $b+O(r^c)$, **positive**. In fact
only finitely many boundaries are involved at each $N$.
Those that can bound the surviving intervals for $u$ close
to 0 are distinct at $u=0$ by the endpoint argument and
remain in order locally. The interval endpoints vary smoothly
there. Equation (11) then gives $|A_N'(0)-b_N|\ll r$.

## A second scale

On any fixed bounded $v$ interval, with some $c>0$,
$$
           \frac{A_N(rv)-A_N(0)}r=J(v)+O(r^c).                 \tag{23}
$$
To see this, the location in $\nu_N$ belonging to relative
denominator $z=m/N$ is $r\Omega(z)+O(r^3)$ by (15), uniformly
on the active band. Insert this into (21), divide by $r$
and use (18) with the uniformly bounded Lipschitz tests
$(v-\Omega(z))_+$ on the band. The normalized error in (21)
is $O(r^\delta)$ here.

The function $J$ has derivative
$b-\rho\{z:\Omega(z)<v\}$ since $\rho$ has no atoms.
It has a unique maximum at $v_*$, with $J(v_*)>0$.
In a neighborhood of $v_*$ we have
$$
              J(v_*)-J(v)\asymp |v-v_*|^2
$$
by both density bounds near the median and the nonvanishing
derivative of $\Omega$. Neither the size $b$ nor the location
$v_*$ is being estimated numerically by this argument.

Choose $u_0>0$ sufficiently small. For $|u|\le u_0$ and
all large $N$, (21), (18), (22) give
$$
             A_N(u)-A_N(0)\le -\tfrac12 b|u|+O(r).
$$
It follows that all maximizers in this interval have $|u|\ll r$.
They exist by continuity, since the finite list of holes varies
continuously in length and position. Use (23) on a fixed
compact interval large enough to contain all rescaled maximizers
and $v_*$. Its uniform error, the unique maximum of $J$ and
the quadratic loss near it show that every rescaled maximizer
has $v=v_*+O(r^{c/2})$.

Returning to the original height variable, for **every**
$t_N$ attaining the largest surviving length on
$[q-u_0/N^2,q+u_0/N^2]$, and some $\zeta>0$, we have
$$
 \begin{aligned}
      t_N&=q+v_* N^{-4}+O(N^{-4-\zeta}),\\
      |S_N(t_N)|-|S_N(q)|
          &=N^{-4+2\delta}\big(J(v_*)+O(N^{-\zeta})\big).
 \end{aligned}                                                \tag{24}
$$
No uniqueness of the maximizer at finite $N$ is needed.
These conclusions describe surviving length. Even its strict
increase concerns finite order, and gives no fixed open interval
of heights surviving at all orders.
