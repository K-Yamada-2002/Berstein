# Periodic normalization and marginals for every length

Use [the circular expansion (12)](cuts.md#4-a-circle-of-blocks)
and [the open-word operators](open.md). The true periodic
partition function has each starting point counted, including
repetitions of words with a shorter period. Words having a block
outside its minimum-test family have zero true weight.

## 1. Ordinary blocks

Let $n=bk$ and use $k$ ordinary blocks. Denote the integral of
the approximate circular weight by $Z_k$. We have an identity
of formal series near zero,
$$
 \sum_{k\ge1}\frac{Z_k}{k}z^k
     =\sum_{j\ge1}\frac1j\operatorname{tr}((D(z)K_*)^j)
     =-\log\det(I-D(z)K_*).                                    \tag{17}
$$
For the finitely many small $k$ use the nonempty-cut expansion
to define $Z_k$. Indeed a term of the trace with $j$ segments
specifies a composition of $k$ with a distinguished cut at
the origin. Allowing $k$ possible origins counts each set of
$j$ cuts exactly $j$ times, including when the digit values
are periodic with a smaller period. Integration of each segment
and its outgoing link gives the factors on the right. The
last equality is the finite matrix log determinant identity.

Apply $z\,d/dz$ to (17). The determinant equals
$\det L(z)\,g(z)$ with the factors in [the simple-pole proof](open.md#1-location-of-the-pole).
Thus the only pole in the fixed disk has principal part given
by $z/(z_*-z)$. On a fixed slightly smaller circle of radius
$r_*>1$ outside $z_*$ the remainder is uniformly bounded.
Indeed the inverse matrix is bounded there, as are $D(z)$ and
its derivative, and the space has dimension at most $A^b$ with
$b$ now fixed. Cauchy estimates give $Z_k=z_*^{-k}+O(r_*^{-k})$.
Add the error from (12). Shrinking the complex polydisk so
$|z_*|<\sqrt{r_*}$ uniformly and using (15) proves
$$
 e^{-nP_t(s,u)}
 \sum_{|w|=n,\ H(w)\le t}\exp(-s\lambda(w)+u\Phi^\circ(w))
                         =1+O(e^{-cn})                         \tag{18}
$$
for every multiple of $b$.

## 2. A distinguished block

Take a first block of length $l\ge b$ and $k$ ordinary ones.
At nonzero perturbation use $l\le2b$ and insert a bounded
test $F$ on the first block. At zero perturbation $l$ can
be arbitrarily large, with $|F|\le1$ in both cases.
Consider the unique segment of a nonempty-cut decomposition
containing the distinguished block. It also includes $i$
regular blocks immediately before and $j$ immediately after
that block, in circular order. If $i+j<k$, integrate its
$D$ term multiplied by $F$ and the two links from and to
ordinary variables. This gives a kernel $J_{ij}(F)$ from
the last block of the remaining ordinary string through
the distinguished segment to the first block of that string.
It obeys
$$
             \|J_{ij}(F)\|_{\rm tr}\le C_b e^{-c b(i+j)}
$$
in trace norm. For $i+j\ge2$ use (9), the bounded links and
Cauchy–Schwarz, then the fixed ordinary dimension to pass
to trace norm. For $i+j=1$ the term is zero and for $i=j=0$
use bounded masses and links. When $i+j=k$ there is a single
segment and one closing link, with integrated contribution
$O(e^{-c b k})$ after summing all $k+1$ choices for large $k$.

It follows that the true periodic sum with test, before
normalizing by pressure, is
$$
    \sum_{i+j<k}\operatorname{tr}\!\big(
                J_{ij}(F) R_{k-i-j}\big)+O(e^{-c b k}).
$$
In particular the one-block remainder uses $R_1$ as a
multiplier here. The estimate is uniform over the indicated
tests, by the absolute integral error in (12). By (14), after
normalizing by $e^{-(kb+l)P_t(s,u)}$ this differs from
$$
      e^{-lP_t(s,u)}
        \sum_{i,j\ge0}z_*^{i+j}\operatorname{tr}(J_{ij}(F)Q)
                                                               \tag{19}
$$
by $O(e^{-c'k})$, on a small common polydisk. At zero
perturbation the normalization is one, independent of $l$.

For (18) take $F=1$ and $b\le l<2b$ to cover every residue
modulo $b$. For each such residue infinitely many lengths
are multiples of $b+1$. Apply Section 1 with that ordinary
block length. The pressure in the normalization is the same
by (15), so (19) is 1 in every case. This proves (18) without
restriction on the length.

For the marginal law at zero perturbation let $F$ be any
test of the first $m$ digits with $\|F\|_\infty\le1$.
Take $m+b\le l<m+2b$. By (19) the periodic marginal converges
along each residue class with error $O(e^{-c(n-m)})$,
enlarging constants for $n-m=O(b)$ by (18). Repeat with
$b+1$ for all residues. As for the open words all these limits
coincide, and the uniformity over $F$ gives total variation.
They define an invariant probability $\omega_t$ on $X_t$,
since the measures are supported on that closed set and
invariant under rotation. Indeed $\lambda$ is a cyclic sum
of the log derivative evaluated along its periodic orbit.
