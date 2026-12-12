# The 4.2 table with shape-dependent choices and reflection

**Finite obstruction.** Use exactly the 26 side states, shape boxes,
14,783 offered extension pairs and spine restrictions of the
[three-ban graph](../2026-12-12-period12/near/sieve.md) for
`131,32313,31323`. Keep 64 equal target atoms and the 310 closed
bins $[P^k,P^{k+1}]$ with $P=509/500$, $-155\le k<155$ and
reciprocal symmetry. Require each adopted atom to be valid throughout
its full shape and ratio box. There is no nonempty closed stock
even under the following rules.

* At each actual parameter triple and target point, choose any
  offered move satisfying the state-specific restrictions. Use the
  **true** child derivative ratio. A child bin containing that ratio
  suffices, with either bin allowed at a boundary.
* After the move, one can also reverse the orientations of **both**
  child placements, use the corresponding new ratio and read the
  covered sum interval backwards. The choice can vary from point
  to point, including within one parent atom.

This allows switches based jointly on the two shapes, the ratio
and the target. The result concerns a fixed menu and cells uniform
over whole boxes. It permits neither extra moves before the handoff
nor adoption on just a subset of such a box. There is no conclusion
of spectral nonexistence.

## Exact ratios at shared parameters

Write $a$ for the minimizing parent tail, $r$ for its shape,
$F_u$ for the extension matrix map with bottom row $(c,d)$.
If $z$ is a child extremal tail, the ratio to the parent anchor
derivative is exactly

$$
 X(r,z)=\left(\frac{1+ra}
 {(1+rF_u(z))(cz+d)}\right)^2.
$$

For the direct test choose $z$ minimizing the child placement.
For reflection choose the maximizing tail instead. In each case
the child ratio is $\lambda Y/X$ with $Y$ computed on the right.
Both coordinates and derivative multipliers use the **same shapes**
at each sample. This removes the old requirement to cover every
bin in a derivative enclosure formed across unrelated shapes.

Negating both child placements changes a sum to its negative.
The [driver](pointwise.py) checks that the two parities for a
context and last two digits have identical rational shape intervals.
The allowed tail sets coincide. Negation swaps the anchors, and
atom $i$ of the reflected sum covers atom $63-i$ after undoing the
sign. Its mask is reversed and unioned with the direct mask. The
move leading to these two choices still uses the original parent
spine test.

## Necessary test

Use the graph and shape rounding audit from [the earlier driver](../2026-12-13-moving-bands/verify.py).
Sample one dyadic unit inward from a printed shape endpoint, which
lies inside the rational interval. The low two bits of the
zero-based sweep select the two ends independently. The phases
$t$ of $\lambda=P^{k+t}$ cycle through
$0,8,4,2,6,1,7,3,5$ divided by 8.

For a possible shift $j$ of the bin number, one needs
$P^{j-t}\le Y/X\le P^{j+1-t}$. Integer searches with outward
enclosures include **every** possibly containing bin, including
both choices if exact equality is possible. Project the union of
the resulting child runs outwards at that parameter. Include even
the outer runs of all already missing parent bits. Test only an
inward interval for each candidate parent bit. If that interval
fails, there can be no cover in the proposed class. Early success
on the hull can only retain extra candidates.

Start with all bits and delete failures in place. Every member
of a closed family survives by induction, regardless of whether
a sample is reached by a particular concrete prefix. The tested
rules require the whole box. The [patch](pointwise.patch) applies
to [the original sieve](../2026-12-12-period12/near/sieve.cpp).

| Sweep | Direct | Either orientation |
|---:|---:|---:|
| 0 | 6,705,920 | 6,705,920 |
| 32 | 0 | 3,497,111 |
| 49 | 0 | 1,023 |
| 50 | 0 | 1 |
| 51 | 0 | 0 |

[All counts](pointwise.json) · [Reproduction](README.md#reproduction).
The remaining question is whether adoption on regions that couple
the ratio to shape, or a different system of target bands, can yield
an invariant interval for the [one-band criterion](../2026-12-12-period12/near/returns.md#one-band-would-suffice).
