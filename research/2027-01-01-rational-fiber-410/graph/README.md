# A finite matched-state graph pressure theorem (not just a discovery diagnostic)

## Statement

Let the finite directed graph have vertices `(H,l,r)` with invertible real 2x2 residual H and two suffix states for the same ordinary digit language. Every arc advances a single arm by one digit, legally updates that suffix state, and updates H by left-transpose or right matrix multiplication, up to sign. At each vertex the outgoing arcs advance **the same arm**, with pairwise distinct digits. Every vertex has a successor. Fix one vertex with literal entrance stems `u,v` and residual `H_0=C_u^T H_t C_v`, up to sign, for a reduced rational `t`. The vertex matrices belong to a finite set. The fractional tail maps are `T_d(x)=1/(d+x)`, `d=1,2,3`, and `J=[5/19,19/24]` is invariant under all of them. Their images of J are pairwise strictly separated. Assume each reachable suffix state permits a finite legal pad followed by all 2s. The entrance stems begin with two binary digits, the ordinary noncentral cap is G, and the full entrance rectangle lies strictly in (G,4.52173).

Compress deterministic chains between branching vertices, retaining the initial vertex even if it has only one successor (assume each such chain ends at a retained vertex). For each compressed edge e:i→j with left word a_e (possibly empty), write

    m_e = inf_{x in J} |C_{a_e}'(x)| = 576/(19 c_e+24 d_e)^2,

where `c_e,d_e` are the bottom row of its matrix. If a_e is empty, m_e=1. Let s>0, Q>0 and finite positive integer data `v_i,z_e` satisfy

    z_e / Q ≤ m_e^s,     Σ_{e:i→j} z_e v_j > Q v_i  (every i).

Then the left physical tail set K produced by infinite graph paths has

    dim_H K > s,     t+(K−K) ⊂ S ⊂ L_3∩M_3.

This is a direct finite exact certificate: no spectral radius approximation, unproved pressure formula, or literal exponential first-return enumeration is needed.

## Proof of the path and spectrum statements

Along an infinite raw path, both arms necessarily advance indefinitely. Otherwise a repeated state is reached while only one arm advances. Invertibility of H then forces a nonempty positive-digit CF product to be ±I, impossible. The same argument gives a uniform bound on the number of consecutive one-arm raw steps, by finiteness of the graph. Infinite paths therefore determine continuous left and right tails in J. After raw prefixes a,b, the remaining tails X,Y satisfy

    (T_a(X),1) H_0 (T_b(Y),1)^T
      = ±(X,1) H_k (Y,1)^T / ((c_a X+d_a)(c_b Y+d_b)).

The numerator is uniformly bounded (finite state matrices and J), whereas both denominators grow without bound. This proves the exact residual equation at the root. After the physical stems, the two tails sum to t−3, so their projections satisfy R=t−3−K. Independent paths for the two arms may be mixed: they obey the ordinary language, the full stem rectangle ensures the center strictly dominates the ordinary guard, and the other positions have height≤G (or <4 for digits≤2). Padding each arm at any raw cut by its certified legal pad and all 2s gives a strict finite-defect maximum. The established ordinary support closure/repetition argument places each limiting mixed value in S and L. Thus the stated set inclusion follows, with the same guard/sign/finite-defect obligations as the earlier literal return proofs.

## Uniform separation of diverging graph choices

Let g>0 be the minimum gap between different T_d(J), positive by direct endpoint calculation. At a raw vertex all outgoing choices advance the same arm by distinct digits. If it is the left arm, the projected left values of different choices differ by at least g. If it is the right arm, the two right values differ by at least g, and their left values are related by the state's residual:

    x(y)=−(c y+d)/(a y+b),  H=[[a,b],[c,d]].

The denominator is nonzero for any feasible pair because otherwise invertibility forbids a zero numerator too. The exact two-point relation is

    |x(y)−x(y')| = |det H| |y−y'| / |(a y+b)(a y'+b)|
                 ≥ |det H| g/(|a|+|b|)^2.

Here |a|+|b|>0, and y,y'∈J⊂(0,1). This estimate holds even if the pole separates two feasible components. Taking the minimum over the finite states gives a uniform δ>0 for the separation of distinct outgoing choices in the left projection, **including right-only choices with identical empty left maps**. A compressed edge's first digit is exactly one such outgoing choice. Thus compression of deterministic chains does not alter this separation at retained vertices.

## Mass-distribution proof of the pressure bound

Use the transition probability

    p_e = z_e v_j / Σ_{e':i→j'} z_{e'} v_{j'}.

The finite pressure inequalities have strict slack. Choose θ<1 sufficiently close to one so that multiplying every z_e by θ preserves all strict row inequalities. By continuity and the finite number of edges choose s'>s such that θ z_e/Q≤m_e^{s'} for all e. (This also holds for identity left edges with m_e=1.) The probabilities do not change under the common scaling θ. Hence for every edge path from i_0 to i_k,

    mass(path) ≤ (v_{i_k}/v_{i_0}) Π_e m_e^{s'}.

The path probability measure is pushed to the left tail set. For 0<r<1, stop each infinite path at the first compressed-edge prefix with product P=Π m_e≤r. Such a stop exists: left words grow indefinitely; each nonempty left word has m_e≤1/(1+5/19)^2<1, and there are no arbitrarily long sequences of right-only edges in the finite graph. Distinct stopping paths cannot be prefixes of one another. Their common prefix has product>r, and at the first divergent retained vertex the previous separation argument supplies a gap of at least δ in the state left coordinates. The common left prefix is a composition of maps carrying J into itself, each having absolute derivative at least m_e on J. The left values therefore differ by at least δr. This applies to **any** points in the distinct stopping subsets. The mass of each stopping subset is at most (max_i v_i/min_i v_i)r^{s'}, and an interval of diameter 2r can meet at most 1+2/δ such subsets by separation (select one point from each intersection). The left pushforward measure satisfies the mass-distribution bound, proving dim_H≥s'>s. The initial physical stem is bi-Lipschitz on J, so physical K has the same dimension.

This argument is deliberately not based on disjointness of the *entire* left intervals of compressed edges. Right-only branches may have coincident interval hulls; it is their actual feasible projections which are separated by the invertible matched residual. Nor does it assert that a graph-pressure upper bound is valid or that K−K contains an interval.

## Reproduction

`graph_pressure.py` discovers a vector using a sparse numerical eigenvector, then checks every integer inequality before writing a receipt. The independent `audit_core.py` (adapted from the prior exact graph diagnostic) reconstructs the reverse matrix products, checks every raw edge and suffix update, strongly connected graph and every compressed path, legal padding, full entrance guard, and every exact derivative-weight and strict pressure inequality. Its standard-library-only replay, together with the theorem above, verifies the dimension lower bound independently of numerical eigenvector discovery. No completeness claim or trust in the discovery-side hull approximations is needed for the lower bound: the certified graph is simply a finite legal subset, and every retained arc/guard/pressure inequality is checked from exact data.
