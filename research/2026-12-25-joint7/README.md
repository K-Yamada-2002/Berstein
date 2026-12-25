# Shortest safe joint envelope of the two 4.289 six-local maxima

2026-12-25 JST; pinned main `688bf3a709898625e204203ef38fb0f0be33118f`.
This proves a background-language structural result, **not an interval of
the spectra, a gap, or closure of a table**.

Let A and B be the two maximal reversal-symmetric six-local backgrounds
containing S6 at cap 4.289 from the accompanying six-local classification.
They are incomparable, and their exact maximum heights are √165/3 and
(10820−372√10)/2249 respectively. There is a shortest-memory simultaneous
safe SFT envelope J which contains both strictly, has the same sharp
height cap as B and requires only these 9 minimal forbidden words:

    111312 12131 13121 1313 2113122 213111 21312 2213112 3131

The maximum length is 7. The actual length-seven languages have
1949, 1931 and 1957 words respectively (A,B,J). The envelope's seven-word
set is exactly the union of the two input sets. The strict witnesses
are 1211312 in J but not A, and 1122131 in J but not B. Every shorter
finite-memory SFT containing both has height exceeding 4.289:
`audit7.json` records a bi-infinite periodic-tail witness whose every
length-six factor is in the union of the two actual six-word sets.

## Verification

The checker `audit_union.py` recomputes raw literal de Bruijn graphs and
bi-extendibility, checks exact union equality at length seven and six,
and independently verifies the periodic witness for length-six
impossibility. On the envelope, 64 rounds of integer outward-rounded
bounds on the 10^24 grid examine all 656 central-3 edges (671 raw
states): 654 strict below the radical and 2 tied maximizing edges.
For the two extremal tied edges, the actual periodic tails from the raw
graph's alternating lexicographic order give exactly the stated radical
via positive quadratic fixed points. Centers 1 and 2 have height <4.
No discovery rounding, endpoint tolerance, or interval table is used.

Run Python 3.10+ standard library:

    python3 -B audit_union.py union7.json | diff -u audit7.json -

To regenerate discovery independently of the saved result, copy
`discover_union.py` into a temporary directory, then run
`BERSTEIN_REPO=/absolute/path/to/Berstein python3 -B discover_union.py 7 /absolute/path/to/six-cap-package/audit-4.289.json`.
This uses the main width/maxima.py to generate a proposal. The original
classification and exact replay supply the literal A and B lists.
