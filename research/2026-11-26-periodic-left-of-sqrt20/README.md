# A periodic sequence of Markov and Lagrange values approaching √20 from below

There is no gap immediately adjacent to √20 on the left. This does
not identify the left endpoint of the connected component containing
√20. In particular it does not extend the verified interval.

For n≥1 take the ternary period (3121)^n 3221. It avoids 313.
Put s=√5 and r=9+4s, and set

    A = 29/2 + 259/(8s),    B = 29/2 − 259/(8s),
    u_n = 21/40 if n is even, 29/40 otherwise,
    T_n = A r^n + B r^(−n),
    C_n = (A r^n − B r^(−n))/(2s) + u_n.

The height is h_n=√(T_n²−4)/C_n. Both T_n and C_n are integers.
The first five pairs are (520,117), (9331,2087), (167438,37441),
(3004553,671839), and (53914516,12055653). The marked height
h_n lies in L₃∩M₃, increases strictly, and has the asymptotics

    √20 − h_n = (20u_n/A) r^(−n) + O(r^(−2n)).

## Finding the exact maximum within each period

Use the digit matrix [[a,1],[1,0]]. The product for the forward
period starting at any center is [[a,b],[c,d]] of determinant 1.
Its positive fixed point is the right complete quotient and its
negative fixed point is minus the left tail. Indeed the latter
follows by reversing the period (matrix transpose), and taking
the negative reciprocal of its positive fixed point. Thus the
height is the difference of the two roots of cX²+(d−a)X−b:
√((a+d)²−4)/c. The trace is constant under rotation. It remains
to minimize c at a digit 3. Centers 1 and 2 are at most 3.6,
whereas a 3 from 3121 has an adjacent 1 on both sides and hence
height at least 3+2/(1+4/5)>4.

Put U=[[15,11],[4,3]] for 3121 and V=[[24,17],[7,5]] for 3221.
The rotations starting at a 3 are U^a V U^b with a+b=n,
a,b≥0. Let J=(U−9I)/(4s), so J²=I. The spectral projections
of U are (I±J)/2 and its eigenvalues are r,r^−1. Direct matrix
multiplication gives the trace T_n and the lower-left entry

    (A r^n − B r^−n)/(2s) + x r^(a−b) + y r^(b−a),

where x=(21−8s)/80 and y=(21+8s)/80. Here 0<x<y and y/x<r².
For k=a−b, a negative k gives a larger value than its positive
reflection, since y>x. For k≥0, the difference between the
technical term at k+2 and at k is
(r²−1)(x r^k − y r^(−k−2))>0. Thus the unique minimizing
phase has a=ceil(n/2). The correction terms x+y and xr+y/r
are exactly 21/40 and 29/40. Periodicity gives the same height
for the supremum and limsup definitions.

## Strict undercut and rate

Write L=A r^n, M=B r^−n, and H=2sC_n=L−M+2su_n. Then

    H − √(T_n²−4)
      = 2su_n − 2M + 4/(L+M+√((L+M)²−4)).

The right side is positive. More explicitly, 28<A<29, 0<B<1,
r>17, and 4.4<2s<4.5 give 2.19 < the right side < 3.272 and
L<H<L+4 for n≥1. Therefore 0.3 r^−n < √20−h_n < 0.6 r^−n,
which also gives strict monotonicity. Expansion of that same
identity shows the stated parity-dependent asymptotic.

The replay uses exact integer matrix products of separately
rotated words and the recurrences T_(n+2)=18T_(n+1)−T_n and
C_(n+2)=18C_(n+1)−C_n−(12 if n even, 8 if n odd).
It checks n=1,…,80 and strict comparison without square roots:

    python3 -B verify.py

This is only a sequence of witnesses with explicit distances.
Neither an interval nor the absence of smaller nonadjacent gaps
is inferred, and the interval registry and figure are unchanged.
