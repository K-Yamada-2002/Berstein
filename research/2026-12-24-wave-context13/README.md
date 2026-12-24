# A strict 13-local relaxation of X (2026-12-24 evening)

**Structural and candidate-entry result, not a closed interval proof.**
Continue the contextual relaxation of Wave13 from the 11-local
background X (its exact input in receipts/X.json). X has 11 common
Hazel restrictions plus the 11-digit reversal pair
32112131123/32113121123. Hold the Hazel11 restrictions fixed,
allow selected two-sided one-letter contexts of that reversal pair,
and forbid the rest. The threshold is the current exact lower
endpoint t=4.3118997824499431300111733. The family does not purport
to contain all possible 13-local SFTs.

Exactly nine context reversal orbits occur in the unconstrained
Hazel11 language. The exact list and bit order is in deeper.jsonl.
Of the 512 possible masks, precisely 256 are safe and 256 unsafe:
the unique maximal safe mask is 510, permitting eight contexts.
The only forbidden context necessary is the reversal pair

    1321121311231 / 1321131211231.

The maximal candidate Y is thus again only 13 bans, Hazel11 plus that
pair. Its 52-state recurrent suffix graph has 124 edges. Its exact
maximum height over every position of every allowed bi-infinite word is

    (89720 − 2900√10)/18681 = 4.311835275708565...

Two edges attain this maximum with outward arms
12112323(1323)^∞ and 1123(1323)^∞, central 3, up to reversal.
The 122 other edges have strict 100-digit rational upper bounds
below this value; the period matrix gives the exact displayed radical.
Primary search enumerates the safe masks using exact rational
alternating-greedy tail extrema.

Independent literal context verification (no prefix DFA, no greedy
tail calculation) enumerates all n−1 digit words, builds all legal
de Bruijn transitions, trims bi-extendible components, computes
min/max CF enclosures by monotone integer interval recursion on
Q=2^60 (32 steps). Y has 423,056 live literal vertices and 1,236,215
edges; maximum upper bound is
4971207613686797451/1152921504606846976 < t. The single excluded
context, allowed *alone*, has maximum lower bound
4971281984896124587/1152921504606846976 > t.
All nine actual context orbits and every one of the eight permitted
contexts recur in Y. The other masks follow by elementary inclusion
monotonicity. This certifies the stated complete contextual family
independently of mask enumeration.

Strict inclusions X ⊊ Y ⊊ Hazel11: all new constraints are more
restrictive than Hazel11 but each newly forbidden word contains a
word forbidden by X. The word 32112131123 occurs in Y, not X, while
the newly forbidden pair occurs in Hazel11, not Y; verified in the
independent literal core.

**Memory lower bound.** The old Hazel extremal witness with arms
1123(1323)^∞ and 12112(3132)^∞ and central 3 has value
(13369 − 452√10)/2769 > t. Every length-12 window in this eventual
periodic bi-infinite word occurs in Y (enumerated exactly and checked
in the literal graph). Thus every SFT of forbidden length ≤12
containing Y also admits that witness and is unsafe at t. Length13
is necessary for a safe SFT containing this particular language,
not for proving spectral intervals by other methods.

## Physical candidate entries

The chart W80,D192,T64,scale2.42,memory1,group23+12 has 72 grouped
states. Three exact physical bindings pass the full independent
rational and directed-integer noncentral and padding guards at
threshold 4.31184, radius24:

| outward pairs | row:atom | inward potential band |
|---|---|---|
|112 / 12111|299701:44|[4.311858933788078652035365,4.311945609739630347611930]|
|1121 / 1212|311419:144|[4.311874666028217167601113,4.311919356954876117452456]|
|11111 / 1231|17723:147|[4.311877005794898276618038,4.311908578995109032882752]|

These are not interval inclusion until an entire fixed successor
table passes the exact verifier. No change to any interval record.

Reproduce with `bash replay.sh /path/to/Berstein /fresh/output-dir`
(C++17, Python3 and Node). Base main 5aaf163. All receipts compare
byte values/parsed JSON exactly.
