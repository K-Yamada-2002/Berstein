# An exact maximum-height formula for a rare forbidden-context chain

2026-12-24 evening. **A structural theorem about safe backgrounds,
not a new spectral interval.** This continues the 11-local X and
13-local Y contextual relaxations from Wave13. All backgrounds in
this section preserve the 11 old Hazel bans; the moving extra bans
control progressively longer central windows of the old extremal
bi-infinite word. The interval ledger, figures and upstream are
unchanged.

Write \(F_w(x)=[0;w,\text{tail }x]\), the usual CF fractional-linear
map. The exact maximum of the old Hazel11 language is
\(C=(13369-452\sqrt{10})/2769\), attained on the bi-infinite
word with outward arms \(1123(1323)^\infty\) and
\(121123(1323)^\infty\) around the central 3. Notice the **same
periodic tail** on both arms (but different finite stems).
Let \(L=1123\), \(R=121123\), \(P=1323\),
\(z=[0;\overline{P}]\).
For \(k\ge5\), take the old extremal word's window from position
\(-k\) to \(k+2\), counting the marked 3 as position 0. Denote this
word by \(U_k\); its length is \(2k+3\). Forbid \(U_k\) and its
reverse in addition to the old Hazel11 bans. Call the resulting
background \(X_k\). The previously proved length-11 X is the same
construction at k=4 (handled separately); length-13 Y is \(X_5\).

## General formula (all k≥5)

Put \(m=k-4=4r+e\) with \(r\ge0\) and \(1\le e\le4\). Define
the four eventually periodic alternative tails
\(v_e=[0;D_e,\overline{T_e}]\):

| e | stem D | period T | exact value v |
|---:|---|---|---|
|1|2|3132|(-5+2√10)/3|
|2|12131133|1323|(21040−2√10)/28597|
|3|1333|1323|(219−2√10)/277|
|4|132213112|3132|(219249−2√10)/283277|

Then the **exact maximum over all positions in all allowed bi-infinite
words** in \(X_k\) is

\[
 C_k=3+F_L(z)+F_R(F_P^r(v_e)).
\]

In particular \(C_k\) is strictly increasing to \(C\). Here is a proof
with finite, exact graph checks.

### 1. The two extremal edges suffice

The old 35-state recurrent suffix graph has exactly two labeled
central edges attaining C:
\((211,3,2113)\) and \((21,3,213)\).
Their respective outward maxima are (L P^∞, R P^∞) and the swapped
pair. The 80 remaining edges have exact rational 100-digit CF upper
bounds all below 4.301923, strictly below the first candidate at k=5.
This follows by independent choice of extremal allowable past/future
digit strings for each labeled edge. Legal CF tails are ordered by
alternating lexicographic order: at the first differing digit the
tail with smaller digit at odd position is larger, and even position
reverses this. Extremal choices are eventually periodic in the finite
graph and their finite rational enclosures are exact.

For each of the two edges and each side, consume the indicated finite
stem L or R. The residual one-sided digit language is **exactly** the
same as the old forward suffix state's (3,) language. Four finite
product-of-subsets BFS comparisons prove this at all lengths:
35 reached pairs on each comparison, with no difference in legal
digit menus. These claims concern the entire continuation languages,
not just their extrema. All four graph/edge checks are reproduced by
formula.py. Separately the active-prefix-set interval-DP checks below
reproduce the maxima numerically with rigorous enclosures.

### 2. Exact next-best common tail

Starting from suffix state (3,), the maximizing choice sequence
1323 returns to (3,) with the same parity. The states on this
four-edge cycle, legal digit menus in decreasing CF order, and
next-best digits are:

| state | order | next-best |
|---|---|---|
|(3,)|1,2,3|2|
|(3,1)|3,2,1|2|
|(3,1,3)|2,3|3|
|(2,)|3,2,1|2|

At every position the maximal tail has a next-best legal digit. For
a tail required to differ from \(P^\infty\) within its first m
digits, the largest possible tail must agree for m−1 digits, use the
next-best digit at position m, and then greedily maximize all
remaining digits with the proper parity. Any earlier first mismatch
gives a strictly smaller CF. The four resulting legal branches are
the D and T words above (finite graph cycle verification in formula.py).
Thus the exact maximum tail under this exclusion is \(F_P^r(v_e)\),
strictly increasing with m.

