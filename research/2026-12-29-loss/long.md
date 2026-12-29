# Forbidding very long strings and counting written digits

Continue [the count of exclusions](number.md). We prove the
other direction of (5) for $Y\supseteq X$. In particular none
of the forbidden strings of $Y$ occurs in $X$.

## Short and long exclusions for an outer model

Use $l=\lceil\log_2(1/r)\rceil$ and take $r=(a/M)^{1/\delta}$
with $a>0$ small. Let $D$ be a fixed large integer with
$Ds>2s+1$. Increase it if needed so that every constructed high
word $C$ has length less than $Dl$. Call a forbidden word short
if its length is at most $5Dl$.

For each short excluded word, discard all high words whose
central core occurs in it. Only $O(1)$ are lost per exclusion
by the separation of centers for cores. Thus choosing $a$
small after fixing $D$ leaves $\gg r^{-\delta}$ high markers
of total weight $\gg h$ with $h=r^{2s-\delta}$.

Use the protected pieces of $X$ in [the insertion argument](switch.md),
this time taking the lengths in a disjoint progression from
$10Dl$ through $K/h$, with $K$ large and fixed. For each longer
exclusion use only its prefix of length $5Dl$. Remove protected
pieces containing any length-$Dl$ part of one of these prefixes.
At each selected output length, their total removed weight is
$$
        O\big(M l (K/h) 2^{-sDl}\big)=o(1).
$$
Indeed for each of the $O(Ml)$ strings and each position the
string itself has weight $O(2^{-sDl})$ and the two flanks have
bounded sums by the [uniform word estimate](bounds.md).
Here $M\ll r^{-\delta}$ and $\delta+2s-\delta=2s$.
The protected pieces still have total weight $\gg K/h$.

Concatenate alternately the remaining pieces and high markers.
One can repeat any finite concatenation periodically. No short
forbidden word appears. Otherwise for each marker it meets, the
occurrence cannot touch both flanks outside the common core
since those cores were discarded. Replace each high marker
independently by $A$ or $B$ to keep the occurrence. The result
belongs to $X$, impossible. No longer forbidden word appears
either. Its tested prefix can meet at most one marker and must
have at least $Dl$ consecutive digits within one protected
piece. Such a piece has already been removed. Testing *one*
prefix per long exclusion prevents an unbounded charge for the
number of possible substrings of an exceptionally long word.

The sites above $q$ determine all marker centers in a finite
concatenation by the guards, even using all-2 padding just to
read the heights. The scale decoder recovers the boundaries.
The same last pressure estimate of [the insertion proof](switch.md)
gives $d(Y)-s\gg h$ as required.

## Cost measured in digits

Replace the number of exclusions $M$ by a budget $T$ for the
sum of their lengths. Then each infimum in (5) has order
$$
                   (\log T/T)^\alpha .                         \tag{6}
$$
For the upper bound take the construction of (5) with
$M=\lfloor b T/\log T\rfloor$ for a sufficiently small constant
$b$, using the proved $O(\log M)$ length bound. For both
lower bounds use $r=(a\log T/T)^{1/\delta}$. Every charged
word in the inner proof and every short word causing a loss
in the outer proof contains an entire core of length $\gg l$.
The number of words that can do so is $O(T/l)=O(T/\log T)$.
This also bounds the number of long words used in the removal
estimate. All these constants can be taken independent of small
fixed $a$ for $T$ sufficiently large depending on $a$. This is
exactly the counting condition in the preceding proofs, for
sufficiently small $a$.

The results give lower bounds even if the sizes, lengths and
orientations of the exclusions are chosen jointly. They concern
literal forbidden words. A small labelled presentation is a
different resource, addressed [separately](states.md).
