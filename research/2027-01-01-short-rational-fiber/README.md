# Five short paired returns at rational height 4.1001

1 January 2027 JST. Base main `ff7b8006ffdbaf8ca6d928415cab8932dc0ab9b8`.
This is an improved **fixed-level fiber construction**, not a new spectral interval,
not a true gap, and not an improvement to the interval ledger.

## Strongest verified result

The improved certificate `multi-best.json` constructs a compact Cantor
set K of left-arm values at the rational level (t=41001/10000) with

    dim_H K > 1/34,
    t + (K - K) ⊂ S ⊂ L₃ ∩ M₃.

This is a stronger constructive bound than both the previous day's
1/11388 (by a factor about 335) and the initial two-loop control below.
Five paired returns have lengths 22, 34, 40, 44 and 48 on each arm.
The new common stems have lengths **7,518 and 7,490**, shortened from
44,684 and 44,442. The physical cylinder is nevertheless very small;
no actual fiber dimension estimate, new interval, or spectral gap follows.

The same proof as the two-loop control below works for five branches.
Here the exact transformed residual is

    H = [[9947,6955],[5940,-5900]],
    C_{p_i}^T H C_{q_i} = ±H for all five i,
    det H = -100000000.

The direct digit audit checks 60 literal seams, 12 all-2 cut points,
the same strict ordinary height bound 139957/34155, and the minimum
separation of all complete left-loop cylinders on J, exactly

    43983849185347/40053105554860978825784 > 0.

The independent matrix/DFA audit verifies the actual common suffix
state returns, checks the first different digit position of every
pair, and gives a separate conservative gap lower bound. Both check
the entire independent initial-stem rectangle is strictly above
the ordinary guard by >0.00239. Thus arbitrary independent loop
choices make actual Markov maxima, matched choices give exact t,
and their differences belong to the support S as before.

For the more precise dimension inequality use the actual upper
endpoint of J=[5/19,19/24], not the larger number 1. The minimum
left-loop derivative is at least

    m_i = 576 / D_i, where D_i = (19 c_i + 24 d_i)^2.

The five exact integer D_i are recorded in the audits. Put

    z_i = (34277,22394,17782,14210,11731)_i / 100000.

The audits both prove (z_i^{34}D_i<576) and the sum of the
numerators equals 100394>100000. Thus (z_i<m_i^{1/34})
and (sum z_i>1). The same stopping-cylinder mass distribution
proof below, now with five branches, gives the strict dimension
lower bound >1/34 (choose an exponent slightly larger by continuity).
This compares lower bounds, not the actual dimensions.

Replay the strongest certificate:

    python3 -BS audit_best.py multi-best.json | diff -u audit-best.json -
    python3 -BS audit_best_matrix.py multi-best.json | diff -u audit-best-matrix.json -

The five-branch discovery used the same reverse search as the two-loop
control but preserved a shortest found return separately at each
different departure position on the original 44-edge cycle. With
four million states allowed in each search direction, it found four
distinct alternative departure positions 3,6,16,23. The candidate
paths are checked directly, not inferred from a state count. The
reverse-target prefix shortening searched for the phase of the
34-digit-per-arm second branch, using 2.5 million reverse nodes and
randomized forward routes. Trial 843 reached it with stems 7504 and
7476; appending the remaining 14 digits of each original cycle
returns to the common phase of all five loops. This gives the final
7518/7490 stems, independently verified. This is a discovery reduction,
not an assertion of shortest possible preperiod.

## Initial two-loop control

At the rational level (t=41001/10000), there is a compact Cantor set K of
left-arm values satisfying

    dim_H K > 1/63,
    t + (K - K) ⊂ S ⊂ L₃ ∩ M₃.