### 3. Which side should be changed?

At an old extremal central edge, both outward stems together with
their common first m maximizing tail digits would create U_k or its
reverse. At least one of the arms must therefore differ before this
boundary. An arm differing before its finite stem finishes is worse
in alternating lex order than one retaining the stem and changing
the final tail digit. The preceding exact next-best calculation
bounds either changed arm. If both are changed the sum can only
decrease further, so the best sum possible is the larger of changing
the left or the right alone.

The two even-length stems have CF matrices in the convention
\((p,p_{-},q,q_{-})\):
L : (10,3,17,5), R : (44,13,61,18).
For any \(x<y\) in [0,1], the positive difference
\(F_w(y)-F_w(x)=(y-x)/((q+q_{-}x)(q+q_{-}y))\)
is strictly smaller for R than for L.
Therefore the right-stem modification is always the better choice.
The same statement holds with sides reversed at the second old
extremal edge.

### 4. The upper bound is attained in X_k

The candidate bi-infinite word has central 3, outward left
\(L P^\infty\) and right \(R P^r D_e T_e^\infty\).
The old graph permits it by the preceding branch construction.
There is exactly one occurrence of the old nine-digit core
211312112 or its reverse, at offset −3, across the center.
This last fact is uniform for all r: every old forbidden word
has length ≤9; every 9-window in a run of length-4 periodic
blocks either lies within the periodic part, crosses one seam,
or (when r≤2) crosses both seams. The finite direct literal tests
in formula.py check all four phases and r=0,1,2,3 against the
entire old ban list and exactly this single core occurrence.
For r≥3 no 9-window crosses both seams; all one-seam and pure
periodic windows already occur in these finite tests. The infinite
left/right periodic tails are covered by six repeated blocks at
each end. The old unmodified hazard also has exactly that one core occurrence
(checked with both periodic tails padded by six blocks); hence every
U_k and its reverse contain a unique such core. If U_k occurred in
the modified word it would have to be centered at that same core.
But the modified right arm differs inside its prefix of length k+2.
An occurrence of the reversed window would require the reverse core,
which is absent. An occurrence elsewhere would require a second core. Thus the candidate belongs to X_k, and
attains the displayed upper bound. The nonextremal-edge bound from
step 1 is always smaller: the k=5 candidate is already larger, and
the next-best common tail increases with m. This proves the formula
for every k≥5, without extrapolating a finite numerical scan.

### 5. Quantitative approach to C

