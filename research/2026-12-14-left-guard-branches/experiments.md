# Discovery and controls, 2026-12-14

The one independently verified candidate is `alt221long`. This file
separates it from every interrupted or empty trial. Neither those trials
nor an auxiliary context obstruction excludes a point from either spectrum.

## Same guard, different languages

| Proposed language | Geometry sides | Added cut | Outcome |
|---|---:|---|---|
| `yew` | 136 | `1111113121` and its reverse | Guard 4.343890508845; unchanged atom footprint spans the desired left splice, but closure is open. The 12-sweep prepass and 29 exact repair sweeps reproduce the earlier counts. Stock search terminated with status 137; recoverable exact checkpoint at sweep 24. |
| `alt2213` | 122 | `2213`, `3122` | Guard 4.343891466596; stock pass stopped with status 137 after 10 sweeps, at 100,908,252 atoms. Saved sweep-8 checkpoint 104,892,062; root atom present there, not closure. |
| `alt221long` | 144 | `2213111213`, `3121113122` | Same guard. On the compact move representation, lift from the #77 mask reset 36 side labels. The 12-sweep first pass left 158,681,259 atoms. The directed repair reached zero changes on sweep 20. The result was then checked independently. |

Pinned hashes:

```text
50f4462878acad07d7819a7a20c06daeca5777fef18f2b2e6c405796454549a9  alt221long fixed mask
fa0dfc0fd789a7ca23da07fbe394cd4bba70efa31debccd0b417f1cd0dc5bb64  alt221long graph
2a30101a532b157e8297b8bc9edc5c84ca767177829eb649f2b5014ea626079e  alt2213 prepass sweep 8
8c8d0f45c7b6c28c51ca9fae601859e7722dae383dfbec980b96d5a2da10dfc8  yew exact sweep 24
457f5171c5b7ef815df86f1ee99c003e2276add70fe1bec778c7ffbd292e8821  yew prepass sweep 8
```

The shallow 4-ban and 6-ban searches reached empty greedy masks after
directed repair. For `{1313,213,312,3131}`, the same happened with
total append length up to six, starting from the full bitmap and then
independently exhausting the remaining 194 candidate rows in the
continued greedy repair. The state count, mask contents, and other
results are in the replay records. Emptiness here is a search outcome;
the heuristic menu ordering and the seeded masks are not a theorem
about all closed sets for those languages.

## What the failed yew cell says

On prepass sweep 8, a traversal from the physical root reached an exact
failed cell at `(3440, −53, ratio piece 4, atom 9)` (also atom 10).
At unchanged shape boxes, subdividing that ratio piece into two or four
does not certify all subpieces. Across 8×8 independent shape tiles,
40 tiles pass for atom 9 and 58 for atom 10. Adding 2,672 nonempty
pairs of total length at most six did not change those counts.

A distinct **outward** test supplies a fixed-mask obstruction rather
than just a missing sufficient overlap inequality. At one rational point
strictly inside the ratio slice and in the chart shape box, atom 9
contains the open normalized range `(0.116234, 0.116241)`. In the
frozen sweep-8 mask, take **the union of the child masks over all
possibly intersecting ratio bins**, then overestimate both endpoints
of every donor. No such outward band intersects this range, even
with the 2,672 longer pairs. The independent integer-rational
`cert-point.mjs` examines 4,006 ordinary or 6,460 enlarged-menu donor
runs, respectively. The Python selection used a separate interval
evaluation and identifies the point; the JS check re-establishes
containment using exact powers and endpoint corners. That point need
not be physically reached by the concrete graft. It does not establish
failure of the full language, a different mask, or the spectra.

To reproduce the frozen input, use the `yew.pre.tmp` written at pass 8
by the 12-sweep prepass (hash above), before restarting in another
directory. With `work` from the README commands:

```sh
node "$here/cert-point.mjs" yew.dat yew.pre.tmp 0
node "$here/cert-point.mjs" yew.dat yew.pre.tmp 6
python3 -B "$here/point-outer.py" yew.dat yew.pre.tmp yew.cuts 3440 -53 4 9 --degree 6 --parts 2
```

On the already certified #77 mask the traversal processed 2,401,795
root-reachable rows without a local failure, before a testing cap;
that control is not used to prove the new interval.

## Resource record

The scheduled investigation began at 12:56:55 UTC. Large runs shared one
cloud computer; their compute times overlap. The original yew prepass
and repair used 4m09s and 8m11s of user CPU, respectively, before the
repair was killed. The compact long-cut discovery and repair used
3m37s and 2m31s of user CPU. The short depth-6 and depth-5 comparisons
used additional independent compute. No paid compute, upstream change
or public release was made. See the recorded finite replay for the
distinct proof checks.
