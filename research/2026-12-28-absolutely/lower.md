# One marker produces a set of positive lower densities

Fix $A=4$. A cell $P=[a,a+h]\subset[4,5]$ of small length $h$
comes with a fixed word $W=U^{\rm rev}\,i\,V$ satisfying

* $c h\le\ell_U,\ell_V\le C h$,
* for **all** bilateral exteriors on $1,2,3,4$, the marked
  center has height in $[a+\delta h,a+(1-\delta)h]$,
* at every other position of $W$ the height is at most the
  **minimum** central height over all exteriors minus $\delta h$.

Here $c,\delta>0$ and $C$ are fixed. The slightly stronger last
condition can be arranged by shrinking two cylinders by a fixed
factor after a single maximum has been secured. Heights outside
$W$ are not part of its test. Write
$$
 \pi(y)=a+hy,\quad
 F(x,z)=\frac{i+F_U(x)+F_V(z)-a}{h}=f(x)+g(z).
$$
The two functions have first derivatives bounded above and away
from zero in absolute value, and bounded second derivatives.
On the full square $[0,1]^2$ the scaled output is bounded,
and on actual infinite tails it stays in $[\delta,1-\delta]$.
All constants below may depend on the original fixed bounds.

Our goal is a compact subset of $P$, of relative length bounded
below, on which
$$
 \begin{split}
 &\min\{\nu([x-r,x]),\nu([x,x+r])\}\ \ge\
                c' h^{2d(a)-1} r\\
 &\hspace{20mm} \text{for all }0<r\le c'' h .                \tag{11}
 \end{split}
$$
The construction controls the number of discarded cells by depth.
This last property will let us restart inside the discarded cells.


## 1. Pressure contributed by safe continuations

Let $\phi$ be nonnegative, smooth, supported on $[-1,1]$ with
integral 1. At integer $N$ put $q=2^{-N}$ and $M=16N$. For
$u\in P$, take the finite distribution
$$
 \sigma_{u,M}= F_*(\mu_{u,M}^{++}\otimes\mu_{u,M}^{++}).
$$
We claim that for all sufficiently large $N$ and $y\in[0,1]$
$$
 \nu([u,u+4hq])\ \ge\
       c_1 h^{2d(a)}q\,(\phi_{2^N}*\sigma_{u,M})(y),
                 \qquad u=\pi(y-2q),                         \tag{12}
$$
when the test interval is inside $P$. We also use this formula
when the argument $y$ is chosen to put either end of the test
interval at a specified point.

To see this, select pairs of length-$M$ words in the two safe
families at $u$ with scaled output within $q$ of $y$.
Extend $W$ outward by them, reversing the left one. Reversal preserves $++$ safety. All sites
other than the designated center are $\le u$ for every exterior.
Indeed the new words are safe by definition. For the old word,
the minimum central height is at most $\pi(y+q)+O(h2^{-M})$
by a selected pair with infinite exteriors, and the strict
margin $\delta h$ dominates $4hq$ for $N$ large. With any
exterior, the resulting central height is strictly between
$u$ and $u+4hq$, by the same truncation bound. An empty
selection needs no argument.

The total $\ell^{d(u)}$ weight $p_*$ of these extended words is
at least a constant times the right hand expression in (12),
by the two joins, $\ell_W\asymp h^2$ and the supremum of
$\phi$. Here $h^{2d(u)}\asymp h^{2d(a)}$ by (4) of
[words.md](words.md). In the other direction
$p_*\ll h^{2d(a)}q^D$ by freezing one arm and using (2) on
the other with the uniform derivative lower bound. All extended
word lengths equal $l=O(1+|\log h|+N)$ since the fixed prefixes
have scale comparable with $h$. Thus $p_* l$ tends to zero
uniformly as $N$ grows.

