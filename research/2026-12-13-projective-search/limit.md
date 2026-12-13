# How few angles would suffice for interior at 4.2?

Use $D_t$, the bans and $q,S$ from the [main proof](README.md).
Let $K$ consist of the allowed tails after `11` and put
$E_t=D_t(K,K)$. Consider just the two matched pairs
`2111 / 1112` and `2211 / 1122` with right matrices

$$
 A=\begin{pmatrix}2&5\\3&8\end{pmatrix},\qquad
 B=\begin{pmatrix}3&7\\5&12\end{pmatrix}.
$$

For $j\ge0$, $n\ge1$, use $V=B^j A^n$ and define integers and angles by

$$
 (c,d)=(1,2)V,\quad k_{j,n}=d-c,\quad
 t_{j,n}=\frac{d-2c}{d-c},\qquad
 r_*=\frac{2\sqrt6-3}{5},\quad t_*=\frac{1-2r_*}{1-r_*}.
$$

Fix one sign $\sigma$ and **any** $0<a<b$. The following implications
hold for all sufficiently small $e>0$.

1. If $\sigma[a,b]\subseteq E_{t_{j,n}}$ for every fixed $j$ and
   every sufficiently large $n$ depending on $j$, then
   $q+\sigma e\in S$. Only **finitely many** $j$ depending on $b/a$
   are needed, specified below. The two signs may use different intervals.
2. If only $\sigma[a,b]\subseteq E_{t_*}$ is known, then
   $\operatorname{dist}(q+\sigma e,S)=O(e^2)$.
   More generally, in the first hypothesis one may allow
   $\sup_{w\in\sigma[a,b]} \operatorname{dist}(w,E_{t_{j,n}})
   =O_j(\lambda^{-2\gamma n})$ for $\gamma>0$
   to get $O(e^{1+\gamma})$, with $\lambda=5+2\sqrt6$.

