# First mismatch from a periodic past

Use the [notation and constants](README.md). For an entry read the
entire word backwards, including the infinite periodic side, so
the comparison always concerns a departure. By the first mismatch
we mean the first digit disagreeing with the phase dictated by
the past. Place it at 0. Below the test cap $T=4.12738$ (and at
equality) only ternary digits are possible. Digits at least 5 are
impossible and on the remaining alphabet a 4 would already have
height at least $4+2/5$.

Let $u$ be the last eight digits of the agreement before the cut
in this reading direction. Since the period is eight, $u$ starts
with the digit that would have followed the cut without a mismatch.
For each transition in the following table the optimizing tail
starts at the first mismatch. Powers in the table are infinite.

| Reading | Rotation, from 0 | $u$ | New digit | Optimizing tail | Peak | Height |
|---|---:|---|---|---|---:|---|
| $W$ | 4 | `21323313` | 3 | $Y$ | $-6$ | $R$ |
| reversed $W$ | 3 | `23133231` | 1 | $X$ | $-7$ | $E$ |
| reversed $W$ | 0 | `23123133` | 1 | $X$ | $-7$ | $D$ |

## Necessity

[locked.py](locked.py) performs 32 rational tests. At each of the
eight possible phases of either reading, keep just 12 past digits
and try each of the other two digits. Using $J=[.263,.792]$ and
the [necessary interval recursion](../2026-12-28-crossings/separators.md#rational-verification)
with a further 12 digits excludes every choice except the three
shown. This also holds for **finite** prior agreement of at least
12 digits. For such an agreement the digit just beyond either
end is compared to the continuation of its phase, which is unique
since $W$ is primitive.

When the prior agreement is infinite, the tail with new digit 3
must be at most $Y$, and the tails with new digit 1 must be at
least $X$. These comparisons are by first difference. Test each
preferred digit in the first 20 places plus a period beyond the
prescribed first digit, each time using at most 20 preceding
digits and 12 further digits for the exclusion. The periodic
words have even length, so the same preceding context and parity
recur at all later tests. The [output](results.txt) records
12 trials for each case. The analogous checks with 12 digits
of prior agreement are in [runs.py](runs.py).

At site $-6$ the right arm is $F_{23313}(y)$, strictly decreasing
in the new tail fraction $y$. At the two $-7$ sites it is
$F_{133231}(x)$ or $F_{123133}(x)$, strictly increasing in $x$.
This proves the lower bounds and forces the stated tail at equality.

## Exact arithmetic and all sites

For a period $v$ use the product of the matrices
$\left(\begin{smallmatrix}0&1\\1&k\end{smallmatrix}\right)$ for
the successive digits $k$. If the entries are $a,b,c,d$, its
positive fixed point is
$$
                \frac{a-d+\sqrt{(a-d)^2+4bc}}{2c}.
$$
The three discriminants for $W,113231,3313$ are
$195^2\cdot61,\ 20^2\cdot26,\ 2805$, respectively. Reversing or
rotating a period preserves trace and determinant. Applying the
fixed-point formula and the remaining prefixes gives the following
outward arms at the distinguished sites, with $A=65\sqrt{61}/246$.

| Height | Left | Right |
|---|---|---|
| $R$ | $A-337/246$ | $(-7+\sqrt{2805})/106$ |
| $E$ | $A-419/246$ | $(78+2\sqrt{26})/115$ |
| $D$ | $A-401/246$ | $34629/49918+\sqrt{26}/99836$ |

The same calculation at the four 3s in $W$ gives $H_0$ and
both maximizing phases. The script bounds the roots by integer
square roots with denominator $10^{55}$. On the old side check
the last eight positions explicitly by enclosing the tails in
prefix images of $J$. Earlier sites of each phase have unchanged
left arm, and the other arm lies between the last value and the
original periodic one. Indeed retreating one period acts on that
fraction by a strictly increasing contraction fixing the periodic
tail. Hence no larger value occurs. On the new side of the cut,
every position has height below $4.082$. The same bound holds
for the tail after any $q\ge16$ periods followed by the ending
`3` for $Y$, `1132` for $X$, then all 2s. The test uses windows
of radius 20, so 16 periods already contain all boundary and
interior types. Fixed-site convergence gives the infinite case.
This proves attainment and uniqueness. The same three thresholds
are infima if the new tail is required to be eventually all 2s,
but the equality tails themselves are not eventually all 2s.

## A quantitative implication for a finite past

Suppose there are at least 16 matching digits, with a departure
on the right, and $H\le T$. The rotation must be the first row.
By the finite-context comparison the critical height at $-6$ is
bounded below by 3 plus the minima of two cylinders. The left
prefix is the reversal of the first ten digits of `21323313`
repeated twice, meaning the length-ten prefix of the doubled
word taken in reverse. The right value is at least
$F_{23313}(Y)$. Replacing $Y$ by its whole twelve-period cylinder
gives the lower bound $4.127371296917801052\ldots$ in
[finite.txt](finite.txt). A longer agreement gives bounds converging
to $R$. For $H>T$ the displayed coarse lower bound is automatic.