For clarity we give the
[readable marker argument](../../theory/verified/marker-pressure-lower.md#1-a-general-insertion-principle)
in this alphabet. Take arbitrary concatenations of pairs of a
nonempty safe word at $u$ and one selected extended marker, and
complete by all 2s. Every height is $\le u+4hq$. Precisely the
marked centers have height $>u$. Since their offsets and marker
lengths are fixed, they determine the parsing, even if the number
of pairs is unspecified. With exponent $d(u)$ and a length penalty
$e^{-z k}$ for length $k$, the sum over safe words is at least
$c/z$ for small $z>0$ by the lower mass in
[Section 5](words.md#5-other-end-conditions-including-safe-words).
The sum over markers is $p_* e^{-zl}$. The total generating series
therefore dominates the sum of positive powers of
$4^{-2d(u)}(c/z)p_* e^{-zl}$. It diverges at $z=c_2p_*$
for a small fixed $c_2>0$ when $p_*>0$ and $p_* l$ is small.
Thus pressure at exponent $d(u)$ for the higher cap is at least
$c_2p_*$. The slope bound $\log C_A$ gives (12).


## 2. A common coarse lower bound

Choose a large fixed $n_0$, and $m_0=16n_0$. Put
$$
                g_0=\phi_{2^{n_0}}*\sigma_{a,m_0}.
$$
Its integral is bounded below by a positive constant, using
the lower safe mass, and its support lies in $[\delta/2,1-\delta/2]$
for large $n_0$, since the atom positions differ from infinite
outputs by $O(2^{-m_0})$. Its $L^p$ norm is bounded uniformly in
$n_0$ for the $p>1$ of [upper.md](upper.md). Indeed telescope
with $\psi=\phi-\phi_{1/2}$ and apply (9) with constant cap $a$,
the two smooth maps and safe tails. The same interpolation works
at all $n\le n_0$ since $m_0\ge16n$. Thus
$$
                  |\{g_0\ge 2c_3\}|\ge c_4>0                 \tag{13}
$$
for fixed $c_3,c_4$ by Hölder's inequality.

For all $u\in P$, $N\ge4n_0$, we have the simultaneous lower bound
$$
 (\phi_{2^{n_0}}*\sigma_{u,16N})(y)
                  \ge c_5 g_0(y)-C_5 2^{-14n_0}.             \tag{14}
$$
Indeed use the two $++$ words at $a$ as prefixes of length $m_0$
and append any two $++$ words of length $16N-m_0$ at $u$.
Safe concatenation holds, distinct pairs stay distinct and the
weight of each prefix at $d(u)$ is at least half its weight at
$d(a)$ once $h$ is sufficiently small given $n_0$, since
$m_0|d(u)-d(a)|\le C m_0 h^D$. The remaining total weights
have a uniform lower bound and the two joins cost a bounded factor.
The nonnegative kernel permits restriction to this collection.
The $O(2^{-m_0})$ displacement and the kernel derivative bound
give the error displayed. Constants are independent of $n_0$
provided the size of $P$ is chosen afterwards.

## 3. A dyadic rejection rule

Apply (9) in its rescaled form with the two maps above, the
$++$ measures, $K=5$, $i=0$, $\pi$ as above and
$\psi=\phi-\phi_{1/2}$. For each level $n>n_0$ let $E_n(C)$ be
the indicated supremum on a closed level-$n$ cell $C\subset[0,1]$,
including the allowed displacement of the evaluation point.
We have $\sum_C |C|E_n(C)\le C_6 2^{-\gamma n}$.
Choose fixed $c_6>0$ with $\sum_{j\ge1}c_6 j^{-2}<c_3c_5/4$.
Call a cell bad at its own level $n>n_0$ if
$$
                        E_n(C)>c_6/(n-n_0)^2 .
$$
The sum of lengths of all such cells at level $n$ is
$O((n-n_0)^2 2^{-\gamma n})$.

Start testing at level $l_0=4n_0$. Reject cells there unless
$g_0\ge c_3$ throughout the cell and none of their ancestors
from levels $n_0+1$ to $l_0$ inclusive is bad. At each further
level reject a still surviving address if its next cell is bad.
Use closed address cells for pointwise tests and allow either
address for a dyadic point. The union of surviving cells at each
depth is compact and nested. For $n_0$ large, at least $c_4/2$
of the initial length survives forever. Indeed
$\|g'_0\|_\infty\ll2^{2n_0}$, so every initial cell meeting
$\{g_0\ge2c_3\}$ passes the first test, and the total bad lengths
over $n>n_0$ are $<c_4/2$. Consequently for the first-rejected
cells $B$ in the unit coordinates we have
$$
          \sum_B |B|^{s_*}\le\theta<1
               \quad\text{for some }0<s_*<1.                \tag{15}
$$
Indeed at exponent 1 the sum is $\le1-c_4/2$. Above $l_0$ the
exponential tail gives uniform continuity of the sum at 1,
and $l_0$ has now been fixed. Scale back affinely to $P$.


## 4. All small scales at each surviving point

Take a surviving address with point $y_0$. For $N\ge l_0$,
$q=2^{-N}$, apply (12) with $y=y_0+2q$ and $y=y_0-2q$,
so $u$ equals $\pi(y_0)$ and $\pi(y_0-4q)$ respectively.
These choices are interior for large $n_0$ by the support of $g_0$.
For either choice telescope at that same $u,16N$, from $n_0$
through $N$. The coarse term is $\ge c_5 c_3-O(2^{-14n_0})-O(2^{-2n_0})$
by (14) and the derivative bound on $g_0$. The absolute sum of
the other terms is at most $c_3 c_5/4$ since
$|u-\pi(y_0)|\le4q$ and $|y-y_0|\le2q$, permitted at each level
$n\le N$ of the test. Thus the convolution in (12) is bounded
below by $c_5 c_3/2$. This proves (11) for $r=4hq$.
Rounding down to the next such radius and using monotonicity
gives (11) with fixed positive constants for all smaller radii.
In particular the estimates are one-sided and pointwise, without
a differentiability hypothesis at the surviving point.
