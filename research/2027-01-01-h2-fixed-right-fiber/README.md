# A fixed-right-cylinder gap of the H2 language

1 January 2027. **Rigorous local obstruction, not a gap of the classical
Markov or Lagrange spectrum and not a new spectral interval claim.**

For an infinite word a = a_1 a_2 ..., write F(a) = [0; a_1,a_2,...].
Let X_H2 be the set of right-infinite words on {1,2,3} containing none
of the 33 literal forbidden words in language.json (the union of
"bans" and "extra"). For a finite word u, define

    C(u) = { F(ux) : ux belongs to X_H2 }.

**Theorem.** With u = 1231, v = 111111231222312113, and

    J = [4.31161631615486877496, 4.31161631615486877504],

we have (3 + C(u) + C(v)) intersection J = empty.

This is stronger than a hole for the two original long physical stems:
the first arm can be completely arbitrary beyond its fixed root 1231.
The same exclusion holds with the first stem 123122113331321, or with
any extension of 1231. An approach that retains both root stems and
the long right stem cannot realize any target in J even with unlimited
nested forward depth or arbitrary changes to the eleven variable left
digits. A successful construction using this H2 language for these
targets must therefore change the right stem (or abandon the prescribed
left root). Nonnested replacement that rewinds the right prefix is not
excluded.

J is **inside** the independently certified main interval
[4.311350055452570359,4.52] in both spectra. It is not a global spectral
gap, not a claim against Berstein's conjecture, and not even a hole for
the H2 language when both initial stems may change.

## Proof and two independent exact replays

Both algorithms cover every infinite legal pair by a finite binary-arm
subdivision tree. At a node with finite prefixes a,b, use outer closed
intervals I(a),I(b) containing the possible continued fractions for all
legal infinite extensions. The Cartesian sum 3+I(a)+I(b) encloses their
whole set. A node is discarded only if its entire interval is strictly
disjoint from J. Otherwise, choose one arm and replace it by all legal
one-digit extensions. Every legal infinite pair at the old node belongs
to one of these child nodes. Thus if the entire finite frontier empties,
J is excluded; there is no inference from a finite approximation that
merely happens to be nonempty. Neither algorithm has an unprocessed or
depth-limited node in these two tests. The explicit bounds make an
unexpected resource excess an assertion failure, not a successful
exclusion.

1. literal_fiber.py constructs a deterministic longest-suffix monitor
   from the **literal** 33 words, enumerates all states reachable from
   the source stems, and removes dead states. Each legal infinite tail
   necessarily remains in the live graph. From the initial tail
   enclosure [0,1], 100 outward integer recurrences at grid 10^-80
   enclose every tail: x -> 1/(d+x) reverses endpoints, and the union
   over legal digits is enclosed by the minimum lower / maximum upper
   endpoint. This uses no guessed tail extremum or table rank. The
   current finite CF prefix is evaluated by its exact integer Mobius
   matrix; the wider arm is split. This gives 109 processed nodes
   (71 disjoint pruned nodes; max depth 32) with free left root, and 77
   (50 pruned; depth 21) with fixed long left parent. Margin between
   every pruned sum and J is >5.47e-20.

2. independent_fiber.py has **no automaton** or chart and no endpoint
   iteration. Every infinite ternary tail lies in [1/4,4/5]:
   its first digit is <=3 and remaining tail <=1, so its value >=1/4;
   consequently its value <=1/(1+1/4)=4/5. It directly tests each full
   finite word for literal forbidden substrings, and maps that universal
   interval through the entire prefix with exact Fraction arithmetic.
   It compares exact denominator continuants to decide which arm to
   split (not the primary algorithm's hull width comparison). With
   free left root it processes 168 nodes (105 pruned; depth 40);
   with fixed long parent it processes 136 (84 pruned; depth 29).
   Every discarded sum has strict separation >3.17e-20 from J.
   This is a genuinely different outer enclosure and split policy.

The precise rational margins and traversal digests are saved in
literal_fiber.json and independent_fiber.json. Closed endpoints of J
are included in the exclusion. Both replays require only Python stdlib
and language.json; no original large rank cache, chart, or table is
required. Reproduction:

    sha256sum -c SHA256SUMS
    python3 -BS bind_language.py | diff -u bind_language.json -
    python3 -BS literal_fiber.py | diff -u literal_fiber.json -
    python3 -BS independent_fiber.py | diff -u independent_fiber.json -

## Relation to the two-core H2 candidate and earlier witness

language.json is the literal language generated in the independently
reviewed two-core PR #195 (fixed public head
f2580bc1df5a975cd99e6f7f679d7e3b09905823). Its base eleven patterns and
22 literal state-context expressions are reproduced from the 34-state
ordinary graph. bind_language.py recomputes the state-context words by
composing the ordinary transitions, checks all 42 base product vertices
/ 103 edges, and checks the two-root product of the activated monitor
against the literal automaton on all 224 vertices / 548 edges.
Consequently the explicitly stated literal theorem applies to that
candidate monitor at both physical roots. No third-post relaxation,
higher guard cap, or different forbidden language is implicitly
included. Even without this binding, the explicit 33-word theorem is
self-contained.

witness.json is the earlier exact physical source-box target #4 of
PR #195, whose direct donor rank deficit was diagnosed. Its source
chart row is 723014, cell 194, rank 10; receiver/flag
234160,176,1,3,1.
The source physical suffixes beyond root are 22113331321 (left root
1231) and 231222312113 (right root 111111). The full prefixes above
have continuants (p,q)=(89033,128334), (68263,244134). They are both legal.

The normalized target is exactly

    t = 214403754805535/228698418577408.

The normalization uses the **base** chart cylinder hull extrema,
not the actual H2 hull extrema. If A,B are the actual lower and upper
values of the sum of the two base cylinder hulls in physical
coordinates, the first stem has odd length, so this chart-oriented
normalized target is 3+(1-t)B+tA. Its actual physical height lies in J
by the original 40-bit outward chart bounds (even without tightening
to exact periodic extrema). The optional script physical_binding.py
verifies the same pinned chart SHA256
8ebf9c3df98756f5f58741be21344aa61a2c9217ef153b046f2f0f9d34a775fd
and regenerates physical_binding.json from the old chart supplied as
its command-line argument. The height enclosure is approximately
[4.31161631615486877500131618,4.31161631615486877500135331].
The explicit theorem for rational J does not rely on this normalization
or chart pin: it directly excludes the entire larger interval.

This identifies a concrete, genuinely geometric limitation of nested
forward repairs at a particular physical source. It explains why
exhausting more digit depth cannot solve that source with the right
stem fixed. It does not assert that the global two-core covering
candidate fails, since permitted finite-past replacements change
prefixes and may bypass the local hole.
