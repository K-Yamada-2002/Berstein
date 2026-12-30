# Short ordinary and signed backgrounds: direct macro-cover control

The seven newly checked nearest-integer backgrounds give useful short
languages for a concrete reuse experiment. This is independent of
the owner E11 frontier. No interval claim is made by this package.

## 1. Realizable signed pasts cannot evade the ordinary thickness bound

Let a signed finite-type background with maximum height <=4.1 have
forward signed tail `z`, and let `r` be the signed past at the same
state. The past and future can be combined in the presented overlap
graph. Define delta=(1-epsilon_prev)/2, so delta=0 for a positive
preceding sign and 1 for a negative one. By the exact
[ordinary recoding identities](../2026-12-30-nearest/coding.md),
the actual ordinary forward fraction starting at the retained digit is

```
u = z/(1-delta*z);
R = delta+r.
```

The actual ordinary past R is in (0,1); u belongs to C(3), since
all signed heights are <=4.1 and the recoded bilateral word is
ternary. Conversely z=u/(1+delta*u), hence for every future allowed
at this state with this same realizable past,

```
p_r(z) = z/(1+r*z) = u/(1+(delta+r)*u) = p_R(u).
```

This identity applies to arbitrary compact Cantor subsets of the
tail, not only the complete state tail. By the earlier verified
[universal ternary thickness bound](../2026-12-23-ternary-thickness/README.md),
their ordinary Newhouse thickness is strictly below 0.884. In
particular the apparently larger *upper bounds* for signed shape
boxes in the nearest audit cannot yield a genuine thickness >1
for a **realizable** past. On a small real neighborhood of that
past the same conjugation works with a fixed delta while R remains
in [0,1]. The signed recoding may improve pressure bounds or a
returning cover, but it does not circumvent the standard
thickness-product obstruction by itself.

This is an analytical obstruction to one sufficient criterion,
not a failure of stable intersection H, and not a spectral gap.
The signed reverse system is not needed in this assertion.

## 2. Matched depth and width controls

We used the [previous macro-return discovery kernel](../2026-12-25-hall-positive/source/macro_bernstein_width.cpp)
that proved successful in the Hall C4 positive control. Construct
literal finite-history graphs, exact outward hulls for future and
past, and every legal macro of up to 3 or 4 digits. For ordinary
n1 and n2 the backgrounds are exactly the safe outer languages
from the new independent nearest audit. Signed n2/n3 use the
actual signed winners restricted to the strongly connected all-A
component. The signed discovery variant changes orientation to
the sign of the actual matrix determinant; no exact signed
checker is claimed. The generating scripts check all edge hull
inclusions exactly.

All rows begin active and are pruned by the old discovery test,
requiring a child band to cover over all past-shape and ratio
parameters. The final zero masks were independently checked
for size and contents. Summary:

| Background | History | Macro | Ratio/height bins | Initial cells | rounds to zero |
|---|---:|---:|---:|---:|---:|
| Ordinary n1: 31,213 | 2 | 3 | 16/128 | 262144 | 9 |
| Same | 2 | 4 | 16/128 | 262144 | 9 |
| Same | 2 | 4 | 32/256 | 1048576 | 12 |
| Same, deeper histories | 3 | 3 | 16/128 | 1638400 | 9 |
| Ordinary n2: 6 bans | 3 | 3 | 16/128 | 2560000 | 11 |
| Signed n2 | 1 | 3 | 16/128 | 102400 | 7 |
| Signed n3 | 2 | 3 | 16/128 | 1806336 | 7 |

The finer ratio/height grid also widens the allowed ratio range
from [.1,.9] to [.05,.95], so that row is not a pure resolution
comparison. The same n1 language with an extra history digit is a
matched refinement, and likewise macro depth 3 versus 4 at the
coarse grid. Neither closes. The complete deletion trajectories,
wall and CPU clocks, and raw final-mask hashes are in summary.json.
About 6.6 minutes CPU total; no paid compute.

These are **floating discovery failures**: the kernel is a
sufficient covering test and may discard potentially useful
paths or intervals. An empty fixed mask does not establish
nonexistence even for these languages, let alone a gap of L or M.
No independent exact closed-table replay is appropriate for an
empty mask. Further work should change the method (adaptive
per-shape, history-specific or nonlinear returns) rather than
simply increase this coarse table again.

## Reproduce

From repository root in a disposable output directory, use the
graph scripts copied here and the nearest data. The checked-in
graphs are the exact generated inputs. For example:

```sh
g++ -O3 -std=c++17 research/2026-12-25-hall-positive/source/macro_bernstein_width.cpp -o /tmp/short-macro
sed 's/e.odd=e.len%2;/e.odd=e.a*e.d-e.b*e.c<0;/' research/2026-12-25-hall-positive/source/macro_bernstein_width.cpp > /tmp/short-signed.cpp
g++ -O3 -std=c++17 /tmp/short-signed.cpp -o /tmp/short-signed
d=research/2026-12-30-short-signed-cover-pilot
/tmp/short-macro "$d/n1-m3.graph" 16 128 .10 100 /tmp/n1-m3-q16-z128 2 4 7
/tmp/short-macro "$d/n1-m4.graph" 16 128 .10 100 /tmp/n1-m4-q16-z128 2 4 7
/tmp/short-macro "$d/n1-m4.graph" 32 256 .05 100 /tmp/n1-m4-q32-z256 2 4 7
/tmp/short-macro "$d/n1-k3-m3.graph" 16 128 .10 100 /tmp/n1-k3-m3-q16-z128 2 4 7
/tmp/short-macro "$d/n2-m3.graph" 16 128 .10 100 /tmp/n2-m3-q16-z128 2 4 7
/tmp/short-signed "$d/s2-m3.graph" 16 128 .10 100 /tmp/s2-m3-q16-z128 2 4 7
/tmp/short-signed "$d/s3-m3.graph" 16 128 .10 100 /tmp/s3-m3-q16-z128 2 4 7
```
