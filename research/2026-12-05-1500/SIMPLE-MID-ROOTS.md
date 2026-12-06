# Two simple mid-interval roots with no long forbidden words

These are guarded entries only until the whole successor table closes. In
particular, they do not extend the verified interval containing 4.52.

## [4.24589, 4.24591], forbid only 131

A targeted pair census on the old asymmetric root 11111131 / 111232 had
six apparent bulk successes and **none** with two infinite legal arms.
For example, adding 1131 and 2131 to the base 1313,3131 forbids every
possible digit immediately preceding 131. The chronological left arm
starts with 131 when read from its far side, and cannot be extended
outward. The short suffix overlay's first required row failed after
21 checks. A vacuous near-root guard is not evidence that a candidate
has any legal realization.

Change the root instead of adding more exclusions. With the single
palindrome 131 forbidden, the outward prefixes 11121 / 11112 have one
whole physical entry on [4.24589, 4.24591], geometry 257, ratio bin +1,
type 13. The first two digits of each arm are binary, so a local test
one or two digits from an unmarked 3 never meets the mark. Two neighboring
1s are impossible; one tail is therefore at most 4/9, while the other
is at most 19/24. The universal cap is 305/72 < 4.24589. Independent
radius-20 Fraction and directed-integer checks provide a separate control.
The single forbidden word permits simple padding by 2s.

## [4.19999, 4.20001], forbid 131 and 313

At a noncentral 3, use the same ternary tail bounds [1/4,4/5] and 19/24
as in the 4.1 note. If its neighboring digits are 1 and 2, then on the
1-side the next digit is 1 or 2, because 313 is forbidden. That tail is at
most [0;1,2,4/5] = 14/19, and the 2-side is at most 4/9. The resulting
upper bound is 715/171 < 4.19999. With neighbors 1 and 3 the earlier bound
1279/312 applies, and if both are at least 2 the bound is 3 + 8/9. The
binary starting prefixes 11 / 11 ensure no near rival can use a
condition crossing the marked 3. Thus the same two rules under which 4.2
was already known as an exact point should be tried before adding any
third word. The fixed-certificate question remains separate.

The supplemental replay sources are in `kit/oriented-followups.tgz.b64`. Decoded gzip TAR SHA-256: `938944be2f0c0f02b351e6ea6a3062b62055893b6cb6d283f867b1ae18d44ec7`.
