# The cost of using the two one-arm tests independently

Use [the common reduction, words and formulas (1)–(5)](thresholds.md).
This calculation uses actual one-arm sets $K_c$ with **all**
denominators. The interval between the two centered roots for
each arm is $c$, which can differ from the sum $s$ at the visit.

## Thresholds

For $n\ge1$ let $x_n=f^n(A)$, and let $p_n/q_n$ be the rational
continued fraction with digits $U^n$ except its final 3. Then the
minimum common ceiling at index $n$ is
$$
 J_n=\frac1{q_n^2 |x_n-p_n/q_n|}+x_n-p_n/q_n .
 \tag{6}
$$
The infimum with no restriction on the index is attained at $P$.
The only possible $x$ there is $X$. The smallest ceiling for
$x\ne X$ is
$$
                J_1=4.52174749181100985992784722\ldots .
$$
Thus
$$
                P<C<J_1<R<S.
$$
In particular the one-arm sum and an actual sequence cannot be
used interchangeably for these thresholds.

To prove (6) consider
$$
        L_n(u,c)=3+u+g^n(c-3-f^n(u)).
$$
For $u\in[0,1]$, $P\le c\le E$ all arguments of $g$ lie in
$[0,1]$. For the first argument use that $f([0,1])$ lies in
$(.73,.74)$. Consequently $L_n(u,c)$ is strictly increasing in
$u$, and $L_n(u,c)-c$ strictly decreasing in $c$, by the derivative
bounds $871^{-2},859^{-2}$ for $f,g$. At $u=A$ there is a unique
solution of $L_n(A,c)=c$ in $S\pm10^{-15}$. Indeed throughout
that interval the argument of $g^n$ exceeds $Y$ by
$$
              A-x_n+c-S\in(1.78,1.81)\cdot10^{-10}.
$$
The resulting change in $g^n$ is below $10^{-15}$ in absolute
value. Formula (2) and the convergent identity give (6) at this
solution, with the signed displacement as written. In particular,
the sign of $J_n-S$ is $(-1)^n$. At an arbitrary departure of
index $n$, (2) forces $c\ge L_n(u,c)$ with $u\ge A$. Hence
$c\ge J_n$ with equality only for $x=x_n$.

For attainment take $x_n$ with the opposite arm $B$. This has
central sum in $(a,b)$ as in Section 4 of the common proof.
We have $B\in K_b$ by the right endpoint witness. It remains to
check the formal inward continuation on $x_n$. At the earlier
multiples of 9 use (2), with $|J_n-3-x_n-Y|<1.81\cdot10^{-10}$.
Each is bounded by $P+2\cdot10^{-15}$. For every other site, the
change of initial inward value from $1/(3+B)$ to $1/(J_n-x_n)$
is at most
$$
     \frac{|J_n-(3+x_n+B)|}{(3+B)(J_n-x_n)}
                      <.000017/9<.000002 .
$$
Subsequent digit maps are 1-Lipschitz. Use the same 4.5217
comparison as before. The site at distance $9n$ is at equality.

At ceiling $P$ take $X,B$. An arm $X$ fails at any smaller ceiling
by the equality at its first multiple of 9, using the convergent
identity. No other $x$ can occur even at $P$ because every finite
departure needs $c>P$. Monotonicity of the sets therefore excludes
all smaller ceilings without any restriction on the integer
part or digit alphabet at those ceilings.

## Interleaving

Write $\rho_n=|R_n-S|$ and $\iota_n=|J_n-S|$. For every $n\ge1$,
$$
          \rho_n>\iota_n>\rho_{n+1}>\iota_{n+1}.
$$
For $\iota_n>\rho_{n+1}$ apply
$g^n$ to the two displacements from $Y$ of sizes
$(1.78,1.81)\cdot10^{-10}$ and at most $1.59\cdot10^{-5}/859^2$.
For $\rho_n>\iota_n$ use $Y-y_n>1.58\cdot10^{-5}$. To compare
consecutive $\iota_n$ use the contraction of $g$ on the latter
input before the common $n$ steps. Every $g^n$ has derivative
magnitudes within factor 4 on $[0,1]$, since its lower left
entry is between zero and its lower right entry. These strict
comparisons prove the ordering of minima, including $J_1<R$.
The rate toward $S$ for $\iota_n$ is also comparable to
$(520+\sqrt{270401})^{-2n}$.

[The rational checks](circles.py) use both the direct denominator
formula and overlap of enclosures in (2), for the first ten indices.
At the same convergents test equality for the periodic arm $X$.
All numerical evaluations are supplementary to the comparison for
every index.