\(F_P(x)=(24+7x)/(31+9x)\) has fixed points
\(z_\pm=(-4\pm2\sqrt{10})/3\), with \(z=z_+\).
Its cross-ratio multiplier is
\(\rho=(19+6\sqrt{10})^{-2}\):
\((F_P(x)-z)/(F_P(x)-z_-)=\rho(x-z)/(x-z_-)\).
This follows by direct algebra (or the fixed-point multiplier
\(F'_P(z)=1/(31+9z)^2\)).
Writing \(u=F_P^r(v_e)\),
\[
 C-C_k=\frac{z-u}{(61+18z)(61+18u)}.
\]
Consequently the gap decays geometrically with multiplier \(\rho\)
once per four additional tail digits, or eight additional digits in
the forbidden window. Strict monotonicity also follows from the
later possible first mismatch at k+1. These are closed expressions
in the quadratic field Q(√10); formula.json provides exact
coefficients and rational sign bounds.

## The precise current-cutoff crossover

At t=4.3118997824499431300111733, C itself exceeds t.
The single-pair background at k=21 (length 45) has

    C_21 = 66181524020209132/13792403369541693
            − (10609541053493636/68962016847708465)√10,
    C_21 − t ≈ −9.5091432799996×10^-18.

At k=22 (length 47) the same single-pair pattern has

    C_22 = 8504890514382538736761/1772441513319237468773
            − (1363416548707105745236/8862207566596187343865)√10,
    C_22 − t ≈ +3.759149346468221×10^-18.

Exact sign comparisons are by rational squares. Strict increase
of C_k proves k=21 is the last safe **single-window pair of this
particular chain**; all k≥22 are unsafe at t. This is not a lower
bound on the connected component endpoint or a new gap.

## Complete finite contextual classification through length 47

Starting with X11, at each step relax its most recent extra pair by
considering the actual 2-sided one-letter contexts in the original
Hazel11 language, identifying reversals, and permit a subset of
those contexts. At each stage check each singleton, then permit the
union of all safe singletons. When that union is safe, monotonicity
proves it is the unique maximal safe mask: any subset remains safe,
any mask containing an unsafe singleton is unsafe. Chain starts
at the independently classified Y13 and performs this check from
15 through 47. Every stage through length45 requires exactly one
extra pair and matches the formula above; at length47 precisely
two contexts must be forbidden. The two unsafe singletons admit,
respectively, the original Hazel extremal word (cap C), and the
single-pair k=22 optimum (cap C_22). Their specific central contexts
are confirmed in formula.json. Both exceed t; this explains why
the one-pair extension stops.

The union of the seven remaining allowed contexts at length47
is safe. This maximum mask has 128 safe submasks, 15 bans
(Hazel11 + two reversal pairs), 145 suffix states and 378 edges,
with exact maximum

    12609890556865127/2627934300106934 − (2/13)√10
      − (1/6670910146425294)√165,

approximately 3.0373500629214×10^-19 below t. The two maximizing
edges have the indicated eventual-periodic arms recorded in
chain.jsonl; exact algebra and rational strict comparisons certify
the other edges. This finite 47-local result is no longer a
single-pair background and does not extend the general formula.

The table summarizes approximate distance t−cap (positive means safe):

| length | bans | recurrent suffix states | t−cap |
|---:|---:|---:|---:|
|11|13|50|2.32052e−4|
|13|13|52|6.45067e−5|
|15|13|54|7.06886e−6|
|17|13|59|1.26087e−6|
|19|13|62|1.60298e−7|
|21|13|64|4.46857e−8|
|23|13|66|4.90154e−9|
|25|13|71|8.74369e−10|
|27|13|74|1.11163e−10|
|29|13|76|3.09887e−11|
|31|13|78|3.39912e−12|
|33|13|83|6.06353e−13|
|35|13|86|7.70844e−14|
|37|13|88|2.14847e−14|
|39|13|90|2.35184e−15|
|41|13|95|4.15105e−16|
|43|13|98|4.80665e−17|
|45|13|100|9.50914e−18|
|47|15|145|3.03735e−19|

## Independent verification

The direct literal context graph used at lengths 11 and 13 is
impractical at length47. A second, independently implemented
active-prefix-set automaton (chain-independent.py) keeps **all**
currently matching proper prefix suffixes, not just the longest.
Upon appending a digit it extends every match, rejects a completed
forbidden word, keeps all surviving proper prefixes, and includes
the empty match. Induction on word length establishes that this
is exactly the legal continuation automaton. It trims vertices
without infinite past or future, and computes both-direction min/max
finite CF intervals by 96 monotone integer iterations on Q=2^160.
Each singleton and maximum is checked by strict interval comparison
to t, independently of alternating greedy extrema and of the
formula. Actual occurrence of every context, all strict inclusions,
and overlap of the independent max bounds with the explicit algebraic
receipts are verified. All 19 maximal cases (through 47) pass.

At every stage, independently check all length-(n−1) windows of the
old Hazel maximal bi-infinite word occur in the new maximum language.
There are finitely many due to eventual periodicity, with sufficiently
long repeated periodic tails covering all windows. Thus any SFT
containing the new language with maximum forbidden length at most
n−1 would admit the dangerous old extremal word, and cannot be safe
at t. This gives a sharp memory lower bound for a safe SFT
**containing each particular new maximum language**, not for any
spectral interval method.

Reproduce with `bash replay.sh /path/to/Berstein /fresh/output-dir`.
Requires Python3 only; pinned older Wave sources are in main at
5aaf163 and the previously independently checked 11/13-local
scan receipts are included as fixed inputs. The scripts regenerate
the chain, all independent exact checks, the finite formula
ingredients and cutoff comparison. No claim of interval closure.
