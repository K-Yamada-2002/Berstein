# A finite dimension estimate for simultaneous heights and rational marks

28 December 2026 UTC. Source `b71f96352cbd7d58022f2f87efef59a9f05680fd`,
upstream `3d149dc34f94e67fee0bd2a9a51642a9ba8fd537` unchanged.
Proof proposal. No claim of priority or of a new interval.

## Simultaneous problem

For an integer $N\ge1$ and irrational $x$ let $\lambda(x)$ denote
the classical Lagrange value. Write
$$
 d_N(t)=\dim_H\{x:\lambda(x)\le t,\ \lambda(Nx)\le t\},
$$
where the empty set has dimension zero. Then $d_N$ is continuous
with an **explicit modulus** on each half-line bounded above.
It is uniformly computable from $N$ and a real approximation
oracle for $t$. This includes the ordinary arm dimension
$d=d_1$ used in the [support criterion](../2026-12-28-components/README.md).
A primitive integer matrix of absolute determinant $N$ can replace
multiplication by $N$ without changing the function.

More precisely the [finite procedure](simultaneous.md#a-two-sided-numerical-bracket)
gives, for each sufficiently large $m$, a radius $\eta>0$,
an integer $h$ independent of $m$ and a finite loop test with
maximum score $D_m(z)$ such that for any rational $|z-t|\le\eta/4$
$$
       D_m(z)\le d_N(t-\eta)\le d_N(t+\eta)
                    \le D_m(z)+4(h+12)/m .
$$
The [local version](local.md#simultaneous-application) identifies
the Assouad and Hausdorff dimensions of the compact sets at
graph cuts. The [two spectra](spectra.md) of joint limsups
and suprema admit finite distance approximations as well.
Here the joint limsup means the larger of the two limsups.

## Fixed central height

For rational $q$ with reduced denominator $n$ take the two
fractional arms $(x,y)$ of words with $h_0=H=q$, where $H$ is the
supremum of all heights. Call this set $D_q$. For any fixed
central digit $a_0$ the map $x\mapsto q-a_0-x$ is represented
by a primitive matrix of absolute determinant $n^2$. Both
one-sided limsups are at most $q$. Since only finitely many
central digits are possible, the reduction above gives
$$
                        \dim_H D_q\le d_{n^2}(q).
$$
For $q=4.1$ there is [equality](../2026-12-28-double/README.md).
The bound on the right is computable even when the entrance
condition on the left is unresolved.

The [marked proof](marked.md) also gives a computable constant
in the [earlier local bound](../2026-12-28-rational-dimension/README.md)
for all rational $q$. Specifically this bound controls the
number of radius-$r$ balls covering near-height pairs in any
first-coordinate interval of length $2R$, with errors at most
$r\le R$. The constant for exponent $\dim_H D_q+\epsilon$
requires no input of $\dim_H D_q$. The strict-entrance lower
certificates still have no general length bound on the entrance.

## Method and reproducibility

The [finite return proof](coding.md) distinguishes cuts at which
an earlier height is nearly tight from cuts at which there is
room for a join. The former determine the next block up to four
choices. To close at the latter, we have to control the
effect on the future heights of changing their pasts. We charge
nearby cuts to long runs of tight constraints and select a scale
where the total cost is small. A finite code counts all remaining
paths. The [geometric input](geometry.md) uses only continuants,
first digit separation and the derivative of the height on a
single fixed sum.

The constants involve an iterated exponential and are intended
as bounds on a finite procedure. We have not attempted to run
the general exhaustive loop test. The following are **small
arithmetic checks** of ingredients, using Python 3.12.2.

```sh
set -eo pipefail
d=research/2026-12-28-finite-return
(ulimit -t 18; time python3 -BS "$d/test_cuts.py")
(ulimit -t 6; time python3 -BS research/2026-12-28-rational-dimension/check_examples.py)
```

The [cut check](test_cuts.py) uses digits 1 through 3 for
eight edges starting at every fractional affine branch of
each of the following $N$. It tests the cumulative matrix,
the scheduling inequalities, the ratio identity and the
dual past identity at every corner or interpolated boundary
zero. Columns count distinct matrices with signs as encountered,
nodes, boundary tests, surviving words and entry-bound failures.

```text
N   matrices nodes tests words outside
1   20       467    788   216   0
2   36       200    322    58   0
3   45       184    291    55   0
5   55       127    212    20   0
7   76       197    360    57   0
10  185      348    609   103   0
25  305      636   1236   197   0
64  669      895   1720   242   0
100 880     1122   2145   266   0
```

Both commands exited zero (0.18 + 0.01 and 0.02 + 0.01 CPU
seconds). The second checked the two earlier entrances and
four paired returns at $4.1,4.3$. Neither finite check replaces
the general proof. An open question is whether the entrance
condition can also be handled effectively from above at every
rational. Computability of $d$ by itself does not decide strict
increase throughout Berstein's interval.
