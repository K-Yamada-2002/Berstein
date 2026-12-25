# Read-only mathematical review of Codex stack #130–133

2026-12-25 JST. Reviewed the new draft stack against base
688bf3a709898625e204203ef38fb0f0be33118f. This is an independent
technical reading and a narrow verified consequence, **not approval
to merge the entire stack**, a complete independent proof of every
new theorem, or a new interval extension.

Pinned heads:
- #130 4e362ea80c10b2c850c2ea92b5def54c3f4ff8ac
- #131 d20e84e6142337f763224248a650604c01435490
- #132 c171e27885395a2f070b958e0f447074af4b316b
- #133 e0c2633d757ca630529bfbbdbd02fd6ddf4aea9f

All paths below are relative to research/2026-12-25-revisable
at those heads (later heads retain prior proof files).

## Narrow zero-derivative consequence

The following implication does not need the much sharper #130
asymptotic, its short-window counting theorem, #132 local AC, or
#133 equivalence of measures.

Let q=41/10 and d(t) be the Hausdorff dimension of the right arm
projection of the full ternary height sublevel X_t.

1. The independent actual 4.1 fiber study in today's separate
   public-fiber-410 archive gives strict box upper bound <0.245
   even for the *outer* equality fiber G formed by enforcing the
   1,159 necessary bans on each arm separately. These guards remain
   necessary for global height < q+1/125360685715.
2. The general rational balanced-boundary-zero equality automaton
   proves Lipschitz proximity to this outer fiber for arms satisfying
   these bans and residual <=r. Both independent implementations
   on these inputs agree: 9,108 reached, 6,458 live, dead rank 20,
   R=536870912/9, K=4, C=37380392222720/4617. Thus the set E
   of actual near-q marked arm pairs, with global upper <=q+r,
   has N_r(E)=O(r^(-.245)). Exact receipts from the separate audit
   were preserved in fiber-410/proximity.json and proximity-alt.json.
   No claim of proximity to a true global q witness is required.
3. An additional independent coarse lower-pressure check in this
   directory proves d(q)>5/8 without trusting the prior high-precision
   cp35 lower bound. Start from the previously independently audited
   415-ban strict SFT (all heights <4.09999). Its proper-prefix graph
   has 3,254 states, 2,302 bi-infinite live states, 5,249 live edges;
   the two prior graph checks verified this count and strong
   connectivity. For each live state with known suffix p, the
   current denominator ratio lies in F_reverse(p)([0,1]).
   On digit k let R_p be the upper endpoint. Round
   (k+R_p)^(-5/4) down to grid 10^10 by exact fourth-power
   comparison. The code independently checks a positive lower-pressure
   vector Av>v, with min slack 1166793052385533940235901 after
   19 rounds. Since actual ratios satisfy the bound, the usual
   normalized path probabilities give a measure with positive
   Hausdorff lower pressure at exponent 5/8. More explicitly, the
   ratio-product weights telescope, and stopping at denominator
   squared reciprocal h gives disjoint separated CF cylinders of
   comparable lengths h with mass O(h^(5/8)). Strict finite vector
   inequality persists at a slightly larger exponent. The graph
   admits bi-infinite paths and its guard is uniform.
4. The argument in #131 sieve/grid.md Thm. 2 gives
   d(u)-d(t) <= C (u-t)^(2d(u)) N_(u-t)(E_{t,u})
   for the set E_{t,u} of actual marked pairs at heights (t,u]
   in X_u. Apply it to both (t,u)=(q,q+r),(q-r,q).
   The conclusions in 1–3 give each increment
   O(r^(2*(5/8)-.245))=O(r^1.005). Hence d'(q)=0.
   This is a weaker result than the claimed two-sided sharp
   r^(2d-delta) comparison, but it independently supports its
   qualitative zero-derivative conclusion.

### Independent review of the grid proof and its finite input

I checked the four-choice splice in sieve/grid.md. For a central
word V and left/right outward continuations, existence of all four
combinations of the two branches (a common prefix then digit 1 or
3 on each side) allows replacing both sides by the separating
digit 2 followed by arbitrary exteriors. At each position of the
remaining central/prefix word, height is strictly monotone as a
function of each exterior CF value, with parity possibly changing
direction. Choose the larger-height branch on each side; the
corresponding pair of original words exists by the four-choice
assumption. Thus every height in the splice is strictly below t;
the newly inserted 2s also have height <4. Splice choices may depend
on the position, since the conclusion is an inequality for **each**
position. No simultaneous common maximizing witness is assumed.
This justifies gluing the resulting safe words freely.

