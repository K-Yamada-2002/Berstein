# Checks just below the Dec 6 released reach

The exact certificate of PR #51 gives ([4.37347670336,4.37347684])
in both spectra. No gap in either spectrum was established by the
tests below.

- The previous independent O6 exact point net implies a maximum
  possible gap length (3.374	imes10^{-10}) on any subwindow of
  ([4.373460,4.37347670336]); this is not interval coverage.
- Select the five largest well-separated gaps in the *finite O6
  point net* above 4.373475, and test the middle five-sixths of each.
  The unrestricted directed outer scan had no separating gap at
  its tested resolution. Its budget does not establish inclusion.
  A different guard, the 11-digit outward branch from the same
  root, gives 5,876 distinct exact eventual-2 points across these
  five disjoint windows, independently checked by matrix arithmetic.
  The maximum possible gap width is below (2.95	imes10^{-12})
  **in each of those five windows**, not uniformly over the slab.
- In the same 11-digit model, a depth-23 search found an exact
  point below, and within (10^{-20}) of, 4.37347670336:
  `11133132331332231111211(2)∞ / 12132323231231212111132(2)∞`.
  Both the finite guard and the arithmetic are independently
  checked. This is a single point and rules out a large open gap
  immediately abutting the earlier displayed bound, not every
  tiny hole farther below.
- Separately, the **released 14-digit** model's exact bulk guard
  is `1345911311/615483554 - sqrt(10)/446326 + 6sqrt(252590)/1379`.
  Both independent radius-18 checks isolate two exceptions, and
  their tails first differ from any inward rooted tail before it
  reaches the mark. Legal finite grafts approach the larger value.
  The unchanged released bitmap's physical band contains this
  value and indeed starts below the rational test value used for
  the guard. Thus the rational reach in #51 is not adjacent to a
  spectral gap. This does not determine what lies just below the
  sharp cap of the 14-digit model.

Archive digest `033f5f97f95a553a018965a32beddddb5a13ad8cc55302ec03afff7c61c37833`. Concatenate the numbered gap-kit parts and decode as gzip tar.