These conditions are unproved. The previous [one-band
criterion](../2026-12-12-period12/near/returns.md#one-band-would-suffice)
allows much more freedom in the location of the initial band and
works at three centers. Here the placements are prescribed and the
second hypothesis uses just one compact sum set.

## Exact scaling and approximation

Apply the matched word pairs, with the $j$ copies first. They are
legal, end with the contexts of the main proof and allow $K$ on both
arms. Equation (2) there, or multiplication by $V$, gives
$r=c/d$, $b'=-d^2 e'$ for a trial displacement $e'$. In (3) the
normalized target is $e'(d-c)^2$. Therefore **every** $x,y\in K$
gives the actual marked height

$$
 q+\frac{D_{t_{j,n}}(x,y)}{k_{j,n}^2}.
 \tag{6}
$$

For fixed $j$ this tends uniformly to $q$, so eventually the same
noncentral and concatenation arguments put all these heights in $S$.

The ratio $c/d$ starts at $1/2$. Right multiplication by $B$
updates it by $(3r+5)/(7r+12)$, sending $[r_*,1/2]$ into
$(r_*,1/2)$. Right multiplication by $A$ updates it by
$(2r+3)/(5r+8)$ with attracting fixed point $r_*$ and derivative at
most $(5r_*+8)^{-2}=\lambda^{-2}$ on this interval. Thus
$0\le t_{j,n}<t_*$ and $t_*-t_{j,n}=O(\lambda^{-2n})$.
Both fractions in $D_t$ have uniformly bounded derivatives in $t$
on $0\le t\le t_*<1/2$. The same pair $x,y$ in the two sets shows
that the second hypothesis gives the general error estimate with
$\gamma=1$.

## A finite choice of starting words

Write $\mu=(15+\sqrt{221})/2$ and let $P_A,P_B$ be the spectral
projections for the larger eigenvalues $\lambda,\mu$.
For fixed $j$,

$$
 k_{j,n}=\lambda^n\left(C_j+O_j(\lambda^{-2n})\right),\qquad
 C_j=(1,2)B^j P_A(-1,1)^\mathsf T>0 .
$$

Indeed $P_A=(A-\lambda^{-1}I)/(\lambda-\lambda^{-1})$ sends
$(-1,1)^\mathsf T$ to a strictly positive vector. Likewise
$C_j=\mu^j(C+O(\mu^{-2j}))$ with
$C=(1,2)P_B P_A(-1,1)^\mathsf T>0$.

The ratio $\log\mu/\log\lambda$ is irrational. Equal positive
powers would be rational by the distinct quadratic fields and
would be rational algebraic units strictly greater than 1.
Thus $2\log C_j$ modulo $2\log\lambda$ is dense, by irrational
rotation and the vanishing perturbation. Choose a finite initial
list $0\le j\le J$ whose largest circular spacing is less than
$\log(b/a)$. This is a stopping test depending only on the
ratio. One can work with $C_j^2$ modulo powers of $\lambda^2$
and compare consecutive ratios, including the wraparound.

Take a slightly smaller closed interval inside $(a,b)$ for which
the strict spacing test still holds. Translating its logarithm
around that circle shows that for every small enough $e$ there
are $j\le J$ and $n$ with $e C_j^2\lambda^{2n}$ in the smaller
interval. The possible $n$ tend to infinity as $e$ decreases.
The uniform margin on this finite list gives $e k_{j,n}^2\in[a,b]$
and $\lambda^{-2n}=O(e)$. Use $\sigma e k_{j,n}^2$ as the target
in (6). Exact attainment proves the first assertion. An allowed
error of $O(\lambda^{-2\gamma n})$ is divided by $k_{j,n}^2$,
proving the other assertions.


## An explicit test with 38 sequences

For the $10^{11}$ row, the following **specified** 38 sequences suffice.
Take the right word `1112` followed by one of the 38 right words in the
first layer of [routes.txt](routes.txt), giving a matrix $V_0$.
Use $V=V_0A^n$ for $n\ge0$ in the definitions of $c,d,k,t$ above.
All these pairs are legal and (6) still holds. For the $10^{14}$ row
use one word pair per layer in forward order instead. This gives at
most $61\cdot52\cdot15\cdot6\cdot4$ sequences without having to
enumerate the products.

**For every** $0<|e|\le R_B$ some such $V$ satisfies

$$
 L/D\le |e| k^2\le H/D,\qquad
 |t-t_*|\le 4\cdot10^{-14}\lambda^{-2n},\qquad
 \lambda^{-2n}\le441|e|/a_0.
 \tag{7}
$$

Here $a_0$ is the lower endpoint of the tighter cover below, greater
than $4\cdot10^{-32}$ and $7\cdot10^{-112}$ respectively.
Consequently exact coverage of the corresponding window for both signs
on these sequences alone, even just eventually on each, would imply
interior. The main proof verifies **finite precision** coverage on
the full angle interval. The two conclusions should be distinguished.

To see (7), set $\epsilon=10^{-12}$ and repeat the return check
for the smaller required interval
$[L/(1-\epsilon),H/(1+\epsilon)]/D$. The same words still give
$99a_0<b_0$ and $441R_B\le b_0$, as checked in [scale.py](scale.py).
Since $1<\lambda^2<99$, choose $n\ge0$ with
$441|e|\lambda^{2n}\in[a_0,b_0]$. Apply the tight cover at the
**nominal** displacement $e\lambda^{2n}$ using the initial simple
pair and the selected layers, with no other repetitions. This is
just an algebraic selection of $V_0$. Write $(c_0,d_0)=(1,2)V_0$
and $r=c_0/d_0\in R$. The actual displacement used is $e$ with $n$
simple pairs appended at the **end**. The ratio of the two target
magnitudes is

$$
 \frac{k^2}{(d_0-c_0)^2\lambda^{2n}}=
 \left(\frac{(r,1)A^n(-1,1)^\mathsf T}
 {(r_*,1)A^n(-1,1)^\mathsf T}\frac{1-r_*}{1-r}\right)^2.
$$

For $n=0$ this equals 1. For $n\ge1$ the column is strictly positive
since $A(-1,1)^\mathsf T=(3,5)^\mathsf T$. We have $r_*\in R$,
$R\subset(0.37,0.39)$ and $|R|<10^{-14}$. Thus the first fraction
is within $3\cdot10^{-14}$ of 1 and the reciprocal of the second
is within $2\cdot10^{-14}$ of 1. The squared ratio lies in
$[1-\epsilon,1+\epsilon]$. This proves the window assertion.

Finally $A^n$ has determinant one, and $\Phi$ given by
$\Phi(r)=(2r+3)/(5r+8)$ preserves $R$ by monotonicity and contraction
towards $r_*$. The difference $\Phi^n(r)-r_*$ equals $r-r_*$
divided by the product of the second entries of $(r,1)A^n$ and
$(r_*,1)A^n$. The latter entry equals $\lambda^n$ and the former
is at least $(1-3\cdot10^{-14})\lambda^n$. The derivative of
$(1-2r)/(1-r)$ has magnitude below 3 here. This proves (7).
