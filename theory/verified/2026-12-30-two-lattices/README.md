# Independent two-lattice bound (2026-12-30)

Scope: owner PR #152 commit 08bc3a96c0b02f6d45ea7dcf46873288b7b1adad, specifically research/2026-12-30-two-lattices/uniform.md and the orbit argument. The three-forbidden-word projective recurrence on main is an already independently verified antecedent (commits ad6ea25 and 599e680). This audit does **not** add a spectral interval or gap, prove the CP35 transfer hypothesis, or review the exceptional-set dimension estimate.

## The unconditional result

For distinct endpoints \(x,y\), set \(m(x,y)=\sup_{\gamma\in\mathrm{PGL}_2(\mathbb Z)}|\gamma x-\gamma y|\) on the real projective line. For every real projective transformation \(g\) there exists a pair of distinct endpoints with
\[
\max(m(x,y),m(gx,gy))\le B=6\sqrt{1495}/53=4.377195833022159\ldots.
\]
In other words, for every two covolume-one plane lattices there is a chord with both complete Markov-height bounds. For rational \(g\) the endpoints can be quadratic conjugates. In particular, for every positive integer \(n\) there is a real quadratic irrational \(\xi\) whose ordinary Lagrange constants \(\lambda(\xi),\lambda(n\xi)\) are both at most B. No prescribed-height or Berstein inclusion follows.

### Independent proof

The graph with bans 1313, 3131, 21312 has 10 states and 26 directed edges. The eight digit-3 edges were separately tested using independently greedily maximized backward and forward tails (nondeterministic backward states are treated by their entire reachable subset). The maximum is exactly B; equal maxima use the periodic arms 11131213 and 12131113 up to phase. All digit-1 and digit-2 sites have height less than 4. The graph, direct reciprocal enclosures and exact quadratic fixed-point expansions are in verify_bilateral.py.

For a rational accepted forward contact \(y=Mx\), successively extend the arm with smaller continuant. The ratio of continuants stays between 1/4 and 4 as digits are at most 3. Both continuants diverge. The integer matrices \(H=[V]^{-1}M[U]\) stay bounded: each entry is the determinant of a column of \([V]\) against an image under \(M\) of a column of \([U]\); the principal columns approximating the exact endpoint directions are parallel, leaving error terms bounded by a constant depending on \(M\) times the two bounded continuant ratios. The finite state \((H,i,j)\) repeats after both intervening words \(u,v\) are nonempty. Consequently \(H[u]=[v]H\), so it sends the attracting and repelling fixed points of the two word matrices respectively to each other. These are quadratic conjugate pairs from valid bilateral periodic paths. Unimodular changes give the assertion for \(M\). Smith normal form gives one double class per positive primitive absolute determinant, with determinant signs handled by reflection.

