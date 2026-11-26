# Two explicit holes in the first generation of the binary-collar model

This is **not a gap of L or M**. It describes the specific model
S_n = 3 + F^n(C₂) + F^n(C₂) from PR #27. It gives a cheap
way to choose where to probe an alternative, interval-producing
strategy rather than expecting every band of this model's hull
to survive.

Put u=√3−1 and l=u/2, the two extrema of C₂; they solve the
extremal identities l=1/(2+u), u=1/(1+l). The first digit
2 branch has hull [l, 1−1/√3]. The first digit 1 branch has
hull [1/√3, u]. All four endpoints are attained. Let g=F^n.
The three possibilities for a sum use digits (2,2), (1,2),
or (1,1), up to reversal. The larger sum cluster cannot
contribute to the lower gap because g is increasing.

There is always a gap between the first two clusters, with
endpoints 3+2g(1−1/√3) and 3+g(l)+g(1/√3). Indeed the raw
separation 2/√3−1 is greater than 2.7 times the width
1−1/√3−l of the lower branch. The derivative ratio of g on
[l,u] is at most ((1+u/3)/(1+l/3))²<1.24, using c/d≤1/3
for its bottom matrix row (c,d). Thus after g the separation
still exceeds that width.

The mixed cluster's upper endpoint and the high cluster's
lower endpoint coincide at n=0, because
u+(1−1/√3)=2/√3. For every n≥1 they separate strictly:
g is strictly concave and the midpoint of u and 1−1/√3 is
m=1/√3. With η=2/√3−1 and H=cm+d, the gap between
3+g(u)+g(1−1/√3) and 3+2g(m) has exact width

    2c η² / (H (H²−c²η²)) > 0.

This follows from g(x)=a/c−1/[c(cx+d)] and the elementary
two-fraction sum. The same comparison shows it vanishes for
n=0. All endpoints of these gaps are actual L₃∩M₃ values by
the guarded construction, but other witnesses can fill the
interior of a hole of S_n; it is not an unrestricted exclusion.

The distinct n-shells themselves are separated in this
construction. If d_n(x)=a−F^n(x), then
max d_n <150 min d_n and d_(n+1)(x)≤d_n(x)/225.
The maximum deficit of the n+1 shell is therefore less than
2/3 the minimum deficit of the n shell. Thus even the union
of all of these particular binary-collar models has the
first-generation holes above; wider ternary witnesses may
fill them, so this says nothing about the actual component's
left endpoint.
