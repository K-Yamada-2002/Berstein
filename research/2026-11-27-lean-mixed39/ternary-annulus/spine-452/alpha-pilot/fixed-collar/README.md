# Fixed exceptions: the 36 + 57 finite graft entries

This extends the adjacent [alpha arithmetic pilot](../README.md).
On the 30-state length-four graph, keep the original numerical row,
but split each physical arm into a **frozen prefix** and a checked
four-digit collar. A five-letter forbidden word that touches any
appended digit cannot start before that collar. Hence forbidden
occurrences wholly inside the fixed prefix may be treated at their
actual positions, rather than pretending the entire arm is legal.

* FixedExceptionSuffix proves the cut invariant and its boundary scope.
* FixedExceptionAtlas separates the numerical atlas from the actual
  language. Its numerical view erases only the ban list, not the
  moves, words, cuts, row bits, or arithmetic. Those same moves pass
  the genuine suffix-transition check for the collar invariant.
* FixedExceptionTraced and FixedExceptionRows expose the actual pair
  of moves chosen by the old successor proof and carry both collars
  along that move. FixedExceptionLimit realizes one infinite sum,
  with both collars surviving at the limit. FixedExceptionRoots
  attaches this to the literal physical root.
* All 186 collars are kernel-checked at initialization; 138 of the
  full words have an existing exception. Lean running the fixed
  93 actual entry groups accepts the collars, all 2,449 selected type
  instances, and their rational physical cover from 4.52074679392250
  to 4.5207942258920013776966. The geometry, addresses and mask are the
  previously pinned length-four input; deleting a selected row or
  changing a collar gives rejection. RightFixedAccept.spans_realize
  proves soundness from the finite entry checks and old table closure.

**Not a new spectral extension.** This proves existence of the
marked infinite sums with the promised language, not that each
marked value has the requisite all-position bound. The noncentral
guard and the L splice with finite exceptions remain to be connected,
as do the all-scale periodic annuli up to alpha. It does not prove
either gap on the far side.

## Reproduce

Use the pinned 4.32.1 #40 overlay and the original length-four graph,
mask and atlas (see the length-four preparation instructions in the
parent spine and all-scale work). Use a separate checkout of numerical
main at 083669d57547acfb40c0aeb1a02b257acd90ace1.

    bash verify-right-collars.sh NUMERICAL_CHECKOUT PROOF_RESEARCH_FOLDER DATA BUILD

The script checks the frozen graph hashes, regenerates the source
from the actual inputs, and compiles the proof with no additional
axioms. The generated source is not an oracle: the finite entry
checks independently parse the pinned inputs and inspect the
generated addresses, ratios, cover, and collar summaries.
