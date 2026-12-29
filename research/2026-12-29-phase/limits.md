# The phase of the error

For each of the seven nonconstant endpoint tests let $w_Q$
be the length left inside the true gap from this side, so
$w_Q=|t_Q-\tau|$ from [(3)](chain.md). Put
$$
             \Lambda=2665+12\sqrt{49321}.
$$
There are six changes per multiplicative period for all sufficiently
large periods, and the rescaled errors $Q^2 w_Q$ have a whole
interval of accumulation values. The endpoints of that interval
belong to $\mathbb Q(\sqrt{49321})$.

## Six sequences

For each of the three marks on each of the two arms consider
its successive denominators $q_0,q_1,\ldots$, starting here
with its first occurrence at or after the end of the head.
The twelve-digit matrix has determinant 1 and trace 5330
for every rotation. Thus
$$
    q_{n+2}=5330 q_{n+1}-q_n,\qquad
    q_n=u\Lambda^n+(q_0-u)\Lambda^{-n},\qquad
    u=\frac{q_1-q_0/\Lambda}{\Lambda-1/\Lambda}.
$$
The same recurrence for the numerators gives a quick evaluation
of [the exact formula](profile.py). Divide $u$ by a power
$\Lambda^m$ so $s=u\Lambda^{-m}$ is in $[1,\Lambda)$.
In each case all six $s$ are distinct and strictly between the
two endpoints, by the exact arithmetic of [limits.py](limits.py).
Thus in $[\Lambda^n,\Lambda^{n+1})$ for all large $n$ the
changes occur at
$$
                    q_{n-m}=s\Lambda^n+O(\Lambda^{-n}).
$$
The order is the order of the six values of $s$.

## Between events

At a mark of phase $j$, with $W$ rotated to start at $j$,
let $B_j$ be its fractional-map matrix's upper right entry.
The value of $g_k$ in [the proof of (5)](chain.md#the-chain-on-one-arm)
is
$$
           \gamma_j+O(q_k^{-2}),\qquad
           \gamma_j=\frac{B_j}{24\sqrt{49321}} .
$$
Indeed the outgoing infinite tail is periodic. The incoming
fraction agrees with the reversed infinite period for $k-O(1)$
digits, a cylinder of length $O(q_k^{-2})$ by invariance of
the continuant under reversal and bounded distortion. The two
positive periodic fixed points give the displayed quotient
by substitution. These limiting values use the **phase at
the cut**, even if the two finite heads have different parities.

Take one of the six successive steps with initial phase size
$s$ and next size $s'$, multiplying the first size by $\Lambda$
if it is used as the next one after the last event. Use
$(s_1,j_1),(s_2,j_2)$ for the most recent sizes and marks on
the two arms at $s$, dividing a size by $\Lambda$ when the latest
mark was in the previous period. Put
$$
       D=\frac{\gamma_{j_1}-1/\tau}{s_1^2}
         +\frac{\gamma_{j_2}-1/\tau}{s_2^2}>0.
$$
For integer orders from the first **actual denominator** of
this step up to, but excluding, that of the next step,
$$
       w_Q=D\Lambda^{-2n}+O(\Lambda^{-4n}).
$$
This follows by equality in (7), the estimate on $g_k$,
$h_\sigma(q,t_Q)=1/\tau+O(Q^{-2})$ and (6). There is no
rounding of the event denominators in this rule.

Consequently the step contributes exactly
$[Ds^2,D(s')^2]$ to the accumulation set. The mesh of
$Q/\Lambda^n$ tends to zero throughout it. The union of the
six closed intervals is a single interval in each case.
[limits.py](limits.py) checks this by sorting the lower edges
and merging. All signs are compared with exact quadratic
arithmetic. In [limits.json](limits.json) each step gives
`s, arm, phase, m, lower, upper`, with the first arm numbered
0. Positive decimals are rounded down to 15 places, checking both
sides of the rounding bin.

The union description also determines the limiting distribution
if each order through $X$ is counted with weight $1/Q$ and the
sum normalized by $\log X$. For bounded continuous $f$,
$$
 \lim_{X\to\infty}\frac1{\log X}\sum_{Q_0\le Q\le X}
                    \frac{f(Q^2 w_Q)}Q
  =\frac1{2\log\Lambda}\sum_{\text{six steps}}
                 \int_{Ds^2}^{D(s')^2} f(v)\,\frac{dv}{v}.
$$
Indeed the sum over one step tends to
$\int_s^{s'}f(Dz^2)\,dz/z$ by the Riemann sum rule.
Average over periods and discard the bounded contribution
of incomplete periods. The six integrals count overlaps
with their full multiplicity.
