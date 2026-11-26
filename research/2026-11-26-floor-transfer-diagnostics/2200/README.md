# 22 JST: adaptive cover diagnostics and guarded floor candidates

**No table in this draft has been certified closed.** A physical
root band on an unclosed mask does not prove an interval. The
main registry, figures, Lean code and pinned upstream are unchanged.
The mathematical results from this session are separate PRs
[#26](https://github.com/K-Yamada-2002/Berstein/pull/26),
[#27](https://github.com/K-Yamada-2002/Berstein/pull/27),
and [#28](https://github.com/K-Yamada-2002/Berstein/pull/28).

## Reproduce

From a private checkout of this draft and a working pinned submodule:

    here=$(pwd)/research/2026-11-26-floor-transfer-diagnostics
    old=$(pwd)/upstream/Markov_interior/old/audit.cpp
    temp=$(mktemp -d)
    bash "$here/prepare.sh" "$temp"
    cd "$temp"
    bash "$here/2200/prepare-2200.sh" "$old"
    bash "$here/2200/prepare-extra.sh" "$old"

The first build regenerates the main language charts, including
`eleven.dat` and the original control `old.dat`. The new scripts
write only to scratch. After downloading any mask by Git SHA,
unpack it with the SHA printed in `snapshots-2200.json`; use the
matching DAT and command there. All snapshots are untrusted
deletion output with explicit restart masks, not certificates.

## Changed proof-search mechanisms

1. **Vary the child band type with the child ratio.** For an
   extension form the union of available bands in each reachable
   ratio bin, then intersect those unions over all possible bins.
   Previously the intersection was taken over type labels before
   forming their geometric union. For each surviving normalized
   segment this permits different type labels in different child
   bins. This is safe because the actual bin is known at the moment
   of choosing the next physical interval, and even at a shared
   bin boundary each possible row covers the segment. A sparse
   table of intersected elementary segments reproduces the
   independent interval-sweep calculation. It discards isolated
   intersections of zero length.
2. **Subdivide the uncertain continuous parameters.** A coarse
   row can have different valid chains when the derivative ratio
   and both reversed continuant shapes are subdivided. The two
   halves of a dyadic split meet and together cover the original
   box. Each child re-enclosure is exact, using the derivative
   formula at both endpoints of the changed shape. It can use all
   source moves whose actual mapped ratio stays in the grid.
   A second diagnostic replaces a convex shape hull by a finite
   union. Apply reverse-continued-fraction digit maps to every
   permitted predecessor interval, add all initial shape seeds,
   and sort and merge the resulting ranges. Nested refinement
   gives an invariant set of possible shapes; only boxes disjoint
   from this exact forward-invariant set may be dropped.
3. **Represent ratio transport by relative offsets.** For a
   grid base r, a physical ratio interval [r^k,r^(k+1)] maps
   under an outward derivative scale enclosure [a,b] into
   [r^(k+i),r^(k+1+j)] whenever r^i≤a≤b≤r^j. Thus store
   the shift bounds per geometry and move instead of constructing
   duplicate rectangles for every parent bin. The sidecar is
   generated with rational powers and checked against all original
   outward cuts. Both physical endpoints are interpreted as exact
   powers, not floating approximations. Ratio-identity tags retain
   the original validated semantics.
4. **Cache actual successful witnesses, not a numeric score.**
   Select a spanning path of exact inequalities for retained
   bands. Keep precisely the elementary child segments needed by
   its arcs and the respective child ratio spans. The same
   inequalities remain valid while all these child segments stay
   available. A missed or heuristic path can discard a candidate;
   only an independent fixed-mask check can certify an interval.
5. **Traverse the demanded proof graph.** Starting at concrete
   band rows, use the pinned verifier's verified forest edges to
   extract a child-obligation list for each admitted band. Try
   lazily invalidating previously selected covers when one of their
   donors fails. A bounded traversal or a successful proof of any
   single root row is not enough: the final extracted subgraph
   must close, and then be run through an independent fixed-mask
   verifier and bound to the actual physical intervals.

## Matched diagnostics

- With the unchanged native-eleven r36 seed, original search
  removes 5,927 rows on the first pass. Bin-dependent type unions
  agree initially and first save 26 additional rows on pass 5.
  Two ratio halves save 67 rows on pass 1, with 538 cumulative
  extra survivors on pass 2. Adding 1,547 pairs of continuant-balanced
  moves (denominator ratio at most 3/2) saves 1,191 rows in the
  first pass with no claim about its effect on every later row.
- On the frozen early split mask the old coarse checker reports
  four off-root cell failures in geometry slices 74, 244, 1128.
  Exact ratio/shape boxes clear geometry 74 bins −102 and −66
  and geometry 1128 bin −33 at depth six. Geometry 74 bin +53/type
  30 requires depth eighteen without a shape filter (247 visited
  boxes), or depth fifteen with the invariant shape filter (217).
  Re-run with the depth limit and split counter generalized from
  twelve to twenty-four as in `prepare-depth24.sh`.
  These are whole-cell assertions **using an unclosed donor mask**.
- Unmodified pinned-numeric demand extraction first encounters
  native geometry 73/bin −88/type 8 (byte 658088) after 1,466
  successful rows. Lazy passes can get much further without
  finding closure, but the pending frontier grows substantially.
  The local fallback and exact sign polynomial are not replacements
  for the full analytic input or all-position proof.
- In a 7-geometry slice of the adopted old {313} table, the
  union and split variants each pass 47,182 original rows. This
  is a positive control, not a new independent audit of every
  old row.
- Guard on length 13: all noncentral heights ≤4.472113 for
  the three tested concrete roots. Guard on length 17: ≤4.47213591
  for 1332/1221, 92,801 raw independent checks. Thus a broader
  root band is available as soon as a true fixed-mask proof is found.
  For no-313 in general there is an equality background at √20;
  these bounds require the extra specified palindrome in the tails.
- The off-exact 4.1 window [4.1000000001845,4.1000000001945]
  is still covered by the exact **outer** envelope through
  layer 39 (100,434 elementary boxes). This does not prove
  inclusion, nor does it sanction recording a gap.
- The direct binary-collar test uses an independently checked
  ternary backward-shape starting interval, separate from binary
  forward tails. It has 30 semantic root bindings. Both depth-6
  and depth-8 all-seed tables went to zero. Another
  route with `{13,31}` tail grammar likewise lost all adopted rows
  by the measured final round; do not infer that these sums have
  empty interior from abstract deletion.

If the widest promising masks keep losing mass, prioritize the
new proof path with the fewest unverified obligations, or try
sparse unequal-length moves with a clean common seed. Do not
repeat emptied cases or count a longer tentative band as a result.
