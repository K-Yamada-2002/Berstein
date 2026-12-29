# CP35 dilation criterion and smaller excluded band: independently reviewed

Pinned source commit 37214f60ba47f33765cc1c0b861ae336ba1defe8. This is an exclusion for a fixed two-tail projection D, NOT a spectral gap or refutation of H.

## Analytic criterion

Assume H as defined by transfer README (a fixed nondegenerate interval throughout an open parameter neighborhood, centered at realizable shapes). Its transfer lemma gives a stable interval at any shape/state pair and nonzero signed coefficient: append finite connector/terminal words, tune independent periodic loop counts whose logarithms are irrationally related, and choose parities to tune the sign. Terminal shape attraction and exact rational-fractional derivative scaling provide the required open neighborhood. This does not assert a full interval merely from Hausdorff density.

To get a stable zero contact for a given sign, select x0 on the required side of alpha, y0 above m, and u=-X_r(x0)/Y_s(y0), which has that sign. For each small common threshold choose first prefixes A,B for x0,y0 whose exact positive scaling coefficients l_A,l_B cross the threshold. Each digit multiplies by [1/16,1]; consequently scale ratios lie in [1/16,16], and both tend to zero. Pass to a subsequence with fixed terminal states/parities and limiting shape and signed ratio. The transfer lemma supplies a fixed interval I in the resulting normalized projection throughout an open neighborhood. Choose h strictly inside I. For finite A,B tune u_AB=-(X_r(F_A0)+(-1)^|A| l_A h)/Y_s(F_B0); denominator tends to Y_s(y0)>0, so u_AB→u. The actual normalized ratio converges to the same limiting ratio; hence it eventually stays in the open neighborhood even with this correction. The exact identity then centers the chosen interval at zero, giving a common smaller centered two-sided interval under small variations of r,s,T. This yields at least one fixed open ratio window at r=alpha,s=s* for each sign.

For any r,s,T≠0, prepend 2^(2k) and V^n=323111 repeated n. Fixed forward centers mean precisely l_A D(r_A,s_B,T l_B/l_A) lies in D(r,s,T). Positive scale coefficients are asymptotic to C_r alpha^(4k) and E_s Lambda^(-2n) (diagonalization, simple dominant eigenvalue), shapes converge to alpha,s* respectively. Log ratio irrational because a nonzero equality of integer powers would lie in Q(sqrt2)∩Q(sqrt26)=Q while conjugation gives reciprocals, impossible for nonunit positive powers. Density of an irrational rotation mod |log eta| gives arbitrarily large k and compatible n→infinity matching either sign's fixed open window. Selecting one pair gives locally uniform interval around zero, since each parameter transformation is continuous. Compactness on r,s∈[0,1] and 16^-6≤|T|≤16^6 gives uniform positive radius on that normalized range. For large |T| prepend whole V loops until first |T| l_B≤1, leaving |T| l_B≥16^-6; for small prepend 22 until first l_A≤|T|, leaving l_A≥16^-6 |T|. The resulting uniform radius scales as c min(1,|T|), with c>0. This establishes H ⇒ two-sided uniform ⇒ one-sided condition.

Conversely, fixing s*, the sets of T>0 for which [-1/k,0] is included for every |r-alpha|≤1/k are relatively closed by separate compactness argument for each r and h. For a given nonmeagre admissible T set, some such closed set has nonempty relative interior; hence center contact occurs on an actual open (r,T,h) region with h now uncentered. The projectivity v↦(h-Tv)/(1-rh+rTv), v=p_s*(y), has determinant nonzero; these parameters are local coordinates because a≠0 allows r=-c/a and projective normalization d+rb=1. Varying the second shape precomposes with v/(1+(s-s*)v), which stays in that neighborhood. Contacts therefore persist throughout a full open parameter neighborhood. Choose r=alpha and s=s* realizable from the reverse loops; trim a fixed interval of h inside the contact region, obtaining H exactly. This is why the free-r neighborhood cannot be omitted from the one-sided criterion. Negation of H gives meagre set of T where uniform one-sided neighborhood could exist; for other T every shape neighborhood and every smaller radius fails at an appropriate r and positive error. It is a qualitative statement, not a conclusion from the finite excluded band alone.

