# Sharper defect guard through the central digit

Supplement to the 26 December strict-union background package. The 19-ban and 25-ban union backgrounds have exact sharp heights respectively 4.300291236518727... and 4.311263549479864...; the exact radical expressions are in the main package. This result improves only the root/height guard, not the recursive sumset enclosure.

## Lemma

For each arm with all-1/2 fixed prefix $w$, assume its future language after $w$ is unchanged by preceding it with an infinite all-two past. This is an exact finite automaton product check. Thus every allowed infinite arm admits a genuine bilateral safe background of height at most $B$.

At any 3 outside the fixed root, compare the actual arm to this padded background. The outward continued fraction is identical. In the inward continued fraction, after the reversal of all the preceding arm digits, the actual residual (the next digit is the central 3) is in

F₃(J) = [5/19,4/13], F_d(t) = 1/(d+t), J = [1/4,4/5].

The comparison background residual is the all-two tail s = [0; overline(2)] = √2−1, strictly larger than every element of $F_3(J)$.

Write $w^R$ for the reverse of the fixed root, and define

$$\delta(w)=\max_{t\in F_3(J)}|F_{w^R}(t)-F_{w^R}(s)|.$$

Exact rational intervals for this quantity are obtained by applying the integer continued-fraction matrix to the rational endpoints and a 100-digit enclosure of the all-two tail. At the first nonfixed position the changed inward tail differs by at most $\delta(w)$. If $|w|$ is even, the change is downward, since $F_{w^R}$ is increasing. Any later upward change has at least one further outer inverse-digit map. Each $F_d$ maps $J$ into itself and has derivative in absolute value at most $16/25$ there. Consequently a uniform upper bound at every nonfixed position is

$$
B+\begin{cases}
(16/25)\delta(w),& |w|\text{ even},\\
\delta(w),& |w|\text{ odd}.
\end{cases}
$$

At the fixed prefix positions, the digit is 1 or 2, so height is at most 18/5. The same argument applies to every legally padded finite arm, which is useful for the Lagrange splice. It replaces the much coarser $B+q_w^{-2}$ bound without changing the safe language or the proof frontier.

## Concrete conditional candidates

The sharper bound provides 100 audited candidate atoms in each union chart. In the high union, the previous denominator-only scan found 48. The exact guard now permits the notably shorter pair **12121 / 112111**, row 826534 atom 63, chart N89/W160/D128, conditional physical band

    [4.3117045060358940021606476188511,
     4.3117200639686374813825377666970]

with noncentral guard <4.311695192. This candidate survives the live-future depth-eight outer screen, minimum outer multiplicity 108. The older high pair 1122121 / 1211122, row 436634, has a strengthened guard <4.311290064 instead of 4.311515503.

In the lower union, the shorter pair **11211 / 12111**, row 31512 atom 63 (N87), now has guard <4.301096503 and the same physical candidate band as in the smaller old radius-four 4.30 language:

    [4.3047999908118582377887455930107,
     4.3048352433624783707031521823581].

The low atom survives the live-future depth-eight outer screen, minimum outer multiplicity 235. These are guarded **potential** bands, not new intervals. The finite outer screen excludes some other candidate prefix-pair atoms and says nothing about unrestricted spectra.

## Replay

    sha256sum -c SHA256SUMS
    python3 -B audit_graph_roots.py union431126-sharp | cmp - union431126-sharp/audit2.json
    python3 -B audit_graph_roots.py union4300-sharp | cmp - union4300-sharp/audit2.json

The independent audit recomputes the literal raw graph background cap on a dyadic grid, the exact product for backward all-two padding, both root states and extremal tails, ordinary/partial chart hulls and shapes, actual width-ratio/height atom binding, the exact sharper guard, and all reported local physical-root gaps. Discovery uses a 40-digit all-two enclosure, while the replay uses 100 digits and direct integer continuants. No full closed-table proof is supplied.
