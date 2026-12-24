# Exact contextual relaxations of Wave13 (2026-12-24 evening)
 
**Structural and point results; no new interval.** Rather than adding
synchronized excursions, relax one reversal orbit of the 13 old Wave
nine-local forbidden words at a time, controlling the left and right
one-letter contexts of each occurrence. All other old restrictions
remain unchanged. Every replacement forbidden word contains a removed
old word, so the old safe language is preserved. This is not a claim
about arbitrary SFTs or arbitrary simultaneous changes to old bans.
 
## Finite classification
 
Let (U) be the lexicographically first word of the relaxed reversal
orbit. Remove (U,U^R). For each recurrent word (aUb) (including
the reversed orbit), (a,b\in\{1,2,3\}), identify it with its reversal.
Permit a subset of these contexts, forbid the rest and their reversals.
Omitted contexts not recurrent in the relaxed graph cannot occur anyway.
The bit order and exact candidate restrictions are in [scan.jsonl](receipts/scan.jsonl).
 
At any threshold from 4.31185 through the recorded lower endpoint
4.3118997824499431300111733, each of the seven families has exactly
one maximal safe permission mask:
 
| relaxed word | recurrent contexts | maximal mask | safe masks | cap of maximum |
|---|---:|---:|---:|---:|
| 111213112 | 9 | 27 | 16 | 4.311288812990007 |
| 111312 | 9 | 0 | 1 | old B |
| 1313 | 9 | 0 | 1 | old B |
| 211213112 | 9 | 255 | 256 | 4.311667730243656 |
| 21131212 | 9 | 4 | 2 | 4.311273520830394 |
| 21131213 | 9 | 0 | 1 | old B |
| 21312 | 6 | 0 | 1 | old B |
 
The mask is a context set, not a count of newly realized words.
The primary finite search computes exact rational extrema on a suffix
automaton using alternating lexicographic order, testing safe supersets
and pruning unsafe supersets by monotonicity. The independent
`independent.cpp` constructs the complete literal length-(n−1) context
graph by enumerating base-three words, checks each shift, trims the
bi-extendible core and computes both-direction minimum/maximum CF
intervals by outward integer recursions on Q=2^60 for 32 steps.
It uses neither the suffix automaton nor greedy CF extrema. All 68
independent cases pass: 7 relaxed full context lists; 7 maximal masks
(with all selected contexts occurring); 47 excluded singleton contexts
strictly unsafe even at the current lower endpoint; plus containment
and alternative-threshold checks. Every subset of a maximal safe mask
is safe by language inclusion; any mask using an excluded context
contains that unsafe singleton language. Thus this is a complete
classification of the specified families. The nearest unsafe singleton
lower bound is 4971281984896124587/1152921504606846976,
strictly above the cutoff. All comparisons use rationals; decimal
presentation is approximate.
 
## A compact larger safe language X
 
The main maximal mask 255 simply replaces the two extra restrictions
211213112,211312112 of Wave13 by the two 11-letter restrictions
32112131123 and 32113121123. Equivalently take the old Hazel11
restrictions and add exactly these two rare contexts. The new language
X has 50 recurrent suffix states and 118 edges. Its exact maximum over
all positions of all bi-infinite allowed sequences is
 
    8535013/1778803 − (1094661/7115212)√10
    = 4.3116677302436559...
 
Two extremal edges are tied, with outward arms
1123(1323)^∞ and 121122131123(1323)^∞, up to interchange, at central 3.
All other edges have strict exact 100-digit rational upper bounds
below the extremal value; CF period matrices give the quadratic
expression. A wholly separate literal-DP graph of 49,547 live vertices
and 144,776 edges gives upper bound
4971014446917304301/1152921504606846976 (<4.31185).
 
Strict language inclusions hold:
Wave13 ⊊ compact72 ⊊ X ⊊ Hazel11. For each relevant inclusion,
every forbidden word of the larger language is absent from the smaller
one, as verified by recurrent word acceptance or by containing an old
forbidden substring. For strictness, compact72's separating word from
Wave13 is in the preceding excursion result; e.g. 1211213112 occurs
in X but compact72 excludes it; 32112131123 occurs in Hazel11 but X
excludes it. Exact witnesses and raw checks are in the receipts.
The 17-ban mask187 preserves old cap B exactly and mask191 has cap
(230534605−7392441√10)/48050782≈4.311223363057592; their exact periodic
ties and independent upper bounds are included. 
 
**Why the longer context is necessary for this particular enlargement.**
The old Hazel maximum has arms 1123(1323)^∞ and 12112(3132)^∞ at central 3,
with exact value (13369−452√10)/2769 above the current lower endpoint.
There are exactly 20 distinct length-10 windows of that bi-infinite word.
All 20 occur in X (independently checked in the literal recurrent graph).
Thus any SFT specified by forbidden words of length at most ten and
containing X must admit that entire old Hazel witness: each possible
forbidden factor of length at most ten occurs in X. Such an SFT cannot
have maximum at or below the current endpoint. This is a length-11
necessity for **superlanguages of X**, not for interval inclusion.
 
## Physical entries and one actual common spectral point
 
The X chart (W80,D192,T64, scale2.42,memory1, group23+12) has three
candidate entries. The best, 112/1212 (row121868:120), binds exactly to
the inward interval [4.311828923739909208905127,4.311918920234987812002274],
with a potential gain of about 7.09×10^-5. Both independent finite-guard
programs at radius24 and threshold4.31168 pass the entire guard and
padding checks. Two further entries 112/12111 (121621:44) and 1121/1212
(132859:144) also pass. Only their **physical entry, ratio and guard**
have been proved; no fixed successor table is claimed closed.
 
There is also an actual point of L∩M inside the first entry and
strictly below the current lower endpoint:
 
    x = (205685471754856751075−2265330288606√2)/47702212345987655647
      = 4.311864344138676373695361...
 
Take central 3, left outward word 1121113222222211213112 and right
outward word 12121333213, with all-2 infinite tails on both sides.
The new legal word 211213112 actually occurs on the left. The existing
independent exact two-period witness script checks every noncentral
3-height by rational comparisons in Q(√2); all others are <4. Both
arms avoid X's bans. Increasing all-2 padding of the finite central
word and concatenating those blocks gives classical Lagrange limsup
x (each central position converges to x and finitely many types of
noncentral 3 positions converge to strictly smaller values).
The bi-infinite all-2-tailed word directly realizes x in M.
This certifies a point, not a neighborhood and not a spectral gap.
 
Run `bash replay.sh /path/to/Berstein /fresh/output-dir` with Python3,
C++17 and Node. Pins: base main 5aaf163.
The interval ledger, figures and upstream remain unchanged.