## Smaller excluded band and transfer

Independent proof via all literal allowed children and exact rational finite alternating extreme extensions (50 digits, suffix length≤10, no DP shared with root) gives 63 terminal strict-sign pairs / 35 internal nodes, combined depth 17, for T in [209.67,209.69], error in [.00003192,.0000322], |r-alpha|≤10^-7. All nine first departures from V strictly exceed .0000437 in centered p_s* coordinates. Both actual cut states 222 and 111 match pinned recurrent graph (128 vertices,301 edges). Direct multiplication confirms V matrix [[16,25],[55,86]], det1, eigenvalue Lambda=51+10sqrt26 with right eigenvector (m,1), left (s*,1). Hence centered p_s* scales by Lambda^-2 along V. This also proves m is minimum: all nonconstant addresses eventually depart after copies of V, acquiring strictly positive centered difference.

For arbitrary s∈[0,1], A=1+(s-s*)p_s*(m)>1/2. For T=A² Lambda^(2n) u, u∈[209.675,209.685], n≥2, exact difference transformation is u Lambda^(2n) z/(1+(s-s*)z/A), z=p_s*(y)-p_s*(m)≥0. Denominator positive and <3. If y departs before n copies, scaled z>101²*.0000437, giving positive second term >1, eliminating cancellation with the first centered term (absolute <1) and positive error. Otherwise y=F_(V^n)(w) and z=Lambda^-2n z_w. Denominator error <2/101^4 since n≥2. Thus effective ratio u/(1+(s-s*)z/A) lies strictly between 209.67 and 209.69 (exact rational checks in script). Apply finite box. For s=s* no distortion: all n≥0 and entire T base box scale directly. For fixed s the union over n≥2 occupies positive lower log-density log(209.685/209.675)/(2 log Lambda). This strengthens the necessary uniform radius bound to c<.00003192, not zero. Neither the finite box nor its replicated scales exclude arbitrary spectral representations.

Reproduction: python3 bind.py /path/to/repo; python3 audit.py. Independent input obtained from pinned maxima.json cp35 bans; binding checks exact list, recurrent core and state labels. Leaf certificate records both prefixes and exact strict margins.

## Additional smaller box, follow-up

The same independent literal method (audit-extra.py; distinct radius and target band) confirms 41 internal nodes, 74 terminal strict-sign leaves, maximum combined depth 23, for T∈[221.695,221.705], e∈[.000031018,.000031019], |r−alpha|≤10^-8. This strengthens the necessary uniform radius bound to c<.000031018. For arbitrary s use n≥2 and u∈[221.6975,221.7025] in T=A² Lambda^(2n)u: exact rational tests check u_min/(1+2/101^4)>221.695 and u_max/(1−2/101^4)<221.705. Early departures still give a positive second term >1. The same proof gives positive lower log-density log(221.7025/221.6975)/(2 log Lambda). For s=s* no correction, all n≥0 and full original box scales apply. Reproduce by python3 audit-extra.py; receipt-extra.json and leaf-certificate-extra.json preserve the exact bounds. No spectral-gap or H-failure claim.

## Third, slightly smaller box

The finer 190–240 ratio sweep suggested another narrow exclusion.
Two exact literal implementations (the root DFA and a parameterized
copy of the independent greedy-arithmetic checker above) both prove
43 internal nodes, 78 terminal leaves, maximum depth 24 for
`T∈[221.735,221.745]`, `e∈[0.0000309088,0.0000309096]`,
`|r−α|≤10⁻⁹`. For arbitrary s, use `n≥2` and
`u∈[221.7375,221.7425]`, with the same exact denominator and
early-departure inequalities. The necessary uniform constant is
therefore `c<0.0000309088`. This only improves an upper bound,
not existence of any positive lower bound or any spectral gap.
Reproduce the greedy replay with `python3 audit-third.py`; the
exact leaf list and receipt are retained.