If there is no four-choice rectangle, split left prefixes at a
small fixed fraction l of the whole length m. For each pair of
prefixes whose first divergence is 1/3, the tree of right words
compatible with both cannot contain its own 1/3 split. Bound their
weighted mass by the exponential 2-child-tree estimate. Remove
those right words for all at most 3^(2l) prefix pairs. The remaining
left tree for each right word has no 1/3 split through depth l,
giving the second exponential loss. Choosing l a sufficiently small
fixed fraction of m and using a preliminary subexponential pressure
bound proves the uniform decay estimate. That preliminary estimate
comes from compactness: sufficiently interior fixed-length subwords
of U_n(t) occur in W(t), followed by submultiplicative pressure.

The uniform word-weight bound follows by the stated recurrence:
the good-splice survivors have fixed-length concatenable words,
whose weight sum <=4^s follows by free concatenation at pressure zero;
bad central words have arbitrarily small fixed contraction coefficient.
The scale-based analogue groups comparable continuants by length
modulo a large constant to make the good splices prefix-free, using
the uniform fixed-length weight bound after concatenation. For a
stopping scale h, this yields O(h^(-d(u))) admissible stopping words.

Finally, a word W_n(u) can contain a fully interior t-exceeding
site, in which case its two stopped arms contribute O(Rw^(2d(u))
per site, R=N_w(E), or have no such site, when its central subword
belongs to U(t) and the changed exponent penalizes it geometrically.
The exact finite estimate 1 <= C n R w^(2d(u)) +
C' 2^((1-n+2h)(d(u)-d(t))) follows. Taking n of order
1/(Rw^(2d(u))) gives the asserted difference bound. I found no
gap in this chain, conditional on the elementary CF and pressure
formula explained in pressure/README.md §2.

The only numerical input for this part is the 2-child-tree
exponential bound at s=.55 and d(t)>=.55 for t>4.
Fetched interpolate/check.py at the #131 pin and replayed it
unaltered against its exact results.json: all checks pass. I also
inspected binary()'s arithmetic. It uses 128 rational
denominator-ratio bins, 40 digits, exact powers 11/10 with all
rounding outward, verifies lower 16882511434 > 10^10 for avoid13,31,
and upper 5817045795 < 10^10 for digits1/2. The bin image range
uses exact floor endpoints and includes any cell covering them.
Every tree with at most two choices per node injectively maps to
digits1/2 by replacing each smaller child with1 and larger with2;
continuants only decrease. The avoid13,31 safety lower bound is valid
because any digit3 has adjacent digits>=2, so its height is
<=3+2/(2+.263)<4. Applying the 40-step vector bounds iteratively
gives the stated pressure estimates.

The full #131 interpolate checker also numerically checks insertion
words, periodic connectors and exponents, but this narrower
zero-derivative argument only requires its binary check, not
interpolate's C/gap equivalence.

## Stack-wide review: what was and was not verified

### #130 pressure and windows

Read pressure/README.md, windows/README.md, windows/map.md,
windows/count.md. The construction of the one-digit expanding Markov
map and coefficient-count approach looks mathematically coherent
conditional on the finite graph/entrance data. Checked the external
source Naud, *Expanding maps on Cantor sets and analytic continuation
of zeta functions*, Theorem 2.3 and Definition 2.1
(https://numdam.org/item/10.1016/j.ansens.2004.11.002.pdf):
the eventual expansion, Markov property, topological mixing and
non-local integrability assumptions match the proposed setup, and
the claimed polynomial strip bound is the stated estimate. The
two returning paths' limiting reverse-CF denominators give
nonzero derivative of the temporal-distance difference, provided
the two disjoint cylinders and graph paths are correct.

The strongest two-sided asymptotic uses prior exact 4.1 classification,
Ahlfors regularity, near-fiber agreement, uniform noncentral margins,
179-state switching and its 358 guard tests, and the seven-word
cut-and-join pressure construction. The windows extension further
uses the 875/956-vertex exact synchronous graph, two NLI returns,
short-log-window renewal estimate, and marker scale counts.
I did not independently re-enumerate all these graph/guard inputs,
or prove the full lower and upper sharp-power statements from scratch.
The narrower zero derivative above avoids these dependencies.
No concrete counterexample identified in this review.

### #131 gap criterion and endpoints

Read interpolate/README.md and its words, cover, growth subproofs,
sieve/README.md, endpoints, zero, grid and marker subproofs.
The finite stopping criterion is sensible: necessary forbidden
windows with height lower >t preserve all actual sublevel words;
the all-2 component's maximum lies in closure(C), and if a right
gap in C exists then each added violating word has a uniform bounded
length, giving finite stopping. This is not a demonstrated stop
in Berstein's conjectured interval.

The right-end zero-dimension argument uses a clopen marked-window
threshold, recurrence avoiding periodic values in the gap, a
one-sided boundary of allowable tails when rho=0, entropy-zero
prediction near marks, and A/B/C scale counting. I examined the
key steps and found no explicit contradiction, but did not independently
establish every uniform coding/prediction estimate in this lengthy
new argument. The two-equal-height identity is consistent with the
independent rational/three-equality theorem from today's batch.
The interpolation implication to positive measure still relies on
the earlier density/smoothing.md result (its external renewal theorem
and whole proof not independently audited here).
The converse d'(q) proof above does not require the endpoint theorem,
C gap criterion, or positivity-of-measure theorem.

### #132 local absolute continuity

Read periodic/README.md, blocks.md, frequency.md, oscillation.md.
The distributional identity n^-1 dT_n = P_n - B_n dd is valid
for continuous monotone d (no AC assumption; jumps of the finite
word sum are exactly the atomic terms). Conditional on (3) and (4)
in the main file, the dyadic smoothing, L^1 convergence, L^p
interpolation, translation continuity and division by a positive
Hölder B are sound.

The normalization proof is substantial: it gets uniform necessary
window weights, connects high row/column masses by a 1/3 branching
argument with safe backgrounds, controls 2x2 wedge determinants,
and proves the trace near 1 by long dyadic doubling. Frequency
smoothing uses the two-height identity to control near ties
before fixing the maximum condition; after stopping both arms,
fixed first/last digits let the two variable tail factors separate.
The 64 independent pairs and mixed-derivative oscillatory integral
give the required coarse nonconcentration in the continuum multiplier.
The Fourier exponents in (14),(15),(19),(20) have the claimed signs.
I checked these structural mechanisms and found no concrete false
analytic implication. I did not reproduce every uniform estimate,
or run periodic/check.py, or independently reconstruct the full
normalization and max-conditioned smoothing from raw inputs.
The claim should remain a mathematical proof submitted for review,
not a theorem made certain by its finite 9,840-word checker.

### #133 positive density and power lower bounds

Read positive/README.md, marker.md, arms.md, powers.md. The
density-point argument is valid conditional on #132 and the
anti-concentration lemma: on a fixed positive fraction of arbitrarily
small intervals D is bounded below by a positive scale-dependent
amount; hence a Lebesgue density point of the D=0 set cannot occur
there. Support of the derivative measure on the closed periodic-
maximum closure follows from the same weak convergence. The marker
argument correctly uses nonnegative mollification, a lower mass,
uniform L^p bound and only then the density-point argument.
The exponents in powers.md are algebraically consistent (when
sigma=0 A=G=D/(1-D)). I did not independently establish all
uniform splice/count bounds in the turning/good-interval subranges
or the anti-concentration proof for variable word lengths independently
of #132; nor the original exact interval-coverage dependencies.
These new conclusions inherit all earlier analytic assumptions.

No complete independent verification of #130–133 as whole PRs is
claimed. The finite checks and the narrower zero-derivative
derivation are separately auditable. No merging or repo edits were
made by this reviewer.

## Replay (narrow checks)

```sh
python3 -BS interpolate-check.py | diff -u interpolate-results.json -
python3 -B independent-d-lower.py | diff -u independent-d-lower.json -
```

The second command uses ../public-fiber-410/inner.bans from the
separate frozen batch. Its guard, all crossing positions, and
bi-infinite graph were independently verified in that batch.
The proximity and dimension inputs in items 1–2 above are likewise
from the frozen separate batch; no new Codex numerical interval
receipt was used.

### Additional independent binary-pressure cross-check

independent-binary.py independently reconstructs the two binary
pressure bounds using 80 rational bins, 64 iterations and
integer tenth-power rounding on a dyadic grid 2^36, with every
closed bin intersecting the ratio image included. Its exact
output 219449741026 > 2^36 (avoid13/31 lower) and
27252718491 < 2^36 (digits1/2 upper) confirms the fetched
interpolate checker without relying on its bin partition or
rounding code. Replay:

```sh
python3 -B independent-binary.py | diff -u independent-binary.json -
```
