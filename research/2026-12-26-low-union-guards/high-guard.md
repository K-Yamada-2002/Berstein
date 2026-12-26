# Guarded near-frontier candidate roots for the 25-ban union

Supplement to the 26 December safe-language and local-geometry package.
The independently checked 25-ban length-nine union of the two source languages has sharp background maximum
\[
B=(21537-28\sqrt{10}-293\sqrt{165})/4102\approx4.311263549479864.
\]
The sharp maximum and strict language inclusions are verified in the main package.

Here a fresh chart with 89 states, both next-digit restrictions, 160 width bins, 128 height atoms and 64 elementary ratio steps is bound to 48 actual physical root atoms below the currently proved left reach. All 51 ordinary and 38 restriction states, 5,822 literal/chart product pairs, and the exact fixed-root all-two backward extension are independently checked. As in the main package's graph-cap guard, an all-1/2 fixed root with denominator q ensures every other height is at most B + q^-2.

Two candidate bands:
- root 1122121 / 1211122, row 436634 atoms 63–64, physical band [4.3117589606148260918257527241889, 4.3117611636886480632041715953335]. Its guard is <4.311515503. Canonical left state 15 odd (past shape 29/69), right state 29 odd (46/63), ratio about .916442913470.
- root 1122122 / 12111221, row 432637 atoms 63–64, physical band [4.311649032559456..., 4.311649938037365...], guard <4.311367673.

Both bands are **conditional on a closed recursive cover**, not new inclusions. The independently verified exact depth-eight finite outer screen finds six local prefix-pair holes among the 48 candidates. The top first candidate survives the screen with minimum outer multiplicity 264 and 165 on the two atoms; the second has 251 and 318. This finite statistic is only a search heuristic.

Replay from this directory:

    sha256sum -c SHA256SUMS
    python3 -B audit_graph_roots.py union431126 | cmp - union431126/audit2.json

An optional rediscovery of outer finite statistics, which prints elapsed times, uses C++17:

    g++ -O3 -std=c++17 outer_live.cpp -o /tmp/outer-live
    /tmp/outer-live union431126/bans.txt 8 < union431126/outer-input

No closure search was attempted here, and no claim about unrestricted spectral gaps is made.
