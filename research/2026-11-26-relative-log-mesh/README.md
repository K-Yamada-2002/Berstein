# Relative gaps at 4.1 are asymptotically sublinear

Put \(q=41/10\). There is a compact, **countable** set \(E\subset L\cap M\)
with sole accumulation point \(q\) and upper box dimension zero, such
that on each side
\[
\inf_{s>0:\ q\pm s\in E}|\log(s/r)|
  =O\!\left(\frac1{\log\log(1/r)}\right)\qquad(r\downarrow0).
\]
Consequently, if an open gap on either side near \(q\) has near edge
distance \(d\) and width \(w\), then \(w/d=O(1/\log\log(1/d))\).
In particular \(w/d\to0\). This says nothing about whether gaps
actually occur or whether a whole neighborhood is an interval.
The earlier finite mesh with explicit constant 0.0032 has a
different advantage: it applies at a specified radius \(10^{-7}\).

## Two returns, not one finer sampling

Use two of the synchronized binary returns already classified in
[the exact witness calculation](../2026-11-24-near-4p1/binary-exact-fiber.md).
Write \(F_w\) for the continued-fraction map. At the root \(12/3/21\),
the two residual tails satisfy \(v=T(u)=(9-7u)/(8u+4)\). For
\[
(P_1,Q_1)=(12221,22112),\qquad (P_2,Q_2)=(1221122,2212211)
\]
we have \(T F_{P_i}=F_{Q_i} T\) projectively. The exact replay
scripts verify these identities independently. Let \(U_i=F_{P_i}^2\),
\(X\) the limit set of the two \(U_i\), and \(C=F_{12}(X)\).
For every \(x\in C\) the complementary tail \(11/10-x\) is binary:
for any infinite concatenation of the left doubled blocks, match
the right doubled blocks and pass to the limit in the conjugacy.
For the finite-to-infinite step, one may start from the periodic
solution for the first block (verified by the conjugacy and the
positive fixed point in \(J=[1/3,3/4]\)) and use uniform contraction
of all binary maps on \(J\). Thus \(q+(C-C)\subset L\cap M\):
splice the left tail from one witness with the complementary
right tail from another. Only the center digit is 3. Other heights
are at most 3.6, whereas the marked height is at least \(3+2/3\).
Long repeated pieces separated by 2s approximate the marked value
by periodic maxima, so both spectra are obtained.

The expanding eigenvalues of the single left blocks are
\(\xi_1=18+5\sqrt{13}\) and \(\xi_2=68+5\sqrt{185}\), of norm \(-1\).
The attracting derivatives of the squared blocks are
\(\lambda=\xi_1^{-4}\), \(\mu=\xi_2^{-4}\). If a nonzero positive
power of one derivative equals a power of the other, their common
value lies in the intersection of two distinct quadratic fields,
namely \(\mathbb Q\). A positive rational algebraic unit must be 1,
a contradiction.