The dimension lower bound improves the previous 1/11388 bound in
[the earlier 4.1001 construction](../2026-12-31-rational-41001/README.md)
by a factor of about 181. The old loops used thousands of digits;
the new paired returns have lengths 22 and 34 on each arm. The stems
are much longer, 44,692 and 44,450 digits, so the proved physical
neighborhood is extremely small. This improves the local dimension
certificate, not an estimate of the actual dimension or the width of
a spectral interval.

## Finite certificate and passage to infinite words

Use the five reversal-invariant ordinary bans

    131, 2132, 2312, 2313, 3132.

The literal stems u,v and two pairs of loop words p_i,q_i are in
`short-pair.json`. For the digit map (f_k(z)=1/(k+z)), write
(C_w=prod_{kin w}[[0,1],[1,k]]). The original bilinear exact
height equation is (H_0=[[0,10000],[10000,-11001]]), where
(H_0(X,Y)=10000(X+Y)-11001). Direct integer arithmetic establishes

    H = C_u^T H_0 C_v = [[8848,5856],[4841,-8098]],
    C_{p_i}^T H C_{q_i} = ±H       (i=1,2),
    det H = -100000000.

An independent checker evaluates these equalities by the elementary
bilinear digit recurrences, not the matrix multiplications.
Both arms start with two binary digits. Each stem and loop respects the
five bans, every loop returns to the initial suffix state of its own
arm, all 12 possible crossing seams are legal, and each full stem or
loop can be immediately followed by an infinite all-2 tail. All these
facts are checked on the literal words. Consequently **arbitrary**
independent concatenations of the two loops in the two arms preserve
the ordinary language; matched concatenations preserve the exact
height equation.

Indeed for any infinite matched loop sequence, the transformed
bounded residual at the completed returns is always ±H. Dividing it
by (10000(c_uX+d_u)(c_vY+d_v)) with the total read matrices
shows the original residual tends to zero as both read lengths tend
to infinity; the positive-digit convergent denominators grow
unboundedly. Thus every matched pair has sum (t-3). Let K be the
set of possible full left arm values. Each (xin K) has a matched
right arm (t-3-x), and crossing independently selected left and
right arms realizes (t+x_1-x_2).

All noncentral 3-sites have their entire radius-two window contained
in an ordinary arm because the first two digits are binary. Exact
interval evaluation of the 60 legal radius-two windows on
(J=[5/19,19/24]) bounds their heights by (139957/34155<4.097702).
Other sites have digit at most 2 and height below 4. Both checkers
separately bound the whole independent entrance rectangle using
only the first 16 stem digits, placing its central height strictly
above the guard by more than 0.00239 and inside (4.082,4.52173).
Thus every cross-pair height is the actual attained global maximum.
Truncate at completing returns and pad both arms with all 2s; every
finite padded defect still meets the guard and its marked heights
converge to the cross-pair height. The existing finite-defect return
criterion gives L membership by increasingly accurate copies with
long all-2 separators. The existing support theorem for this range
promotes those strict finite padded maxima and their limits to S
(see the earlier construction for the same argument and links).
No closure argument in this proof gives an interval.

## Strict dimension lower bound, with exact rational weights

Before the common left stem, the two left maps form an IFS of
strictly contracting differentiable Möbius maps on J. Their first
digits are distinct (2 and 1), so the two first-digit cylinders have
a positive separating gap (5/43); hence the full two loop cylinders
are likewise separated. The common stem is bi-Lipschitz on J and
does not change dimension.

For the two loop matrices the exact minimum derivative lower bounds
on J are (m_i=(c_i+d_i)^{-2}), with

    (c_1+d_1)^2 = 7509121434004969
    (c_2+d_2)^2 = 11874466646860555324161.

The exact integer tests in both audits establish

    555^63 * 7509121434004969       < 1000^63
    446^63 * 11874466646860555324161 < 1000^63
    555 + 446 > 1000.

