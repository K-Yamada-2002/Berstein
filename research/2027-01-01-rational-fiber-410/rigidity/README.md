# Rigidity of literal paired-return transfer

Let `A(w)` be the unimodular matrix of the fractional continued-fraction map associated with a nonempty positive-digit word `w`. Let `H` be a nonzero invertible real two-tail residual. Suppose two paired returns `(u_i,v_i)`, `i=1,2`, satisfy

    A(u_i)^T H A(v_i)=epsilon_i H,   epsilon_i in {+1,-1}.

Assume the left maps are strictly positive matrices and have distinct positive attracting fixed points. For example this holds whenever both words have length at least two and their images of the invariant interval J=[5/19,19/24] are disjoint. Then **every real matrix H'**, singular or not, satisfying the same two literal identities with independently chosen signs `epsilon'_i`, is a scalar multiple of H. If H' != 0 the signs necessarily coincide.

Proof. Write `U_i=A(u_i)`, `V_i=A(v_i)` and `B=H^{-1}H'`. The two identities imply

    V_i^{-1} B V_i = (epsilon'_i/epsilon_i) B.

Thus B commutes with `V_i^2` for both i. Each V_i is a positive matrix when its word has length at least two; for a one-digit word it is nonnegative with positive square. In either case it has two distinct real eigenvalues with distinct squares (positive discriminant and positive trace). The matrices `V_1` and `V_2` do not commute: otherwise their inverse conjugates `U_i^T` would commute, hence the `U_i` would commute. Commuting U_i share their unique positive eigenline by positivity, contradicting the distinct projective fixed points. The squares `V_1^2` and `V_2^2` therefore do not commute either: every V_i is an affine linear polynomial in V_i^2 by Cayley-Hamilton and nonzero trace. In the eigenbasis of V_1^2, B is diagonal. If B is not scalar, it has two distinct real eigenvalues, so commuting with B would force V_2^2 diagonal in that same basis. That would make the squares commute, contradiction. Hence B is scalar, and H'=cH. QED.

For the concrete ternary continued-fraction constructions, J is invariant under all three maps, as is verified by the endpoint inequalities. Nonempty periodic left values lie in their respective complete loop cylinders (iteration of the corresponding positive matrix converges to the positive fixed point). Therefore two disjoint left cylinders give the required fixed-point distinction.

## Consequence for rational-level transfer

For reduced rational t=p/n, the primitive residual matrix of any finite pair of stems is

    H = C_u^T [[0,n],[n,3n-p]] C_v,

with |det H| = n^2. Unimodular multiplication preserves integral content, so H is primitive. If a second rational level t'=p'/n' admits the very same two literal paired returns preserving H', and one of the original left return families is separated, the preceding rigidity proves H'=±H, whence n'=n. This is stronger than the sufficient transfer test via equal residual/suffix state: merely seeking unequal residuals that support the *same separated pair* cannot evade the denominator obstruction. The statement also applies after a consistent swap of the two arms by transposing the second residual. It does not rule out reuse of a single return, distinct paired words, common subword patterns, or transfer of a different geometric covering method; no classical spectral-gap or interval claim follows.

`audit_rigidity.py` independently computes exact row ranks of the four-by-four homogeneous systems for every sign combination using the first two distinct paired return words in each supplied literal certificate. It checks the form itself is preserved, primitive, that the left loop images are separated, that the right squares do not commute, and that only the matching sign choice can have a nonzero solution. This is an exact test for each literal certificate, not the proof of the general algebraic lemma above.
