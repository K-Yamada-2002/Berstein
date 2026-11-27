# Near $2+\sqrt5$: beyond the one-`131` construction

**No new interval or unrestricted gap is asserted here.** There is
a hole in a particular restricted model, and a slightly richer
five-ban grammar has explicit values inside that hole.

## The necessary prefixes and a model obstruction

Write $F_d(x)=1/(d+x)$. On the band
$[4.235975,4.236318]$, a Markov witness can use only digits 1–3:
a digit at least 5 already exceeds the ceiling, and in digits at
most 4 a 4 has height greater than $4+2/5$. A limit of translated
witnesses attains the maximum at its center, and the center has
to be 3 since other center digits give at most $2+2(19/24)$.
Both tails lie in the invariant enclosure $J=[5/19,19/24]$;
it also encloses all infinite ternary tails, by contraction or
iterating from $[0,1]$. For a finite prefix $w$ we enclose its
tail in $F_w(J)$, with the order chosen by parity.

The two exact replays enumerate all unordered pairs of prefixes
through depth seven, eliminating only pairs with central hull
disjoint from the band. The lone surviving depth-seven pair is
`1111111 / 1111111`; that pair already has a central `131`.
If the witness has at most one `131`, neither outward arm can
have another. Extend each arm by six digits in the avoidance
language; exactly 561 prefixes of length 13 per arm are possible.
None of the 157,641 unordered cylinder sums meets
$[4.23618809,4.23618815]$. Centering by a limit preserves the
constraint of at most one occurrence, since violation is local
on a sufficiently long finite word.

## A richer guarded family

On each outward arm forbid just
`1312,2131,1313,3131,1113111`, rather than forbidding
all `131`. Start both arms with seven 1s and retain the marked
3 between them. There is no competing 3 close enough to the
marked 3 for its radius-three window to cross the center.
Every legal radius-three window centered at 3 has height at most
$29774/7035<4.234$ by exact endpoint evaluation. For example,
at an occurrence of `131` its first two digits on each arm must
be 11 and the third cannot be 1 on both arms. Only eight ordered
radius-three branch pairs survive there. A center at 1 or 2
has height at most $2+2(19/24)$. The marked height is at least
$3181/751>4.234$, so all independent tails in this grammar
give genuine ternary Markov values.

For the Lagrange realization, truncate the outward arms at
increasing depths. At any cut, the next digit 2 cannot create
a forbidden word unless the cut has suffix `131`. In that
case first retain the next digit 1 of the original tail (forced
by the bans), then append the separator of at least seven 2s.
By reversal symmetry the two sides of a seam both stay legal;
no forbidden word spans the whole separator. Concatenate padded cores of increasing lengths in a one-sided
sequence. Its unmarked positions are uniformly guarded, and its
marked heights converge to the desired value. This gives a
Lagrange realization in $L_3$.

For a concrete positive control, use the two outward prefixes
`11111111311223` and `11111112113223`, followed by arbitrary
independent binary tails. They are legal in the richer grammar
and the resulting sequence has exactly two occurrences of
`131`. Its marked heights all lie strictly within the
one-`131` hole: the rational bounds from the terminal
enclosure $[1/3,3/4]$ are
$2392525357/564782607$ and $5251781243/1239742218$.
This is a **Cantor product image**, not a claim that its hull
belongs to the spectrum. The all-2 example is near
4.236188099452063.

## Reproduce

Run `python3 verify.py` and `node audit.mjs`. They enumerate the
same finite cases with independent rational continued-fraction
folds and continuant matrices. The certificate supplies a
smaller guard problem for a future closed successor cover;
it does not verify a closed cover.
