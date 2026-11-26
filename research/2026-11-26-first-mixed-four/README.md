# The first Markov height with genuinely mixed digit 4

Let b be a two-sided sequence with at least one 4 and at least
one digit other than 4. Its Markov height is at least **h₄**, where

    P = 3131213311313122
    Q = 3131211123313121211211313122
    x = [0; P, overline(Q)]
    h₄ = 4 + x + 1/(4 + x).

The exact bracket is

    4.498461954488373330162667
       < h₄ <
    4.498461954488373330162668.

Equality is attained by the symmetric word with central 44 and
outward tail x at both ends. It is the only minimizing word up to
a shift. The height is also a Lagrange value of a one-sided word
with infinitely many occurrences of 4 and of other digits.
This is an alphabet threshold, **not a gap** of either spectrum.
The interval [√20,α] was already known in the ternary spectra.

## Bounding both boundaries of a 4-run

It suffices to consider Markov height at most
T = 4.498461955485 > h₄. In this range the digits are at most 4.
All continued-fraction tails lie in I = [1/5,5/6]. A 4 adjacent
to 1 or 2 would have height at least 4+1/5+1/(2+5/6)>T, so
the ends of a mixed run meet only 3s. If z begins just after
an endpoint 4, the first digit is 3; the tail after this 3 is
at most 23/29. Indeed if it begins at 1 then its next digit
is at most 3, so it is at most [0;1,3+5/6]; otherwise it is
at most 1/2. Thus z≥29/110.

Write f(t)=1/(4+t), with fixed point τ=√5−2<29/110.
For a finite maximal run of length n≥2, take x≥y where x,y
are its two external tails. The 4 adjacent to x has height
4+x+f^(n−1)(y), where the exponent means iteration. If n≥3
and n−1 is even, the iterate is at least τ>f³(x).
If n−1 is odd and at least three, the iterate is at least
f^(n−1)(x)≥f³(x) because odd iterates of x increase to τ.
Therefore the height is at least
4+29/110+f³(29/110)>T, using the monotonicity of x+f³(x).
For a half-infinite run use τ directly. An isolated 4 has
height at least 4+2·29/110>T. Hence every run in a mixed
witness below T is exactly 44. The all-4 word is separate,
at height √20.

The two heights at a 44 are 4+x+f(y) and 4+y+f(x).
With x≥y the first is greater and at least 4+x+f(x).
So both external tails satisfy a common rational upper
bound obtained from the increasing function 4+x+f(x).

## Exact lower bound for each external tail

The certificate has 113 necessary forbidden words, including
the six elementary cuts 14, 41, 24, 42, 343, 444 above.
For every other cut, calculating the local height at its
specified center and allowing all missing tails in I gives
a lower bound strictly above T. Thus the cuts apply to
all mixed witnesses at most T, not just the eventual-periodic
candidate. The independent replay checks every lower bound.

The common external upper bound and these cuts are applied
to each side of every 44. Extend all prefixes in all four
digits and prune only when the lower tail bound exceeds the
common upper ceiling, or a forbidden word occurs. At every
stage the common prefix of the survivors may be used on the
opposite side of the 44. Depth 17 forces the prefix
313121331131 on both sides.

Given this forced opposite prefix and the 44, the candidate
tail P followed by repeated Q is minimal among the remaining
language. Any smaller tail would differ first by a larger digit
at an odd position or a smaller one at an even position.
The verifier checks every such deviation up to the periodic
suffix and parity cycle. Each violates a confirmed cut or
cannot extend to an infinite legal path (complete suffix
recursion dies in ten checks). The periodic part is longer
than the necessary language memory and has even length, so
subsequent checks repeat. Thus x and y are each at least the
stated candidate tail. Monotonicity of 4+z+f(z) proves the
lower bound and strictness unless both tails are that tail.

## Attainment and the alphabet reduction

At the displayed symmetric bi-infinite sequence the two
4s realize h₄. All other sites have height strictly less,
checked by radius 18 for all core positions and all periodic
phases. Let W_n = P Q^n for n≥4 and form the finite piece
reverse(W_n) 44 W_n. Periodic concatenation with 37 copies
of 2 between pieces has a strict uniform bound below h₄
at every unmarked site. The verifier checks the 295-digit
base cycle at n=4. Longer pieces only add already checked
pure periodic phases, leaving both seams unchanged. More
generally concatenate pieces of strictly increasing lengths
with that separator. No finite radius-18 window sees both
ends of a long periodic run; core and separator windows
coincide with checked types. The marked heights converge
to h₄ and all other heights stay lower. This gives the
claimed Lagrange witness with infinitely many 4s.

For Markov heights below h₄, other than the all-4 word at √20,
all witnesses are ternary. For a Lagrange height below h₄,
the sequence is eventually ternary or eventually all 4:
otherwise shift to a sequence of distant transitions between
4 and a non-4 and take a limit. This produces a bi-infinite
mixed sequence with Markov height at most the limsup, a
contradiction. Digits ≥5 occur only finitely often at these
heights and do not survive the limit. Changing finitely many
digits preserves the limsup by uniform contraction. The
already verified [ternary interval](../2026-11-25-ternary-bridge/README.md)
then implies that both unrestricted spectra coincide with
their ternary versions through α, as sets of heights.
This does not say that each witness in [h₄,α] is ternary.

A [shorter separator-free splice](direct-splice.md) also attains the same height, with a separate exact replay on 52 radius-eight window classes.

## Replay

    python3 -B solve.py             # exact discovery; final JSON is the certificate
    node audit.mjs                  # independent direct verification

The scripts use only integer or rational comparisons for decisions.
The final bracket, forced collar, necessary cuts, periodic dominance
and mixed Lagrange seam are all replayed. No interval registry,
figure, upstream or Lean change.
