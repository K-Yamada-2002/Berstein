# Asymmetric hazard windows: larger safe backgrounds at a given threshold

2026-12-24. **A structural safe-background result, no new interval.**
Use the same exact old-Hazel hazard-window analysis as the 11–47-local
context chain and all-k cap formula. Let L=1123, R=121123 and P=1323;
the common maximizing tail is z=[0;P^∞]. The respective CF stems
are both even-length and the two old extremal central edges have
the identical residual continuation language after those stems.
For n≥1 let z_n be the unique next-best tail whose first n digits
differ from P^∞ (the explicit four-phase formula in the symmetric
chain). It is strictly increasing with n and converges to z.

For any m_L,m_R≥1 the forbidden word U is the central word with
L then the first m_L digits of P^∞ outward to the left and R
then the first m_R digits of P^∞ outward to the right, central 3.
Its length is 11+m_L+m_R. Add U and its reverse to the old Hazel11
bans. Using the previous argument for both stems separately, the
all-position maximum is **exactly**

    max(3+F_L(z_mL)+F_R(z), 3+F_L(z)+F_R(z_mR)).

Indeed, any occurrence of a central old extremal edge must either
differ from the left prefix or from the right prefix, or else the
new forbidden word occurs. The two one-arm modifications give
upper bounds on those two cases; changing both cannot improve
the sum. The larger candidate-modification height is at least the right
modification with m_R=1, which strictly exceeds all other 80 old
central-edge upper bounds by the symmetric formula proof. Both one-arm modified
words actually avoid U and its reversal: the old nine-letter
core appears only once across the center. In the symmetric chain
proof this was established for the right modification by checking
four phases and r=0,1,2,3 inserted length-four periodic blocks. Here
the same independent direct literal tests are done for the left
modification. As before every old forbidden window has length ≤9,
and every window of a longer inserted cycle lies in a pure periodic
part or a seam already covered in these finite checks. The actual
old hazard also has exactly one core, so no extra occurrence of
U is possible elsewhere.

Thus for a desired safety threshold t, independently choose the
largest m_L and m_R for which their corresponding one-arm modified
heights are below t. The resulting window is maximum **within this
specific two-parameter single-window pair family**: enlarging either
matched prefix one digit raises its maximum above t, by strict
monotonicity; this does not classify arbitrary SFTs.

Three exact choices (with independent active-prefix-set DP on
Q=2^160, 96 monotone steps):

| t | m_L | m_R | length | suffix states/edges | exact cap |
|---|---:|---:|---:|---|---|
|4.31189951363354|5|3|19|68/168|(14103034−30548√10)/3248321|
|4.3118997|5|4|20|70/174|(7631981588−244696164√10)/1590525053|
|4.3118997824499431300111733|18|17|46|120/312|66181524020209132/13792403369541693 − (10609541053493636/68962016847708465)√10|

The exact new reversal pairs respectively are:

    1323132113121123132 / 2313211213112313231
    13231321131211231323 / 32313211213112313231
    1323132313231323132112131123132313231323132313 /
    3132313231323132313211312112313231323132313231

Thus the first new language has cap≈4.3118992064014537
(3.07232e−7 below its threshold), the second cap≈4.3118996221519446,
and the third the same cap as the safe 45-local symmetric
single-window case (9.50914e−18 below the current cutoff).
All three strictly contain the maximum safe symmetric single-pair
language at the same threshold, with literal recurrent word
witness. Finally, for each new language all length-(n−1) windows
of the dangerous old maximum word occur in it, checked by the
independent active-prefix-set graph. Thus any safe SFT containing
this particular language must have forbidden length ≥n (19, 20,
or 46), not simply a short list of forbidden factors. Independent
DP receipts and exact sign bounds for each increased-prefix
counterexample are included.

Run `bash replay.sh /path/to/Berstein /fresh/output-dir` (Python3).
These are candidate background improvements for interval proof
search, not changes to the interval registry.
