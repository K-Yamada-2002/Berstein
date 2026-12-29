# Verification and bounded searches

The source proof at 7cc4d21d98fc67d9bc76c3eaec28ca7e70615a50
was freshly replayed in a separate clean checkout:

    python3 -BS research/2026-12-29-heights/joins.py | diff -u research/2026-12-29-heights/verification.json -

It matched SHA-256
1d219b6d56aa15c8d0651923aa1e237a1eb6ecef61dabbe0380cd4b0f77c002d
in 18.307 s elapsed, 17.839 s user CPU. The receipt and measured run
are owner-replayed.json and owner-replayed.log.

From a checkout of main containing this directory, use Python3
with assertions enabled. Run the following with $ROOT the
absolute checkout path and $P this proof directory:

    python3 -BS "$P/audit.py" "$ROOT" | diff -u "$P/independent.json" -
    python3 -BS "$P/farey_verify.py" "$ROOT" | diff -u "$P/farey-audit.json" -
    python3 -BS "$P/dual_verify.py" "$ROOT" | diff -u "$P/dual-farey-audit.json" -

The first independent checker reads the long-established original
rational-pair and overlay datasets from main, the supplied 21 changes,
and compares the full signed-plan digest
484eb856c7678eb1357766218eac3a7458160ab43b6c2a6f2030d28a8d0e97ea
to the source. It uses direct reciprocal intervals at every competing
stem 3, forward integer matrix multiplication, explicit forbidden
completion tests, and checks the fold identity for each separator
including digit 3.

The two witness verifiers use compressed plain-text manifests. They
independently reconstruct each base and exact matrix, rebuild both
signed heights after increasing the final repetitions, verify the
Farey determinant and every necessary local guard; data supply only
choices (not numerical heights). The direct truncated intervals for
dual stems are outer enclosures. Both the original and dual labels'
arithmetic and the original primary product inequality are checked,
so the reversed-code equal-length subsystem construction does not
assume prefix-free reversed labels. Combined counts: 13,370 original
signed cases, 1,784 additional signed cases, 8,768 distinct q,
6,386 both signs, 2,382 only one. No upper/exhaustive statement is made
about unsuccessful q. Gzip is for storage only; file_sha256 in the
receipts is the digest of uncompressed witness text.

## Discovery, optional to replay trusted witnesses

In a disposable working directory (not the proof directory), run:

    python3 -BS "$P/targets.py" "$ROOT"
    g++ -O3 -std=c++17 "$P/farey_search.cpp" -o farey_search
    ./farey_search 10 < farey-targets.txt > farey-witnesses.txt
    ./farey_search 12 < farey-targets.txt > farey-witnesses12.txt
    g++ -O3 -std=c++17 "$P/farey_structured.cpp" -o farey_structured
    ./farey_structured 16 3 < farey-structured-targets.txt > farey-structured-witnesses.txt
    ./farey_structured 24 5 farey-structured-witnesses.txt < farey-structured-targets.txt > farey-structured-witnesses24.txt
    g++ -O3 -std=c++17 "$P/farey_structured2.cpp" -o farey_structured2
    ./farey_structured2 24 4 farey-structured-witnesses.txt farey-structured-witnesses24.txt < farey-structured-targets.txt > farey-structured-witnesses2.txt
    python3 -BS "$P/dual_targets.py" "$ROOT"
    ./farey_search 12 < dual-targets.txt > dual-witnesses12.txt
    ./farey_structured 24 5 farey-structured-witnesses.txt farey-structured-witnesses24.txt dual-witnesses12.txt < dual-structured-targets.txt > dual-structured-witnesses.txt

The unrestricted short joins have length ≤12. The structured
joins allow two partial prefixes (from one paired return label,
up to 24 digits each) and a middle of length ≤5. Joining two
consecutive paired labels before taking their partial prefixes
gave no additional signed cases in the matched 24/4 trial.
The dual search runs only on base points with missing signs and
uses the pinned source-dual data (compressed verbatim here).
Exact arithmetic with signed 128-bit products is sufficient:
entries of the supplied fixed H matrices have magnitude ≤715,
and the longest structured U is at most 53 digits, so a crude
bound 715·4^53 times the fixed number of products is below 2^127.
A hit is still only a proposed witness until the independent
Python audit. The discovery logs record counts and wall/CPU times.
The provided build_manifests.py regenerates the compressed
witness manifests from the search output and filters duplicate signs.