Take \(x_1,x_2\) the attracting fixed points of \(U_1,U_2\), respectively.
They are distinct because the first differing digit of their periodic
tails separates disjoint cylinders in \(J\). Keep the order of the
blocks fixed and use the actual distances
\[
 d_{n,m}=\left|F_{12}U_1^n U_2^m(x_1)
                     -F_{12}U_1^n U_2^m(x_2)\right|>0 .
\]
Then \(E=\{q\}\cup\{q\pm d_{n,m}:n,m\ge0\}\) lies in \(L\cap M\).
All maps preserve \(J\). The other fixed point of each \(U_i\) is
negative (the product of the two roots is \(-b/c\) for its positive
matrix), so the real cross ratio with these fixed points has no pole
on \(J\). In this coordinate \(U_i^k\) multiplies by its attracting
derivative to power \(k\). Inverting gives, on \(J\), a uniform
derivative asymptotic \((U_i^k)'(x)=\lambda_i^k(g_i(x)+O(\lambda_i^k))\)
where \(g_i\) is positive and smooth. For \(i=2\), integration gives
\(U_2^m(x_1)-U_2^m(x_2)=\mu^m(D+O(\mu^m))\) with \(D\ne0\).
The two arguments of \(U_1^n\) are within \(O(\mu^m)\) of \(x_2\);
the two arguments of \(F_{12}\) are within \(O(\lambda^n)\) of \(x_1\).
The mean value theorem therefore gives, with \(c>0\),
\[
 d_{n,m}=c\lambda^n\mu^m(1+O(\lambda^n+\mu^m)).
\]
The global bound \(d_{n,m}\le C_0\lambda^n\mu^m\) includes small
\(n\) or \(m\), by the uniform derivative bound separately.
Hence all but \(O((1+|\log r|)^2)\) of the indexed points lie
within distance \(r\) of \(q\). This proves compactness, the
accumulation claim, and upper box dimension zero.

## An elementary quantitative mesh

Let \(a=-\log\lambda\), \(b=-\log\mu\), and \(\theta=b/a\).
For any sufficiently large integer \(N\), Dirichlet's pigeonhole
argument gives \(1\le k\le N\) and an integer \(p\ge0\) with
\(s=|k\theta-p|\le1/N\). There is also an elementary lower bound
\(s\ge c_1 e^{-6bN}\). To see this, the nonzero number
\[
z=(\xi_1^4)^p(\xi_2^4)^{-k}-1
\]
is an algebraic integer in the biquadratic field. Each of its other
three conjugates is at most \(2e^{pa+kb}\) in absolute value,
because the individual conjugates of \(\xi_i^4\) are its reciprocals.
Thus \(|z|\ge 2^{-3}e^{-3(pa+kb)}\) by its nonzero integer norm.
For \(N>a\), \(|pa-kb|\le a/N<1\); the mean value theorem gives
\(a s\ge |z|/e\), and \(pa+kb\le 2bN+1\). This proves the bound.

The residues of \(jk\theta\) modulo one for
\(0\le j\le\lfloor1/s\rfloor\) have all circular gaps at most \(s\).
Adding the same integer \(m_0\) to the exponents \(jk\) just rotates
this mesh. Set \(m_0=\lceil (\log N)/b\rceil\), so that
\(\mu^{m_0}\le1/N\). For any large \(\tau\), set
\(N=\lfloor\log\tau/(12b+2)\rfloor\). All these exponents \(m\)
are \(O(N e^{6bN})=o(\tau)\). Choose one to approximate the
residue of \((\tau+\log c)/a\), then an integer \(n\) so that
\(|na+mb-(\tau+\log c)|\le a/N\).
This \(n\) is positive and of order \(\tau\), so the uniform
distortion above is \(O(1/N)\). It follows that
\(|\log(d_{n,m}/e^{-\tau})|=O(1/N)\), which is the claimed estimate.
If an interval outside \(q\) has near edge \(d\) and log-relative
width larger than a sufficiently large constant times this bound,
choose a test radius just inside it, comparable to \(d\), with
both endpoints farther than the error in logarithmic distance.
A point of \(E\) lies inside it. This proves the gap corollary.

Run **python3 -B verify.py** and **node audit.mjs** to check the
finite algebraic facts. The norm, distortion and density arguments
are analytic, not a finite grid certificate. No upstream, interval
registry, figure or Lean changes.

## Explicit comparison at smaller radii

There is also an explicit bound **w/d ≤ 0.0017** for gaps wholly
inside one side of the radius **10⁻³³** neighborhood. This halves
the old 0.0032 constant in that much smaller window. It works by
placing seven phase-shifted copies of the old annular mesh, not by
further random term selection.

Start with the pinned old cap-2 seed pairs and old ternary return
of multiplier λ₀ = (199 + 60√11)⁻². Outside those returns, insert
zero, one or two of the doubled binary block pairs above. The two
physical maps (with the right tail reflected) coincide. Inserting
at position 2 leaves the ten old bans respected: all contain a 3,
every inserted digit is binary, and the first four digits *after*
the insertion are binary for every old seed and old return count.
For the latter check only counts 0, 1, 2 are needed, since the
old blocks are longer than each ban. The mark is the only 3 near
the central excision; all other 3-windows satisfy the old <4.098
bound, independently replayed. The all-2 cap remains legal.

After n≥1 old returns, both reflected physical tails are within
10⁻⁸ of the old attracting fixed point α. Each outer binary
prefix map T changes the old normalized signed distance by T′(α)
up to a factor 1±10⁻⁷. Together with the two old cross-ratio
denominators, the total relative error is at most 1.1×10⁻⁷.
The exact certificates sort the new normalized distances into
overlapping copies of the old annulus, using an integer shift
of the old return count for each retained seed. No shift requires
fewer than one old return at layer 5. Consecutive distances in
the certified nominal order have next/previous < 1.0017 even
after the error allowance. Even if a descending step reorders
two points, every upward crossing of a test radius is bounded
by that factor. The spans of adjacent layers overlap and reach
past 10⁻³³, so a gap wider than 0.0017 times its near-edge
distance would contain an actual constructed value.

From this directory, use the old compressed data file unchanged:

    seeds=../2026-11-24-near-4p1/relative-mesh-refined.json.gz
    node phase.mjs "$seeds" 2
    python3 -B audit-phase.py "$seeds"

The Node replay uses directed BigInt arithmetic. The second replay
uses rational brackets and can use floating point to *nominate*
shifts, but each accepted point and every final comparison are
exact, so missing a candidate cannot create a spurious proof.
Both independently use 38,531 minus and 38,321 plus distances.
