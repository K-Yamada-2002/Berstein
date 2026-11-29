## Late matched controls and resumed upper runs

No closure, spectral interval, or gap follows from the controls below.

- **Fold-only versus old language.** At matched nominal pass 6 the old bitmap
  projected onto the 16 retained sides had 799,336 atoms. The folded bitmap
  had 588,498, of which only six were absent from the old projection. This is
  not a matched digit horizon (the mandatory 3 sometimes costs an additional
  digit). The folded bitmap ultimately emptied in 10 passes.
- **Split versus fold, both at nominal pass 6.** Intersecting both half-bins
  leaves 663,308 atoms on the same coarse geometry, including 74,812 absent
  from the coarse fold. Only two went the other way. Both fine deletions
  (g3/bin−62 and g48/bin61, atom 10) were independently certified *against
  the exact fine pass-5 children*. The search discards them in its unchanged
  control but accepts both when only the 8-vertex frontier cap is removed.
  A second variant also disabling the midpoint-neighbor heuristic accepts
  both. This local ablation identifies an avoidable search loss, not an
  issue with the independent closure checker. For g139, the coarse-to-fine
  trace's two remaining failed atoms regain a one-step cover if four selected
  atoms are restored at g131/−21,−20, but these children then fail their own
  next-step checks. Geometry/ratio splitting alone is not a proof.
- **Reciprocal symmetry.** Restrict to the symmetric power grid with bins
  −140…139. Swap sides and replace k with −k−1, so the width ratio is
  reciprocated and the normalized target band is unchanged. Before
  discovery, intersect the seed with its swap rather than imagining it
  was symmetric (859 asymmetric bits, plus removal of the outlying ratio
  bin). Check one representative per pair and mirror deletions. The
  g319/g1984 test matches two separate checks byte for byte (two deletions
  on 18,959,360 bytes); one test does not establish all-geometry behavior
  or a speed factor. The 53-piece physical join is exactly bound on the
  symmetric seed. On eventual stabilization, require an ordinary
  independent audit on both members of **all** orbits.
- **Upper short8 wave.** Independently checked all 50 first-resumed-pass
  parent cells against the same children. By pass 4 the former 53-piece
  graft set had a small physical seam [approximately 4.37158223419,
  4.37158537216]. Depth-five binding only around that seam gives an exact
  replacement and a 54-piece physical join. Against the pass-4 children
  one-step checks then fail only g78/bin110/type7 and g1302/bin−21/type28
  (49/51 pass). Both recover against either the older initial mask or
  universal children, isolating finite-mask losses, not a real gap.
  A separate add-only recomputation of selected g896/g1197 on the previous
  mask finds 33 exact one-step additions; none is among the ten needed
  by the older g1156 diagnostic and g1156 still fails. Do not install
  restored atoms without checking their children.
- **Palindrome near γ.** Its first cold pass deleted 163,551 of 24,197,001
  seed atoms; all fourteen atoms of the single physical root pass the
  independent next-step test even against the post-pass children. The
  longer demand replay reached depth-dependent failures (including
  g541/bin98 t24) long before a closed symbolic witness; a one-step
  pass on the root doesn't limit their reach. Ordinary suffix-automaton
  minimization is low yield: 60→58 sides while retaining parity and
  last-two shape coordinates. Do not substitute it for verifying the seed.

Portable setup was rerun in a local git fixture containing exactly the
pinned archived #43 bytes. The generated DATs and reconstructed prior
short8 mask match their original hashes (see `controls/setup-pins.txt`).
No work from this draft was merged into main.