For irrational projectivities, Benoist--Quint, *Mesures stationnaires et fermés invariants des espaces homogènes*, Annals 174 (2011), Corollary 1.2(b) applies to the left SL2(Z) action on SL2(R)/SL2(Z) (official paper https://annals.math.princeton.edu/wp-content/uploads/annals-v174-n2-p08-p.pdf, pp.1112–13). The group is connected quasi-simple and the acting lattice Zariski dense. Finite orbit would require integral conjugates of powers of each of the two standard unipotents; their rational eigenlines force rational column directions, and the rational rank-one map between them also forces the relative column scale rational. Thus a nonrational projectivity has dense double orbit. Near the identity the table gives a forward contact at state 2 (rows 814/815, sign minus). A long common 2 cylinder is admissible in both directions since the three bans are reversal invariant. Conjugate the near-identity map into each of those two cylinders, one for the positive forward endpoint and one for the negative reciprocal of the backward endpoint. Select the contacts independently. Hence an open neighborhood of good double classes exists and density suffices.

For a reduced pair, a primitive site height greater than \(T>4\) implies the nearer endpoint is within \(2/(Tq^2)<1/(2q^2)\) of \(p/q\). Legendre therefore identifies a convergent and a Perron cut. Conversely each cut is an integral chart. The digit-height bound controls all charts. Ordinary Lagrange limsup is bounded by \(m(x,y)\) since \(|x-y|/|p/q-y|\to1\). No implicit restriction to a prescribed cut.

## Finite replays and improved cone

check_90k.py uses new candidate ordering and direct matrix coefficients, regenerates 90,000 primitive matrices and verifies rational cell membership against the fixed 2,400 rows. There were 325,421 candidate tests; 60 contacts outside chart pair (3,3), last such determinant 660. The eight owner cone corners were separately checked by integer arithmetic. Generated output digest is in contacts90k.json; disk use roughly 1.6 MB. Source tables are byte copies of main's ordinary.json/ordinary.txt (main d19ccc0).

New: improved_cone.py verifies the eight corners of the trace-two matrix \((1+e,b;c,1-e)\) against the linear homogeneous cone constraints. The cube \(|e|,|b|,|c|\le43/1000\) lies in the contact cone for chart 3. This is an explicit forward-contact neighborhood (conjugate to get a possibly smaller simultaneous two-endpoint neighborhood).

For rational determinant \(n\), set \(s=\lceil2\sqrt n\rceil\), \(D=\sqrt{s^2-4n}\), \(a=\lfloor(s-\lfloor D\rfloor)/2\rfloor\), \(d=s-a\), \(b=ad-n\). The primitive matrix has bottom-left 1. With \(\Delta=d-a\), \(|\Delta-D|\le1\), \(D<\sqrt{2s}\), and \(4|b|\le2\sqrt{2s}+1\). For every \(s\ge284\), monotone bounds after normalization by \(2/s\) give \(-25/284\le e=-\Delta/s\le0\), \(|2b/s|\le25/284\), \(0<2/s\le2/284\), using \(\sqrt{568}<24\). All eight corners of this asymmetric box give strict cone acceptance. Thus the general argument works for \(n\ge20023\), and the necessary finite prefix reduces to 20022, rather than 90000. Independent replay still checks all 90000. This reduces finite input, not the height bound.

## Conditional E11 refinement

If the complete reserved E11 cover at pin 443542328f41d41fa0f630e4a5a6fd294cac20e4 is accepted, the argument gives \(E_{11}=87886987/19977326-\sqrt{10}/547324-\sqrt{165}/146\simeq4.311350055452570358\) for every irrational projectivity and every rational primitive sufficiently large determinant (not all small determinants; threshold not given).

The earlier tracker (main #181, research/2026-12-29-twos/independent-2026-12-29) already checked the eleven-rule 16-two conditional statement in normal and UBSAN programs. It requires full E11 long-past cover, not merely fixed-entrance interval. The 265 reserved donor cells do not touch state16 on either side; the earlier 268 exclusions in the tracker therefore suffice. Additional exact facts in eleven_dependency.py: 13 binary states after starting from 1 or 16; all go to empty-history 16 after 22; fixed 122 and 1222 from state1 reach the same. For arbitrary free arms in state16 cylinders the inward value across four twos is in [12/29,17/41], bracketed by comparison pasts 2221 and 221 with arbitrary further tail in [0,1]. Monotonicity through any common intervening word lets the E11 fixed-root guard control noncentral heights at these cuts. Middle twos have height below 4. At \(\rho=\sqrt2-1\), the 16-two stable interior theorem gives forward contacts for small perturbations in coordinates \(p_r(x)=x/(1+rx)\), allowing variable shape, slope and offset. Conjugate to get independent contacts in two cylinder charts. Periodic extraction for rational matrices needs only the forward contact: every admissible bilateral periodic path in the reachable graph has height at most E11 by inserting long repetitions after a connector from 16 and taking a limit. Unlike the B proof, reversal invariance is not needed for these directed rules.

This refinement remains conditional on the complete reserved E11 numerical obligations and long-past hypotheses. This audit does not perform those heavy coverage checks.

## Reproduction

From this directory: python3 -B check_90k.py (only elapsed seconds in receipt differs); python3 -B verify_bilateral.py; python3 -B improved_cone.py; python3 -B eleven_dependency.py. First run writes contacts90k.txt. Direct check took 7.84 seconds, other checks under one second each. No Lean or numerical interval registry changes.


**Subsequent independent E11 audit (2026-12-30):** [complete reserved-eleven-rule replay](../../../research/2026-12-29-reserved/independent-2026-12-30/README.md) discharges the long-past coverage and state-16 hypotheses described above. Thus the E11 refinement holds for the stated irrational/sufficiently-large rational projectivities; the all-rational-class theorem remains at B. No new CP35 or interval conclusion follows.