Putting (z_1=555/1000,z_2=446/1000), we have
(z_i<m_i^{1/63}) and (z_1+z_2>1). By continuity these inequalities
still hold for some exponent (s>1/63). Give the two branches
Bernoulli masses (z_i/(z_1+z_2)le m_i^s).
For scale r, stop each code at the first word whose product of
derivative lower bounds is less than r. The predecessor product
is at least r; any two distinct stopping cylinders separate at
their common-prefix split by at least the fixed first-level gap
times r, because the common-prefix product is at least r.
Each stopping cylinder's mass is at most r^s. Thus a ball of radius r
meets only a bounded number of such cylinders, uniformly in r, and
has mass (O(r^s)). The mass-distribution inequality proves
(dim_H Kge s>1/63).

This improves the known constructive lower bound, without making a
claim on the actual size of the gap-free neighborhood.

## Discovery and reproducibility

Rather than reading each arm according to the unbounded actual
convergent denominator, choose the next arm deterministically from
the residual and the exact boundary-zero derivative comparison in
the prior rational-fiber automaton theorem. In the C++ code the
language hulls are outward rational enclosures (denominator 2^40).
The four endpoint signs are evaluated with exact signed 128-bit
integers. At a zero on a vertical edge the partial derivative is
(Ax+C); at a zero on a horizontal edge it has magnitude
(n^2/|Ay+B|) since (|det H|=n^2). Thus the selected arm can be
computed without storing huge prefix denominators.

A partial BFS of 1,500,002 vertices reaches no cycle in that sampled
subgraph. A randomized DFS using 1,000 reproducible seed trials
then finds a 44-edge cycle (22 digits each), with a long initial path.
A reverse traversal from its 44 cycle states enumerates both
possible predecessor arms, checking the inverse digit transform and
the predecessor's deterministic read decision. A bounded forward
search from alternate outgoing edges of the existing cycle detects
a new return through this reverse set. Combining the path to the
cycle with the path along the original cycle gives a second return
of length 68, with a different initial digit. The bound of 2,500,000
nodes in each direction is explicit. These are **partial discovery
searches**, not optimality or graph exhaustion claims; only the
literal witness and exact audit are required for the theorem.

Replay the theorem (both independent checks):

    python3 -BS audit_pair.py short-pair.json | diff -u audit-pair.json -
    python3 -BS audit_matrix.py short-pair.json | diff -u audit-matrix.json -

Optional discovery replay (single-thread C++20, deterministic
Mersenne-Twister seed in the source; first search can take minutes):

    g++ -O3 -std=c++20 discover.cpp -o discover
    ./discover 41001 10000 1500000
    python3 - <<'PY'
    import json
    x=json.load(open('best-random.json'))
    open('shortcycle.txt','w').write('\n'.join(x['prefix']+x['returns'][0])+'\n')
    PY
    g++ -O3 -std=c++20 alternate.cpp -o alternate
    ./alternate 41001 10000 2500000
    python3 - <<'PY'
    import json
    u,v,a,b,c,d=open('alternate-short.txt').read().splitlines()
    json.dump(dict(t='41001/10000',prefix=[u,v],returns=[[a,b],[c,d]]),
              open('short-pair.json','w'),indent=2)
    PY

The exact audit remains valid with any discovery implementation.
The supplied source includes the state hull generator and observed
logs. The first-digit cylinder separation, fixed-point return
identities and guard do not rely on a floating approximation.

Optional discovery replay for five branches and shortened entrance:

    g++ -O3 -std=c++20 multi.cpp -o multi
    ./multi 41001 10000 4000000
    g++ -O3 -std=c++20 prefix_opt.cpp -o prefix_opt
    ./prefix_opt 41001 10000 2500000

The latter replay is intentionally stopped after trial 843 (844 total)
to recover the already audited entrance. `alternate-short.txt`
contains the two-loop phase used as the reverse target; the frozen
shorter entrance in `multi-best.json` appends the remaining suffix
of the original loop as described above. Exact replay of the
mathematical witness needs neither of these discovery scans.
