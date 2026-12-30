# Which golden returns can share an exact ratio?

This follows the five periodic pivots in [README.md](README.md),
not the left interval frontier. The old return calculation gave
a ratio at the golden anchor and warned that the two nonlinear
denominators still differ. Here we separate exact coupling,
failure of that coupling, and what exact coupling can buy.

Let P be the symmetric matrix of the digit 1. Consider the two
same-weight pivots in each of C21(q) and C12(r₁). The aligned
word pairs from the old receipt are denoted `Aᵢ,Bᵢ` (i=0,1);
appending n common ones replaces them by `Aᵢ Pⁿ,Bᵢ Pⁿ`.
Each word begins in, and returns to, context 111, so repeating
any checked pattern is legal in this restricted ternary model.

## Exact conjugacy at equal padding, and a sharp two-step failure

For each of the two charts and every **fixed** n≥0, one invertible
rational matrix Zₙ simultaneously conjugates both left returns
to their right partners. To certify this uniformly, write
Pⁿ=Uₙ I+Vₙ P. Take Zₙ=Uₙ X+Vₙ Y with X,Y computed at n=0,1
(up to projective sign). Check the U², UV and V² coefficients
in each of the two relations Zₙ AᵢPⁿ=BᵢPⁿ Zₙ. The determinants
are respectively
`7479 U² + 24203 UV + 19581 V²` and
`−U²−UV+V² = −det(Pⁿ)`.
Thus the identity holds for **every** n, not just tested values.
All products using the same n inherit the conjugacy.

The mixed two-step cycle with paddings i,j has a different result.
In both charts its **left trace minus right trace** is exactly
`UᵢVⱼ−VᵢUⱼ`. This follows by evaluating the four coefficients
at P⁰ and P¹. For i≤j it equals (−1)ⁱ times the Fibonacci number
F_(j−i), by applying Pⁱ to the pairs (1,0) and
(U_(j−i),V_(j−i)). Hence the two-step cycle has equal expanding
multipliers **if and only if i=j**. Example (i,j)=(0,1):
traces 165891 vs 165890 for C21, and 82946 vs 82945 for C12.
Both determinants are +1. Repeating that mixed cycle makes the
ratio of the two contraction magnitudes drift exponentially
(by a factor about 1.000012056 or 1.000024113 per repeat, taking
right contraction divided by left). This is a rigid obstruction
to one shared exact conjugator across all elementary paddings,
not an obstruction to a graph that tracks changing ratios.

## Nonuniform macro-returns do exist

For the aligned words, `Bᵢ=P⁻⁸ Aᵢᵀ P⁸`. This identity explains
how to recover exact matched multipliers without equal padding
at every step. Transposing a product reverses its order: on the
cycle, the letter order reverses and the intervening padding
counts reverse with their edges. If the colored cycle is invariant
under such a reflection up to rotation, left and right products
have equal determinant and trace.

The pattern of letters (0,1,0) and paddings (0,0,1) is the
smallest example here involving both letters and unequal
padding (two different letters with unequal counts fail).
Its traces are 29,527,556 in C21 and 14,763,922 in C12. A direct
reverse-matrix implementation checked 9,324 patterns in each
chart: 1,500 reflection-symmetric ones, and 300 more with equal
trace. Thus reflection is sufficient, not necessary. It is not
safe to mix arbitrary balanced macros: the two displayed
reflection macros have unequal traces when concatenated.

A separate exact search **did** find a compatible exit: either
chart's (0,1,0)/(0,0,1) macro and the single type-1 return with
one extra 1 admit a shared rational conjugator (noncommuting
left matrices). The receipt gives exact entries. This is a
usable tiny conjugate template, not a target-band cover. The
check solved the linear equations and verified both matrix
identities, rather than interpreting a trace match as proof of
simultaneous conjugacy.

## The scope of the shortcut

- A search allowing every legal left prefix up to 13 digits,
  then exactly conjugating and decoding the right matrix,
  found four pairs in each fixed n=0 chart. On C12 the
  conjugator is literally the word `z=211111111`: new paired
  returns follow `p z / z p`, for p starting with 1 and
  returning context 111. This gives more than the four
  observed slides; shortest non-all-1 examples have
  `p=121111,131111`. The depths here refer to fixed n=0, not
  all matrices or all possible returns.
