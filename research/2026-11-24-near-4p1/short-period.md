# Short periodic arms cannot give an exact 4.1 peak

Suppose two outward ternary continued fractions x,y give the marked height 3+x+y=41/10. Neither can have an eventually periodic tail of fundamental period at most three, even with an arbitrary finite preperiod. This applies to every Markov realization of 4.1: the positive digits are at most 4 (any digit ≥5 exceeds the target), and an occurrence of 4 would give a height ≥4+2/5. In the ternary shift digits ≤2 have heights ≤18/5. At a finite maximum the shift can be recentered at a maximizing digit, using a compactness limit if the original sequence did not attain the supremum.

## Discriminant filter and finite replay

The continued-fraction map for a word has integral continuant matrix `[[a,b],[c,d]]`. Its periodic fixed point satisfies `c X²+(d−a)X−b=0`. Dividing by its content and enumerating all 39 ternary words of lengths 1–3 gives primitive discriminants 5, 8, 12, 13, 17, 21, 40, 60, 65, 85, 148, 365, 680. A finite preperiod applies a unimodular substitution to the homogeneous quadratic form. Primitivity follows by using its integral inverse; the discriminant is unchanged because the determinant has square 1.

For the primitive coefficients A,B,C of x with discriminant D, substitute x=11/10−y. The resulting coefficients are 100A, −220A−100B, 121A+110B+100C. Their content g divides 10000 because applying this integral coefficient map twice gives 10000 times the initial primitive triple. The primitive discriminant of y is N=10000D/g². Keep only integral N≡0 or 1 mod 4. If D≡5 mod 8, A is odd (B is odd and otherwise D≡1 mod 8), so the new constant is odd and g is odd. If D≡2 or 3 mod 5, reducing B²−4AC shows A is a unit mod 5 and gives 5∤g. If v₅(D)=1 and 5|g, then 5|A by the new constant coefficient, hence 5|B, 5∤C, and v₅(A)=1. The new constant has valuation exactly one by reduction mod 25. This leaves 47 labeled (D,g) cases.

A quadratic ternary y must have a reduced purely periodic complete quotient with discriminant N, by the classical continued-fraction periodicity and reduction theorem. Its primitive form (a,b,c) has a>0 and roots r>1 and −1<r'<0. Therefore 0<a<√N, −√N<b<0, c=(b²−N)/(4a)<0. The remaining inequalities are 2a−b>√N and 2a+b<√N; square only positive sides. These conditions suffice as well. The digit d is the integer with f(d)<0<f(d+1) for f(X)=aX²+bX+c. At 1/(r−d) the primitive coefficients are (−f(d),−(2ad+b),−a), another reduced form. An all-ternary periodic word would appear as a directed cycle with all d≤3.

From the repository root run:

```sh
node research/2026-11-24-near-4p1/short-period.cjs
```

The replay checks 8,256 primitive reduced forms across the 47 cases, including 5,580 with digit ≤3, and finds no all-ternary cycle. A separate enumeration by divisors rather than pairs (a,b) agrees. The arithmetic tested by the script is within the exact integer range of JavaScript Number; all case discriminants are ≤6,800,000. By symmetry either arm is excluded. Finite preperiods are not bounded or sampled.

## Sharpness and scope

An exact witness has outward arms [0;12122,overline(2311)] and [0;2122,overline(1111112221)]. Their values are (1328−3√11)/1805 and (1315+6√11)/3610, respectively, by the two fixed-point equations and prefix maps; they sum to 11/10. The left period has primitive length four. Every other 3 has outward prefix 11 on one side and 2 on the other, which gives height ≤3+9/14+4/9=515/126<4.1 from the invariant tail range [1/4,4/5]. For L₃ take longer central blocks joined by 22, truncating the left periodic arm after whole outward copies of 2311 so the boundary 3 retains its full 11-and-2 neighborhood. The marked height converges to 4.1 as the matching windows grow, and all other heights are uniformly smaller. This gives direct L₃ membership without a restricted-spectrum closedness assumption.

Thus the constant all-3 anchor used for the [ternary bridge](../2026-11-25-ternary-bridge/README.md) cannot be copied to an **exact** 4.1 peak, nor can periods two or three replace it. This is only an exact peak constraint. It gives no open gap or exclusion at nearby values and does not establish an interval at 4.1.
