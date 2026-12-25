# A universal finite-memory upper bound for height-sublevel sandwiches

For a classical bilateral word with all digits in 1,2,3, write
$X_t=\{a:\sup_i\lambda_i(a)\le t\}$. Let $J=[1/4,4/5]$;
every unrestricted infinite fractional tail in the alphabet belongs
to $J$, since its denominator is at most 4 and at least 5/4.

For a positive word $w$ of length $r$, put
$f_w(x)=1/(w_1+1/(w_2+\dots+1/(w_r+x)))$. Its matrix has
determinant $(-1)^r$ and bottom row $(c,d)$ with
$c\ge F_r,d\ge F_{r+1}$, where $F_0=0,F_1=1$. This follows
by the recurrence for appending each digit (all at least 1).
Consequently the exact diameter of $f_w(J)$ is
$$
 \frac{|J|}{(cj_0+d)(cj_1+d)}
 \le \frac{|J|}{(F_rj_0+F_{r+1})(F_rj_1+F_{r+1})}.
$$
This includes $r=0$ using the identity matrix.

For every centered word of length $2r+1$, use its two exterior-arm
fractional maps on $J$ to compute the lower Perron endpoint $L$.
Forbid exactly those centered words with $L>t$. The resulting SFT
$Y$ satisfies $X_t\subseteq Y$: the actual Perron value is at least
$L$. Conversely on $Y$ every local Perron value is at most
$$
 t+E_r,\quad
 E_r=\frac{2|J|}{(F_rj_0+F_{r+1})(F_rj_1+F_{r+1})}.
$$
Thus $X_t\subseteq Y\subseteq X_{t+\epsilon}$ whenever $E_r\le\epsilon$.
This is independent of the particular level, and only asserts existence
of a finite-memory sandwich, not enumeration efficiency.

The exact rational calculation in audit.py gives the following smallest
radius satisfying this *universal bound* (not optimal radius for a
particular t):

| epsilon | radius r | maximal needed ban length |
|---:|---:|---:|
| 1e-10 | 25 | 51 |
| 1e-20 | 49 | 99 |
| 1e-40 | 96 | 193 |
| 1e-80 | 192 | 385 |
| 1e-120 | 288 | 577 |

In the separate quantitative rational-witness audit, the height
340/79 requires some ban of length at least 341 at epsilon 1e-80.
The lower bound is thus only 44 digits away from this universal
constructive upper bound. Neither bound implies a spectral gap.
