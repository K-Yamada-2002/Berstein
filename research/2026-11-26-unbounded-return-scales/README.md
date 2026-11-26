# Arbitrarily many independent scales at 4.1

Put \(q=41/10\). If an open interval disjoint from \(L\cap M\)
on one side of \(q\) has near-edge distance \(d\) and width \(w\),
then for every fixed integer \(k\ge1\)
\[
  \frac{w}{d}=O_k\!\left((\log\log(1/d))^{-k}\right)
  \qquad (d\downarrow0).
\]
Equivalently the ratio is little-o of every fixed inverse power of
\(\log\log(1/d)\). For each \(k\), a compact countable set of actual
spectral points of upper box dimension zero suffices to certify
that bound. Neither an interval nor the existence of any gap is
implied. The explicit finite-radius results in [the two-scale
proof](../2026-11-26-relative-log-mesh/README.md) remain unchanged;
the constants here depend on \(k\).

## Producing more fields, not just more words

Let \(F_u\) be the continued-fraction map and let \(T(t)=(9-7t)/(8t+4)\)
be the complementary right tail at the root \(12/3/21\). The two
binary left words 12221 and 1221122 have companion words 22112
and 2212211 on the right, with \(T F_u=F_v T\). Consequently every
positive concatenation of the two left words is matched by the
same concatenation of their right companions. The two left
matrices are
\[
 A=\begin{pmatrix}12&17\\17&24\end{pmatrix},\qquad
 B=\begin{pmatrix}31&74\\44&105\end{pmatrix}.
\]
Both have determinant \(-1\), and
\[
 A^{-1}B=I+N=\begin{pmatrix}4&9\\-1&-2\end{pmatrix},
 \quad N^2=0,\qquad
 \operatorname{tr}(A^2(I+N)^j)=1298+3600j.
\]

Choose a prime \(p>5\) outside the discriminants already used.
Modulo \(p^2\), take any order \(o\) of \(A\) (so \(A^o=I\) and
\(o\) is even) and choose \(j\ge0\) such that
\(1298+3600j\equiv2+p\pmod{p^2}\). Such \(j\) exists because
\(p\) does not divide 3600. The positive word
\(A^2(A^{o-1}B)^j\) has determinant 1 and the desired trace
modulo \(p^2\). For its actual integer trace \(t>2\), this gives
\[
  t^2-4\equiv4p\pmod{p^2}.
\]
The corresponding expanding eigenvalue is a real quadratic
unit with a new odd prime in the square class of its discriminant.
Repeating the construction yields as many square-class independent
discriminants as needed: in any nonempty product of the chosen
classes, the last chosen class contributes its fresh prime to odd
parity. In their compositum one can therefore flip each square
root alone. Applying that automorphism to any multiplicative
relation among the positive expanding units replaces just that
unit by its reciprocal and forces its exponent to vanish. Thus
the positive attracting multipliers \(\lambda_i=\xi_i^{-2}\) are
multiplicatively independent, and their log-sizes
\(a_i=-\log\lambda_i\) are rationally independent.

## Products of scales in the actual spectrum

Take \(k+1\) returns \(U_i\) as above; choose two distinct tails
\(x,y\) in the limit set of the original binary paired returns.
As in the preceding proof, the physical left tails from any
finite concatenation of the \(U_i\) applied to \(x\) and \(y\)
have binary complementary right tails, so their difference
in either order, added to \(q\), is in \(L\cap M\). No noncentral
3 is used. Fix the order of the \(U_i\), vary the \(k+1\) exponents,
and use the resulting distances \(d_{\boldsymbol n}\).
For \(n_i\to\infty\) uniformly from below,
\[
 d_{\boldsymbol n}=c\prod_{i=0}^k\lambda_i^{n_i}
             \left(1+O\!\left(\sum_{i=0}^k\lambda_i^{n_i}\right)\right),
 \qquad c>0 .
\]
Indeed each \(U_i\) is positive, maps the invariant binary tail
interval into itself, and has its repelling fixed point negative.
The cross-ratio formula gives a uniform rescaled derivative
\(g_i+O(\lambda_i^{n_i})\) with \(g_i>0\) smooth on that interval.
Each intermediate input pair lies within
\(O(\lambda_{i+1}^{n_{i+1}})\) of the next attracting fixed point.
Integrate the innermost derivative on \([x,y]\) and then apply
the mean value theorem through the other maps and \(F_{12}\).
The same uniform bounds imply
\(d_{\boldsymbol n}\le C\prod_i\lambda_i^{n_i}\) for all nonnegative
exponents. The number of indices with distance above \(r\) is
\(O((1+|\log r|)^{k+1})\); the paired distances, their two signs
and \(q\) form a compact set of upper box dimension zero.

