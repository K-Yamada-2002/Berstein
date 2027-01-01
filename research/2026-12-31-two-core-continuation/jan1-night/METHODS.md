# Reusable mathematical lemmas

## 1. Rooted reverse shape enclosure

Let G be the finite activated graph of allowed digit transitions and let its two initial vertices carry the physical shapes 8/13 and 10/13. An edge labelled d acts on the reversed denominator shape by f_d(r)=1/(d+r). Every finite physical shape is generated from one of these seeds by a legal rooted word.

For a target vertex v, closed box B and depth k, define an outer support recursively:

* Include the singleton seed if v is an initial vertex and its seed lies in B.
* If k=0, include B intersected with [0,1].
* Otherwise, for every incoming edge u --d--> v, intersect the image f_d([0,1]) with B, apply f_d^(-1) to that interval, recurse at u with depth k-1, and map the resulting union forward by f_d.

Take the **union**, not convex hull, of all these closed pieces. An induction on the shorter of the rooted path length and k proves that every admissible finite rooted shape in B is retained. Crucially, retaining seed singletons at *every* recursion depth avoids accidentally removing histories shorter than k. The independent implementation instead composes integer Möbius matrices of suffix words and directly intersects their images with B.

For the exceptional source pair, the fixed suffix matters: the left source follows state 17 by one digit 1; the right follows state 24 (live residual 112) by digits 113. The proof first includes those known suffix maps in the composition. Generic stage7 source contexts use all activated vertices that can enter the actual old hand and alert trigger. The outer support intentionally may contain physical shapes with incompatible root tags; a later necessary-condition check can remove such pairs.

## 2. Integer width arithmetic

Let a finite CF cylinder be the image of a tail interval [m,H] under its continuant matrix. Its denominator at tail t is q+p t, where p and q are coprime positive integers and p/q is the reversed denominator shape. The determinant is ±1; therefore the physical cylinder width is

    |F(H)-F(m)| = (H-m)/((q+p m)(q+p H))
                 = C(r;m,H)/q²,
    C(r;m,H) = H/(1+r H) - m/(1+r m),    r=p/q.

For positive r and H>m, C increases with H, decreases with m and decreases with r. Thus rectangular parameter and extrema enclosures bound C by corner evaluations. For an opposite-arm pair with width ratio R=w_right/w_left, if the left support is a singleton rational a=p/q and the right shape belongs to U, then

    q_right² = q² C_right/C_left/R.

An outward rational enclosure of the RHS bounds the possible integer denominator q_right. If none lies in it, the singleton component is impossible. If integers remain, enumerate all reduced numerator/denominator pairs in the right shape support; reject those outside the union, not rooted at a compatible initial seed/parity, or violating the exact width-ratio inequality. This is a necessary-condition elimination and does not assert that any surviving pair is physically attainable.

Eight local leaves have left shape exactly 111/160. Independent checking proves that q_right≤304 produces R above its prescribed upper bound, whereas q_right≥305 produces R below its lower bound. This is a strict exclusion for all possible physical finite histories in those leaves.

## 3. Pointwise moving donor union

Let P be a closed source parameter box. For every p∈P, suppose a legal donor band B_i(p) is a closed interval [a_i(p),b_i(p)], and the old rank allowance, all touched ratio bins and positive integer weight increase have already been verified for that donor. For an ordered finite sequence of bands, if the inequalities

    a_(i+1)(p) ≤ b_i(p),    a_i(p) ≤ b_(i+1)(p)

hold for every p∈P, their union is connected at each p. If the first and last bands contain or straddle the required moving target endpoints (or the corresponding fixed residual endpoints), this connected union contains the target interval pointwise. One does NOT require every donor band to have a common intersection across all p. The exact replay checks each overlap edge and both end conditions independently; incomplete chains provide only partial cover.

Normalized Möbius endpoints share the same source shape r and tail-chart extrema m,H. In their difference, common factors and cross-products cancel; the remaining denominator has known sign. Weighted endpoint interpolation can be compared by putting its rational terms over a common denominator. On r∈[a,b], if the denominator polynomial has strictly positive Bernstein coefficients and numerator coefficients are N_i, denominator coefficients D_i at the same degree, then min_i N_i/D_i ≤ N(r)/D(r) ≤ max_i N_i/D_i. This follows because the Bernstein basis functions are nonnegative and the quotient is a weighted average of coefficient ratios. The direct polynomial form was independently compared against ordinary-power-to-Bernstein conversion and exact rational sample evaluations.

The donor proof uses the fixed previous rank table and the actual activated monitor. A changed word is accepted only if legal, if its integer edge-weight sum strictly increases relative to the removed suffix, and if each rank cell touched by its full ratio enclosure is within the true residual allowance. This preserves the existing restart argument; it does not assert a stronger rank policy.

## 4. Why the remaining obstruction is not yet identified as a spectral gap

The generic stage7 finite physical point tests verify source compatibility of a candidate normalized target, not its realization by an infinite tail. A safe direct donor at one point confirms that the local rank table has a way forward at that physical parameter, but says nothing about nearby shapes unless a uniform box certificate is given. Conversely, a failure of the tested donor enumeration, or a remaining conditional target width, is not an exclusion from L or M. The frozen 531-flag continuation and certified endpoint therefore remain unchanged.
