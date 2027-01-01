# A nonsplit-prime obstruction to uniformly short eventual periods

1 January 2027 JST. Base main `ff7b8006ffdbaf8ca6d928415cab8932dc0ab9b8`.
This is a structural obstruction to a **restricted representation
model**, not a gap or a new interval in L or M.

## Statements

For each positive integer P, there exist rational heights in the
already certified interval [4.311350055452570359,4.4)⊂L∩M
which cannot be realized as an attained central height of any
classical marked witness with both outward arms eventually periodic
and both minimal eventual periods at most P, regardless of the
lengths of their initial nonperiodic stems.

Here are five explicit instances (all heights are certified by the
existing interval theorem, **not** by this arithmetic computation):

| P excluded | Rational height |
|---:|---|
| 4 | 196/45 |
| 6 | 313328/72675 |
| 8 | 1648523957/382368384 |
| 10 | 3251779766267/754237008000 |
| 12 | 3139086611489099823749/728098291976800320000 |

The independent finite audit also proves: at the separately certified
height 41001/10000=4.1001, no pair of eventually periodic outward arms
can both have minimal period at most 4. This does not contradict the
new 22/34-digit fixed-level fiber or its nonperiodic members. We do
not assert that periods 5 through 21 are impossible there.

## Algebraic lemma

Suppose an irrational real quadratic number x is a root of the primitive
integral quadratic polynomial A X²+B X+C, with discriminant
Δ=B²−4AC. Its conjugate is x'. Let p be a rational prime that does
**not** split in Q(x) (inert or ramified, including p=2).
The p-adic valuation v normalized by v(p)=1 extends uniquely to this
quadratic field, and hence v(x)=v(x'). If v(x)≤−e for positive integer e,
write h=−v(x)≥e. Since xx'=C/A, we obtain

    v_p(A)=v_p(C)+2h≥2h,
    v_p(Δ)=2v_p(A)+2v(x−x')≥2h≥2e.

Here the first equality uses the rational integer coefficients, and
the last inequality uses the non-Archimedean triangle inequality
v(x−x')≥−h. The argument does not require h to be integral, so the
ramified-prime case is included.

If two quadratic irrationals x,y have a rational sum s=p0/n in lowest
terms, their fields coincide (y=s−x), and their prime-p valuations
satisfy v(x+y)=−e for any p^e || n. Thus one of x,y has valuation
at most −e. For every nonsplit p dividing n we have the necessary
condition

    max(v_p(Δ_x),v_p(Δ_y)) ≥ 2e.

This generalizes the previous **fixed** periodic-tail primitive norm
argument to two arbitrary quadratic periodic orbits possibly having
different discriminants in the same field. In particular no common
quadratic-field assumption about the two starting periods needs
to be imposed: it follows from rationality.

The primitive polynomial discriminant is invariant under integer
unimodular Möbius transformations: homogenize the polynomial as the
primitive binary quadratic form A X²+B X Y+C Y². Substitution by
a unimodular integral matrix leaves the coefficient content unchanged
(apply its integral inverse) and multiplies the discriminant by
the square of its determinant, equal to one. Consequently any
finite continued-fraction prefix, of arbitrary length, preserves
the primitive discriminant of the eventual purely periodic tail.

For a nonempty period word w over 1,2,3, write its Möbius product
C_w=[[a,b],[c,d]]. The purely periodic fractional tail is the irrational
positive fixed point of C_w, so its primitive discriminant is

    Δ(w)=((d-a)^2+4bc)/g^2, where g=gcd(c,d-a,b).

Every eventually periodic arm of minimal eventual period at most P
therefore has discriminant in the finite list of these Δ(w) over all
nonempty words w of length≤P. The upper bound on possible digits is
automatic for the heights being considered: if the Markov value is
less than 4.4, every digit is at most 4; in that alphabet a digit 4
has Perron height strictly greater than 4+2/5=4.4. Thus all digits
are in {1,2,3}. No restriction on the admissible word language beyond
that alphabet is used in the arithmetic exclusion.

For every quadratic field in this finite list take any nonsplit
rational prime. Such a prime exists (e.g. a nonprincipal quadratic
Dirichlet character takes −1 at some integer coprime to its conductor,
and one factor prime has character −1). Form a common denominator
n containing all those primes to a power e sufficiently large that
the 2e inequality fails for every discriminant in the list nonsplit
at that prime. Increase the exponents, if necessary, ensuring that
some fraction a/n, with gcd(a,n)=1, lies in an arbitrary fixed
nonempty subinterval of the proven interval below 4.4:
integers a≡1 mod rad(n) have spacing rad(n)/n→0 as the exponents
increase with the prime set fixed. At a marked central height
t=a/n the sum of the two fractional tails equals t minus the center
digit, so has the same denominator n. If both periods were at most P,
their common field would choose a nonsplit prime in n and the
necessary inequality would fail. This proves the general existence
claim, independent of the finite examples.

For the stronger interpretation in which a bilateral eventually
periodic sequence has Markov value t but no specified attaining
index, there is also no exception at rational t: its remote limit
heights are those of the periodic words. A pure periodic height is
irrational. To see this, let M=[[A,B],[C,D]] be the product of the
usual matrices [[k,1],[1,0]] over a rotation of the period beginning
at the marked site. Its positive complete quotient α is a fixed point
of M, while the reverse complete quotient γ of the preceding
digits is a fixed point of M^T by reversing the product. Their
fixed-point equations imply that −1/γ is the other conjugate α'
of α. The Perron height α+1/γ=α−α' is irrational, being the
difference of the two distinct quadratic roots. Thus if the
rational supremum is not attained, an escaping subsequence of
indices would force a rational pure periodic limit height, impossible.
At the attaining index the preceding discriminant argument applies.
This extension is only about words eventually periodic at both ends.

## Finite certificate

For each prime p and discriminant Δ, remove all powers p^v from Δ.
If v is odd the prime is ramified in the associated quadratic field.
For v even, p=2 is split exactly when the remaining odd unit is
1 mod 8; an odd p is split exactly when the remaining unit is a
nonzero square mod p. These are the usual local square criteria,
and apply regardless of the conductor of the primitive discriminant.

The discovery script enumerates cyclic necklaces, computes the
primitive discriminant, and greedily covers the finite list by
nonsplit primes. A selected prime exponent is chosen to satisfy
(2e>max v_p(Δ)) over **all** discriminants in the list nonsplit
at that prime. This is important: it excludes both possible arms
in the same field, even if their primitive polynomial discriminants
are different. A prime set for which each discriminant is nonsplit
at some selected prime, together with these uniform bounds, suffices.

The separate `audit_period.py` independently enumerates **all words**
of lengths 1 through 12 (no necklace generator), computes
(Delta=((a+d)^2-4det C_w)/g^2) by the reverse product recurrence,
tests local square classes through residue enumeration rather than
Euler's criterion, and checks the exact prime power product of each
denominator and the precise existing-interval containment.
It also checks all pairs of possible discriminants for period≤4 at
t=41001/10000, using equality of quadratic fields exactly when
the product of the two discriminants is an integer square.
All arithmetic in the audit is exact.

Replay:

    python3 -BS period_budget.py 12
    python3 -BS audit_period.py | diff -u audit-period.json -

The numerical greed in prime selection is only discovery; the
certificate and independent replay do not depend on optimality
of the selected prime set, denominators, or minimal period lower
bounds. There is no new assertion on the interval registry:
the result proves only that uniformly short eventual periods,
even with unbounded stems and arbitrary permitted tails, cannot
exhaust rational marked heights of an established interval.
