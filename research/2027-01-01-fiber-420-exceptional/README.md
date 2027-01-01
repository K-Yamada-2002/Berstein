# The exact 4.2 marked fiber is exceptionally large relative to almost every height in [4.1,4.218]

Let \(D_q\) denote the left fractional projection of all classical two-sided marked witnesses with Perron height exactly q at index 0 and every height at most q, as in the [full 4.2 marked-fiber theorem](../2027-01-01-fiber-420/README.md). Then

\[
\overline{\dim}_B D_q\le0.358\quad\text{for Lebesgue-a.e. }q\in[4.1,4.218],
\]

whereas \(\dim_H D_{4.2}>0.441\). Thus the marked fiber at exactly 4.2 has larger dimension than this uniform almost-everywhere upper bound by more than 0.083. This is a Lebesgue-a.e. statement in the real height coordinate, **not** a statement with respect to a conditional measure on the spectrum or a claim of continuity, existence of interior or spectrum gaps.

## Uniform necessary outer language

For all these q the full classical witness is ternary: a digit ≥5 already exceeds q, and given digits≤4 the fractional tails are >1/5, so any 4 forces height>4.4>q. Each ternary tail is contained in the invariant interval [1/4,4/5], and in the smaller [5/19,19/24] if needed; height at a digit≤2 is at most 2+2(4/5)=3.6, so the marked digit is exactly 3. Let C be the same fixed compact set of one-sided fractional continued fractions on {1,2,3} avoiding

    1312  2131  1313  3131.

The four bans are reversal invariant. They are necessary for every sequence with all heights ≤4.218. Indeed the exact prior component ceiling check with unrestricted bounded-alphabet exteriors gives lower bounds 497/117 for 1312 and 2131, and 661/153 for 1313 and 3131, each strictly greater than 4.218; the independent matrix guard receipt reports one direct check per word (no extra contexts needed here). Thus both outward arms of **every** classical marked witness at every q in the interval belong to C. In particular,

\[
 D_q\subseteq \{x\in C:\ q-3-x\in C\}.
\]

The prior exact [4.218 ceiling proof](../../theory/verified/2026-12-28-component-refinement/proof.md#6-absolute-ceilings-and-consequences) supplies a negative exponential upper pressure bound at exponent a=679/1000 for the entire outer language C, not just recurrent components of a particular marked witness. To make its covering implication explicit: the positive mesh interpolation operator bounds the true iterates by C0ρ^n times the finite upper vector, with ρ<1. This bounds the sum of denominator-product powers \(E(w)^{-2a}\) over all allowed n-digit words by \(O(ρ^n)\), starting at the empty suffix and denominator ratio 0. For a small scale h, stop each branch at the first denominator product ≥h^{-1/2}; overshoot is at most 4, so each stopped weight is at least \(16^{-a}h^a\), and its cylinder diameter is O(h). Summing over all word lengths bounds the total stopped weight by the convergent sum of the exponential bounds. Thus \(N_h(C)\le C_1 h^{-a}\) (changing interval-cover scale by a constant is harmless). We only use this non-strict upper box estimate; no assumption of exact dimension or slice regularity is required.

The original and independent prior exact ceiling receipts were both freshly re-run for the 4.218 case and reproduced exactly: see `ceiling-replay.json` and `ceiling-independent-replay.json`. The original ratio is `99835098033/100000000000` with minimum strict slack 65696201; the independent ratio is `281006788063155/281474976710656` with minimum strict slack 182767520519. The actual ceiling guard/pressure source is in the previously merged theory directory cited above.

## Dyadic product-cover and Borel–Cantelli proof

For h=2^{-m} cover C by at most C1 h^{-a} closed intervals of diameter h. Their Cartesian product covers C×C by at most \(C_1^2 h^{-2a}\) squares of side h. For a real sum coordinate z let \(M_h(z)\) be the number of these squares whose projection under (x,y)↦x+y contains z. Each square has projected interval of length at most 2h, so by integrating the finite indicator sum,

\[
 \int_{\mathbb R}M_h(z)\,dz\le2C_1^2h^{1-2a}.
\]

The first-coordinate projection of the slice (C×C)∩{x+y=z} is covered by the first-coordinate intervals from those M_h(z) squares, hence its h-covering number is bounded by M_h(z). For any fixed \(\beta>2a-1\), Markov's inequality for nonnegative functions gives

\[
 \lambda\{z:M_h(z)>h^{-\beta}\}\le2C_1^2 h^{1-2a+\beta}.
\]

Since h is dyadic and the exponent is strictly positive, this is summable over m. The Borel–Cantelli lemma gives \(M_h(z)\le h^{-\beta}\) for all sufficiently large dyadic m, for almost every z. Monotonicity of covering numbers extends the same upper box bound to arbitrary intermediate scales. Intersect these full-measure sets over a countable sequence \(\beta\downarrow2a-1\). We obtain upper box dimension ≤2a−1=.358 for almost every real slice z. No independence or measurability of a slice-dimension function is used; only the finite measurable counting functions M_h are integrated.

Finally set z=q−3. The fixed outer inclusion above applies to every q in [4.1,4.218] and translating a null set preserves measure zero. The same .358 upper bound holds for D_q for Lebesgue-almost every q in that interval. The independently checked lower bound .441 at q=4.2 strictly exceeds it, proving the claimed exceptional comparison.
