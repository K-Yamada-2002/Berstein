# Departure equality and parity descent to least period 18

Extends [periodic departures](../2026-12-29-departures/README.md) from least period 16 to 18. For every primitive periodic orbit w with least period ≤18 and every t in [4.1,4.312], one has D₊(w)≤t iff P₊(w)≤t and similarly in reverse, with the definitions and hypotheses of that earlier theorem. For all such one-parity periodic maxima b in the hard band J₀=[4.127328,4.216371], one has b in S by strict descent. In particular the [derived-set reduction](../2026-12-29-departures/derived-sets.md) holds with N=18: if either identity S=L' or M'=M'' fails at some t in J₀ outside S, every suitable exact overlap graph must contain a nonprincipal recurrent SCC all of whose periods exceed 18. This is a necessary condition, not a new covered parameter band or true spectral gap.

The earlier separator theorem handles all t outside J₀ without any period bound; hence the new period enumeration only needs maxima b≤4.216371 and ternary digits (a digit 4 forces height ≥4.4). Binary cycles belong to the principal class and trivially admit departures in both directions below 4.1 by replacing a digit while staying binary and then going to all 2s. The three-site obstruction from the earlier package covers every both-parity orbit, including every odd-period orbit. We additionally verified strict descent for every one-parity orbit with 4.1≤b≤4.216371, a slightly stronger statement than needed.

## Finite enumeration and independent count

For an infinite continued fraction with positive digits ≤3 the hull J=[.263,.792] is invariant under x↦1/(d+x), d=1,2,3; all tails lie in J since the interval is trapping and the maps contract uniformly. Exact lower bounds on Perron height at a 3, taking up to six digits on each side, yield 45 minimal necessary forbidden words. Each is checked by the Fraction script `enumerate_bans_hi.py`. Its deterministic automaton is the longest proper suffix of the current history that is a prefix of a forbidden word, or refusal if a forbidden suffix has appeared. It has 240 states. Every bilateral cyclic word avoiding the necessary bans has a unique compatible bi-infinite state sequence: reading at least the longest proper prefix length synchronizes any legal state to the longest suffix of the digits just read. Conversely every closed automaton path determines such a word, so trace(A^n) counts the labeled n-periodic words exactly, with parallel digit edges counted separately. If P(n) is the number of primitive rotation classes of least period n then trace(A^n)=sum_{d|n} d P(d). This provides an independent exact count of all needed classes, rather than trusting the search recursion's output count by itself. In particular P(17)=4,344,693 and P(18)=11,911,110.

The primary checker enumerates only strict lexicographically least primitive rotations using the Lyndon recursion and necessary automaton, verifies each output's strict minimum against every other rotation, checks wrap-around legality by reading the longest proper prefix length, and matches the trace count. The independent `period_count_independent.cpp` instead enumerates greatest rotations and computes direct continuants. It independently checks the exact height/parity count without the primary checker's matrix conjugations. Indeed for the digit matrix product of a primitive n-cycle, determinant (-1)^n, trace T, and lower-left entry q for the chosen rotation, the two fixed fractional tails give Perron height sqrt(T²−4(-1)^n)/q. This follows by solving the two quadratic fixed points of the period map; the opposite fixed point is the negative backward fraction. The maximum is attained at every rotation minimizing q. Both the cap comparison and the parity maximizer test are therefore exact integer comparisons; no approximate periodic height decides exclusion. A 17-word's maximizing sites occupy both parities when repeated twice. For 18, unequal minimum q on the two parities characterizes the one-parity cases. The 128-bit products are safe: entries are bounded by 4^18, and all exact squared discriminants are multiplied by at most 4.3²·10^12, well below 2^127. Reciprocal-rounding products on Q=1e18 are also below 4Q².

The independent count is:

| n | primitive necessary-language classes | nonbinary | b≤cap nonbinary | one-parity below cap | 4.1≤b≤cap | one-parity in latter range |
|---|---:|---:|---:|---:|---:|---:|
|17|4,344,693|4,336,983|4,336,457|0|2,302,437|0|
|18|11,911,110|11,896,578|11,895,046|11,886,719|6,555,490|6,553,351|

The primary checker's strict-descent count is exactly 6,553,351 at n=18. Its descent test uses an inward retained state with cap strictly below its lower enclosure of b, and an all-2 ending; all phases of the periodic half are tried. The earlier theorem's concatenation and approach-from-below argument then gives b∈S. The count independently verifies that no one-parity class in the stated height interval is missed.

## Departure proof and replay

For each accepted orbit at both period lengths, all phases are available for initial departures. A departure with a difference of 2 is separated directly by digit 2; adjacent differences are tested in the same ordered-exit arithmetic as the earlier departure package. For every actual cap t≥b in J₀, partition it into closed finite rational cells beginning no higher than the periodic maximum, extending until a direct padded departure is available for all higher caps. At a cell's upper cap, necessary outward arithmetic excludes impossible adjacent departures; otherwise an ordered periodic separator or direct padded departure is sought with lower-cap guard. For strict guards and intermediate arm values the same analytic argument as the earlier departure proof gives the infimum statement at every real t in the cell. No branch is excluded by a computational timeout: inconclusive finite cases are deferred to the finer checker, and lack of an explicit successful fine receipt would leave the orbit unproved. Reversal yields the other direction. The original proof also handles a separator equal to a periodic path even if the original mismatch site moves farther out.

Primary decimal checker: n17 1,930,793 tested after direct shortcuts; 249 deferrals, each passed the 60-decimal-digit fine checker (4,156 bounds, 2,023 visits, longest stem 263, longest period 220). n18 1,642 tested after direct shortcuts, zero deferrals. The remaining classes either lie outside the cap or have an explicit direct inward witness; the one-parity strict descent witnesses are also sufficient ordinary padded departures at or above b after reversal. The primary search records all structural choices in a deterministic executable exact checker, not a claim based on floating-point height plots.

## Reproduction

From this directory:

    set -eo pipefail
    w=$(mktemp -d)
    (cd "$w" && python3 -BS "$OLDPWD/enumerate_bans_hi.py" 24 > enumerate-hi.txt)
    for f in enumerate-hi.txt enumeration-hi.json automaton.hpp; do diff -u "$f" "$w/$f"; done
    c++ -std=c++17 -O3 departure_extended.cpp -o "$w/main"
    c++ -std=c++17 -O3 period_count_independent.cpp -o "$w/count"
    "$w/count" | diff -u exact-count17-18-full.txt -
    "$w/main" 1 16 count | diff -u count-check.txt -
    "$w/main" 17 18 | diff -u extended17-18.txt -
    python3 -BS fine.py < extended17-18.txt | diff -u fine17-18.txt -

A second exhaustive run uses binary dyadic Q=2^60 and UBSAN, with separately rounded invariant hull, cap endpoints and all-2 tail enclosure. It repeats all cycle representatives and all path/height tests, with independently different subdivision outcomes (244 n17 deferrals rather than 249, n18 depth 41 rather than 29). All accepted, parity and strict-descent counts agree. All 244 independent dyadic deferrals then pass the 60-decimal-digit checker (4,041 bounds, 1,972 visits). No n18 deferrals. UBSAN reports no undefined behavior. The full replay took 14m33s wall time.

    c++ -std=c++17 -O3 -fsanitize=undefined -fno-sanitize-recover=all departure_extended_dyadic.cpp -o "$w/dyadic"
    "$w/dyadic" 17 18 | diff -u extended-dyadic17-18.txt -
    python3 -BS fine.py < extended-dyadic17-18.txt | diff -u fine-dyadic17-18.txt -

No Lean result. No claim of global M'=M'' or S=L'.