- Even with any number of returns, keeping a **single exact
  conjugator Z and the same choices on both sides** puts the
  limit pairs on the graph y=Z(x). Indeed Z maps the limiting
  fixed point of each finite prefix composition to the right
  limit; choose fixed points of the left/right compositions
  (each is a strict contraction) to avoid a possible pole on a
  starting interval. For those fixed points a pole is
  impossible as an invertible projective conjugacy would send
  a finite attracting fixed point to infinity, whereas each
  positive finite product has a unique attracting fixed point
  in [1/4,4/5]. The possible limit pairs avoid the pole by the
  uniform bound y∈[1/4,4/5], so Z is Lipschitz on that restricted
  set. The full ternary tail set is Lebesgue null already:
  summing the three uniform one-digit derivative bounds gives
  319024/342225 < 1 on [1/4,4/5]. Thus the projection
  H(x)+rH(Z(x)) of the diagonal return menu is null and cannot
  contain a nondegenerate interval. This does **not** constrain
  what happens if the two sets of choices are independent.
- Allowing varying common padding n after either of the two
  elementary pairs, still using *paired* choices, also fails to
  produce an interval. This time use a dimension bound without
  a fixed conjugator. The per-pair map on (x,y), in sup norm,
  has Lipschitz constant at most the reciprocal square of the
  smaller continuant D. The four starting denominators D are
  at least 100 and two further ones at least double them.
  For s=1/3 the sum of powers of these bounds over both pair
  types and all n≥0 is below 0.51. Fixed-generation covers have
  s-content tending to zero. Taking closure adds at most
  countably many endpoints: in a diagonal subsequence either
  all pair choices eventually stabilize level by level, or at
  the first varying level n→∞ and the pair at that level tends
  to the same prescribed golden-tail pair after some finite
  prefix. Lipschitz projection into the tangent coordinate
  preserves the dimension bound. No interval follows even
  from arbitrary padding in this **paired** submodel.

## Independent choices can pass the dimension threshold

There is a positive control despite the paired obstruction.
In C12 take the integer conjugator z above, and let p consist of
111, followed by 311 double blocks from the 40-word prefix code
of [#99](https://github.com/K-Yamada-2002/Berstein/blob/a6ed575c3eb16ca84d37b072781ba89be9e47ba7/research/2026-12-19-kf-obstructions/proofs.md#returns),
followed by 111. The two return families are pz and zp.
Every code word ends in 1 and is legal in 131 avoidance when
preceded by 1. The concatenations still avoid 131, hence satisfy
the weaker 17 bans. The trailing runs of ones return to context
111. Both return families are prefix-free since the middle has
a fixed number of words from a prefix code. Their first level
cylinders have positive separation. Their independently chosen
attractors are exact conjugates by z, but their Cartesian product
is not required to lie on the graph of that conjugacy.

At exponent s=0.51, the sum of certified lower derivative powers
over the 1,600 two-word blocks is 256606680351/250000000000 > 1.
Multiply its 311th power by the directed lower weights of the
two 111 pads and z. The result exceeds 1.010735925 (and at 310
this same bound is at most 1). This verifies pressure without
materializing 40^622 words. For either menu, assign probabilities
proportional to these lower derivative powers. Stop when the
product of lower derivatives first falls below a small scale.
First-difference separation and those weights give the same
mass-distribution proof as #99. Each arm has Hausdorff dimension
at least 0.51; the usual dimension-sum obstruction below 1 is
therefore absent for this independent, exactly conjugate menu.
The coordinate H is bi-Lipschitz on the common tail interval
so does not change these dimensions. This gives no interval
in their sum by itself, nor is the huge abstract menu suitable
for enumeration as a closure certificate.

For the actual interval search, use exact matched returns as
possible transitions with *independent* exits and check overlaps
outside those thin paired menus. Neither the negative controls,
the compatible exit, nor the pressure bound prove or disprove the full C21/C12
annuli, and none assert a gap of the actual spectra.

## Replay

Run in this directory with Python 3.10+ and assertions enabled.

```sh
python3 coupled_returns.py | diff -u coupled-returns.json -
python3 reflection_cycles.py | diff -u reflection-cycles.json -
python3 compatible_macros.py | diff -u compatible-macros.json -
python3 cyclic_menu.py | diff -u cyclic-menu.json -
python3 extend_menu.py --depth 13 | diff -u extended-menu.ndjson -
python3 independent_menu_pressure.py | diff -u independent-menu-pressure.json -
```

Tools: exact integers and rational arithmetic only. The
left-to-right matrix recurrence and a right-to-left independent
recurrence are both used. The full depth-13 search took 4.878 s
elapsed / 4.586 s user CPU on the December 19 run; the 18,648
reflection checks took 0.785 s elapsed. No spectrum picture or
interval registry changed.