## Quantitative phase filling with signed steps

Let \(\theta_j=a_j/a_0\) for \(1\le j\le k\). By pigeonholing
\((N+1)^k\) residues into \(N^k\) equal subintervals of the circle,
there are a nonzero vector \(\boldsymbol v\in[-N,N]^k\cap\mathbb Z^k\)
and \(p_0\in\mathbb Z\) such that
\[
 0<s=\left|\sum_{j=1}^k v_j\theta_j-p_0\right|\le N^{-k}.
\]
There is a lower bound \(s\ge c_k e^{-C_k N}\).
Indeed \(z=\exp(p_0 a_0-\sum v_j a_j)-1\) is a nonzero
algebraic integer (subtract 1 from a product of integral units).
Its other conjugates are bounded in absolute value by
\(2\exp(O_k(N))\), because each embedding inverts or fixes each
unit. Its integer norm gives \(|z|\ge c\exp(-C_k N)\).
For large \(N\), the comparison between \(s\) and \(|z|\) is
bounded in both directions by constants.

Write \(J=\lfloor1/s\rfloor\) and choose
\(m_0=\lceil k\log N/\min_i a_i\rceil\).
The exponents \(m_j(\ell)=m_0+JN+\ell v_j\), \(0\le\ell\le J\),
are at least \(m_0\) and at most \(m_0+2JN\). Their residues
\(\sum m_j(\ell)\theta_j\bmod1\) have all circular gaps at most
\(s\): the common shift only rotates the progression of step
\(s\) or \(-s\).

For a target radius \(r=e^{-\tau}\), take
\(N=\lfloor\log\tau/(2C_k+2)\rfloor\). Then all the \(m_j\)
above are \(o(\tau)\). Choose one residue, then the free first
exponent \(n_0\), so that
\[
 \left| n_0 a_0+\sum m_j a_j-(\tau+\log c)\right|\le a_0 N^{-k}.
\]
The chosen \(n_0\) is positive of order \(\tau\); the rescaled
derivative errors are \(O_k(N^{-k})\). Thus on each side one of
the constructed spectral distances is within \(O_k(N^{-k})\)
of the target in logarithmic distance. Choosing a radius just
inside any purported gap wider than this logarithmic error gives
the asserted bound. To obtain little-o for exponent \(k\), use
the theorem with \(k+1\).

**Reproduction.** Run **python3 -B verify.py** and **node audit.mjs**.
The two modular checks use the actual order and a group cardinality,
respectively. Each demonstrates six new prime valuations without
expanding the enormous positive words. They check finite algebra;
the norm and mesh proof is analytic. No interval registry, figure,
upstream or Lean change.


## A power of the single logarithm via Matveev

The elementary method above is independent of transcendence
estimates. If one uses [Matveev, Izv. Math. 64 (2000),
Corollary 2.3](https://www.mathnet.ru/eng/im314), the conclusion
can be strengthened to \(w/d=O((\log(1/d))^{-\eta})\) for some
effective \(\eta>0\). Already the original two units suffice:
use \(\xi_1^4,\xi_2^4\) in the fixed real biquadratic field.
The logarithmic form \(p a_0-v a_1\) is nonzero by independence;
its integer coefficients are \(O(N)\), while the degree and
logarithmic heights are fixed. The cited lower bound on the
logarithm of its absolute value is therefore \(-C\log(eN)\)
with an effective fixed \(C\ge1\). In the one-dimensional mesh
proof, \(s\ge cN^{-C}\) replaces the norm bound. Thus the shifted
exponents are \(O(N^{C+1})\); choose
\(N=\lfloor\tau^{1/(2(C+1))}\rfloor\), where
\(\tau=\log(1/r)\). They are then \(o(\tau)\), and the same
distortion and nearest-residue estimates give exponent
\(\eta=1/(2(C+1))\). This is an effective asymptotic
corollary, not a competitive numerical constant at accessible
radii, and still not an interval or a gap existence result.
