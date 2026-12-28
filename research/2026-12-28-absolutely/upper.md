# Absolute continuity and finite upper density

On each $[A,A+1]$ with $A\ge4$ an integer use the notation of
[words.md](words.md). For $x$ in the interior write
$$
 \mathcal H(x)=\sup_{0<h<1}
     \frac{\nu([x-h,x+h]\cap[A,A+1])}{h}.
$$
For some $p>1$, $\mathcal H\in L^p$ and the set where
$\mathcal H=+\infty$ has Hausdorff dimension strictly below 1.
Moreover $\nu$ has a density in $L^p$.

Take a nonnegative smooth function $\phi$ of compact support, of
integral 1 and strictly positive on $[-6,6]$. Use
$\psi(x)=\phi(x)-\phi(x/2)/2$, of zero integral. For a dyadic cell
$C$ at level $n\ge1$, set $E_n$ on it to the sum over shifts
$i=3,\ldots,A$ of the suprema in (9) of
[diagonal.md](diagonal.md) with $K=4$ and this $\psi$.
Use the maximum of the two values at ambiguous endpoints.
Then
$$
       \|E_n\|_1\ll 2^{-\gamma n},\qquad
       \|E_n\|_\infty\ll 2^n .
$$
The second inequality uses only bounded masses. Thus for
$p=1+\gamma/2$, $\sum_n\|E_n\|_p<\infty$ by interpolation.
The number of cells with assigned value $>2^{-\gamma n/2}$
is $O(2^{(1-\gamma/2)n})$. Outside the limsup of their closures
the sum is finite, and this limsup has Hausdorff dimension at
most $1-\gamma/2$.

For small $h$ choose $w=2^{-N}$ with $h\le w<2h$. Put
$a=\max(A,x-w)$, $u=\min(A+1,x+w)$, $M=16N$. We have
$w\le u-a\le2w$ and the hypotheses of (4) in the word estimates.
Since $\phi_{2^N}$ majorizes a positive multiple of $1/w$
on $[-5w,5w]$, that estimate gives
$$
 \frac{\nu([a,u])}{h}
  \ll \sum_{i=3}^A(\phi_{2^N}*\mu_{u,M}*\mu_{u,M})(x-i)
  \ll 1+\sum_{n=1}^N E_n(x).
$$
For the last step use $\phi_{2^N}=\phi+\sum_{n=1}^N\psi_{2^n}$
with **the same** $u,M$ in each term. The measure is atomless
by continuity. Large $h$ costs only a constant. This proves
the claims about $\mathcal H$.

In particular all dyadic averages of $\nu$ have $L^p$ norms
bounded by a fixed multiple of $1+\|\mathcal H\|_p$.
Their measures converge weakly to $\nu$ by uniform continuity
of continuous test functions. Weak compactness in $L^p$ therefore
gives $\nu=D_0(x)\,dx$ with $D_0\in L^p$. Equivalently,
$d\in W^{1,p}$ there. Joining finitely many parameter intervals
is permitted because the underlying $X_t$ at the common integer
is identical from the two sides. This proves the local statement
throughout $(4,\infty)$.
