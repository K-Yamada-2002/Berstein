# Exponential estimate near and away from the fixed lattice

Use the survival test, $K,O$ and $o$ of [the lattice argument](lattice.md).
The following proof allows dependence of the next digits on the
entire prefix. In particular, it requires no invariant measure for
the lattice process.

## Hypotheses at the selected prefixes

Take a probability on infinite digit strings in $1,\ldots,A$ and
select prefixes by a fixed predicate on the word. Count the empty
prefix as selected. Assume uniform constants for the following,
conditioning on any selected prefix of positive probability.

* The next $n$ digits have cylinder probabilities at most
  $C\ell_u^s$ for each length-$n$ word $u$, with $s\ge s_0>0$.
* For each $L\ge1$ the first selected prefix reached after at least
  $L$ new digits occurs at additional length $\tau$, with
  $\mathbb P(\tau>L+j)\le C e^{-c j}$ for every $j\ge0$.
* For each compact $D\subset K\setminus\{o\}$, from every lattice
  in $D$ there is a probability at least $p_D>0$ of failing the
  survival test within $H_D<\infty$ additional digits.

The third property uses the new digits alone, starting the
lattice test at the specified lattice. An earlier failure only helps.
The [word estimates](weights.md) verify the hypotheses.

## Statement

In Frobenius norm let
$$
 d_0(\Lambda)=
  \min\left(1,\inf_{X\in\mathrm{SL}_2(\mathbb R),\ X\mathbb Z^2=\Lambda}
                                   \|X-I\|\right).
$$
It is continuous, as locally only finitely many lifts in a bounded
neighborhood of $I$ need be considered. This follows from discreteness
and a bounded local representative with bounded inverse. Near $o$
there is a unique lift near $I$. For some $\alpha,b>0$,
$$
 \mathbb P(\text{first }n\text{ digits survive from }\Lambda)
             \le C' d_0(\Lambda)^{-\alpha}e^{-bn}
                            \quad (\Lambda\ne o).                \tag{4}
$$
The constants depend only on the uniform hypotheses and $A$.
We may take $\alpha$ sufficiently small, reducing $b$ as necessary.

## Expansion at a selected time

For a product $B=B_u$ and any matrix $Z$, write
$T_u Z=B^{-1}ZB$. The norms of $T_u$ and its inverse are at most
$\exp(C_A |u|)$ by the individual digit bounds.
For a traceless $Z$ of norm one consider the polynomial
$$
               P_Z(x)=(1,-x)Z(x,1)^t.
$$
It is nonzero since its three coefficients are the upper right,
twice the top left and the negative lower left entry of $Z$.
With $x_u=F_u(0)$ the top right entry of $T_u Z$ is exactly
$\pm Q_u^2P_Z(x_u)$.

Fix any small $\delta>0$. There is a fixed $a>0$ such that for
all large $L$, at every selected prefix and for every such $Z$,
$$
                  \mathbb P(|P_Z(x_u)|<a)\le\delta               \tag{5}
$$
for the **random** word $u$ up to $\tau$. Indeed the infinite
continued fraction of the remaining digits has mass at most
$C_1 h^{s_0}$ on any interval of length $h<1$. To see this,
stop at the first prefix with $\ell\le h$. Its scale is at
least $h/(A+1)^2$ and its image of $[0,1]$ has length at least
$\ell/4$. These images have disjoint interiors. The first
hypothesis gives the claimed mass bound. The sublevel sets of
the polynomials on $[0,1]$ can be covered by at most two intervals
whose lengths go uniformly to zero with the threshold. Otherwise
compactness would give a nonzero limit polynomial vanishing
on an interval. Finally $x_u$ is within $2^{1-L}$ of the infinite
fraction, proving (5).

On the complement of the event in (5),
$$
 \log\|T_u Z\|\ge (\tau-1)\log 2+\log a .
$$
On the event it is at least $-C_A\tau$. Since
$\mathbb E[\tau\,1_{\rm event}]\le \delta L+C_2$ by the second
hypothesis, first choosing $\delta$ small and then $L$ large
makes the conditional expectation of this log uniformly positive.
From now on fix this $L$. The log is bounded in absolute value
by $C_A\tau$, which has a uniform exponential tail. Taylor's
inequality with remainder bounded by
$\alpha^2(C_A\tau)^2 e^{\alpha C_A\tau}/2$ gives, for some
$\lambda_0<1$,
$$
 \mathbb E\,\|T_u Z\|^{-\alpha}\le\lambda_0                       \tag{6}
$$
for all the conditional laws, once a sufficiently small
$\alpha>0$ has been fixed.

## Return probabilities

Set $V(\Lambda)=d_0(\Lambda)^{-\alpha}$. For any word $u$,
$$
         V(\Lambda_u)\le e^{\alpha C_A |u|}V(\Lambda).           \tag{7}
$$
Indeed one can conjugate a lift back by $B_u$, since $B_u$
preserves the integral lattice. The clipping at one preserves
the inequality. For a lift $X$ near $I$ and any fixed word, the
ratio $d_0(\Lambda_u)/d_0(\Lambda)$ is
$\|T_u Z\|+o(1)$ with $Z$ the normalized traceless part of $X-I$.
The discarded trace is $O(\|X-I\|^2)$ by the determinant.
The approximation is uniform on finite word lists. For the other
words use (7) and the uniform exponential tail, decreasing $\alpha$
in (6) if necessary. Thus for some $\lambda<1$ and $B_0<\infty$,
$$
        \mathbb E\, V(\Lambda_u)\le\lambda V(\Lambda)+B_0 .      \tag{8}
$$
In detail, first truncate $\tau$ so that the omitted expectation
of the ratio is less than $(1-\lambda_0)/3$. Near $o$ the finite
part is at most $\lambda_0+(1-\lambda_0)/3$. Away from $o$, (7)
alone bounds the entire expectation. This works uniformly even
if the conditional digit law varies with the starting lattice.

At the successive selected times separated by at least $L$
digits, iterate (8). For any $m\ge1$ such steps the resulting
lattice satisfies
$$
                     \mathbb E V_m\le\lambda^m V+B_1,\qquad
                 B_1=B_0/(1-\lambda).
$$
All lattices visited are different from $o$. Fix $M>4(B_1+1)$.
On $D=K\cap\{V\le M\}$ use the last hypothesis, and choose
$m$ large enough that $\lambda^m\le1/2$ and $mL\ge H_D$.
With $S$ the event that the whole new segment survives, we get
$\mathbb P(S)\le1-p_D$ on $D$. When $V>M$, we instead have
$\mathbb E V_m\le3V/4$. From outside $K$ survival is impossible.
Taking $0<\gamma<p_D/(2(M+B_1))$ gives a uniform $\theta<1$ with
$$
                 \mathbb E[(1+\gamma V_m)1_S]
                          \le\theta(1+\gamma V).
$$
For $V>M$ use $(1+3\gamma V/4)/(1+\gamma V)$, and on $D$ the
left side is at most $1-p_D/2$. We may allow a smaller positive
$p_D$ if $D$ is empty.

Surviving an entire string implies surviving every such segment,
so the probability through $k$ groups of $m$ steps is
$\le\theta^k(1+\gamma V)$. Their total digit length $T_k$
satisfies $\mathbb E e^{a_0 T_k}\le C_3^{mk}$ for a small
$a_0>0$, by the conditional exponential tail. Taking
$k=\lfloor c_0 n\rfloor$ with $c_0$ small gives
$\mathbb P(T_k>n)\ll e^{-a_0 n/2}$. This proves (4).
