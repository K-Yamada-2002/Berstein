# Independent review of the finite-to-infinite argument

## 1. Moving-ceiling table

For b in (4.1,4.312], let H<b and assume the right-ray limsup
on one parity A is <=b-epsilon (epsilon=10^-4). All digits
are ternary: first the height bound excludes digits >=5,
then a 4 has height >=4+2/5> b. The ternary fractional hull
J0=[5/19,19/24] follows by iterating on [0,1] and is invariant.
Use D=2^60, E=floor(D epsilon), and exact outward integer
reciprocal updates for I(w) bounding D F_w(J0). A word of
length k+1 with a 3 at position j is excluded at ceiling t=Db
only if its lower possible height, plus E when j is color A,
strictly exceeds t. Such a finite local word cannot recur
arbitrarily late in the given ray because the relevant limsup
is bounded, including at equality by closed lower tests.

At a cut after w, changing the next digit upwards at A or
downwards at B increases the earlier A heights and decreases
the earlier B heights. If diam I(w)<E, the perturbation at
all sites before w is <epsilon. Test up to three new free
digits after the mismatch followed by all 3s. Inside w, if an A
height's increase is directly bounded by E strictly, use the
original low-parity margin; otherwise bound the full new height
by the precomputed upper reciprocal values. Directly bound
all new 3 sites and the terminal all-3 run. All 1 and 2 sites
are below 4. Any test with upper cap strictly less than Db
certifies a change for all sufficiently late occurrences, since
limsup gives uniform slack for the finite list of strict margins;
old B sites only decrease and old A sites outside w use their
strictly sub-epsilon increase. The original H<b supplies
a uniform bound at earlier sites, and a long enough preceding
run of 3s can subsequently switch to all 2s with H<b:
late 3s then have left arm beginning with many 3s and right
arm beginning 2 or 3, heights below 4, and older sites converge
uniformly to the original ending.

The checker builds nested graphs of colored word overlaps,
starting at all six colored digits. Each retained edge
has the closed ceiling interval obtained by intersecting
its prefix/suffix intervals with these necessary lower and
upper restrictions. The upper restriction is necessary only
when no sufficiently late increasing departure exists. If
there is no departure arbitrarily far out, then inductively
every sufficiently remote word remains on an edge whose
interval contains Db. Keeping only edges internal to SCCs
does not lose a ray's eventual edges (finite component DAG).
Keeping a graph that combines intervals at different b only
weakens the necessary condition. Increase length through 33
and then expand the new-digit lookahead to 2 and 3 in branching
SCCs, retaining simple cycles. At the end every retained vertex
has one successor, hence every such ray eventually follows
one of the 334 colored cycles at a ceiling in its closed
recorded interval. Each has even length, perhaps a power of
its primitive period. Exact trace/continuant comparison shows
the A maximum is at least the B maximum, hence the full
period maximum m<=b-epsilon. The three equal-parity table
entries reduce to the two primitive orbits 113 and 11113113.
This reasoning certifies the implication, not realizability
of every table row.

## 2. Termination and the support criterion

When an increasing departure exists arbitrarily far out use
section 1 and switch its all-3 end to 2s. Otherwise the ray is
eventually periodic in the table. For all 331 one-parity rows
the exact stored receipts give a direct change to all 2s in
both reading directions with every individual height <m.
For a cut, the last complete period plus 32 twos suffices
for the outward height upper bounds: three preceding copies
give safe incoming hulls; digits 1 and 2 are below 4<m.
Older heights at each phase are obtained by iteration of
the increasing even-period map, hence lie strictly between
the new right fraction at the last tested phase and the
original fixed point. The opposite fraction is unchanged.
At old maximizing phases the strict decrease persists for
every finite iterate. The supremum is still m by convergence
towards the old periodic side. The independent radical
checker tests all sites, not only 3s, using the complete
quotient product, exact discriminant, and squaring predicates
in the compositum with sqrt(2). For an eventually periodic
ray move this cut far out and split the retained stretch in
halves. Sites in the earlier half agree on growing windows
with the original word, sites in the later half with the
modified periodic word. Both have uniform margin below b.

The two remaining primitive periods are each rotations of
their reverse. If the original ray is not globally periodic
there is a departure from its periodic orbit in the reverse
direction, of height <=H. By the previous independently
verified departure-threshold equality for periods <=16 and
thresholds in [4.1,4.312], there is a departure ending all 2s
at any sufficiently close cap strictly below b. Rotate or
reverse as appropriate, and use the same two-margin argument.
The only exceptions are thus the globally periodic orbits
themselves, and if either admits any departure below b it
also terminates on both sides. This proves termination on a
one-sided low parity ray preserving any prescribed finite
piece of the original past.

For t in J without S, the [verified component and pressure
bounds](../2026-12-29-cut-free-bounds/README.md) make the
exceptional spectrum nowhere locally full and put t below
4.31158. Choose u outside M with t<u<4.312 and u-t<epsilon/2.
For sufficiently long overlap windows, local lower-height
tests give an exact finite graph for X_u: every path has
height <=u+e_k with e_k smaller than the open gap around u.
Such a path's maximum belongs to M, hence <u. By the
[principal component criterion](../2026-12-28-component-dichotomy/proof.md)
we may require that the maximum m of the principal (all-2)
component P be strictly below t, by taking the threshold
sufficiently close and nested finer graph.

Consider any bilateral path avoiding P. If one parity is
everywhere <=u-epsilon, terminate far away on each side by
the preceding lemma. The fixed finite middle can reach P and
be reached from P in the exact graph, contradicting avoidance.
If a global exceptional periodic orbit cannot terminate then
its cycle must be isolated from every other bilateral path:
any incoming/outgoing connection would give a departure at
height <u when continued by the cycle on the other side.
Each such orbit has both parity maxima equal. Delete these
cycles too. There is a common finite N on remaining paths
such that each length-N block sees a height >u-epsilon in
each parity. Otherwise translate increasingly long bad
blocks to zero, fix the missing parity by subsequence,
and use compactness of the finite graph to get an entire
bad parity on a path still avoiding the deleted vertices.

For t' near t, keep m<t'<u and a fixed positive fraction
of u-t as gap to u. Every Lagrange ray of constant t'
eventually stays in a recurrent SCC of the graph, not P
(otherwise limsup<=m). Its sufficiently late height blocks
must obey the uniform N estimate with threshold
t'-epsilon+eta for sufficiently small fixed eta>0. Indeed
a sequence of late counterexamples would limit to a
bilateral counterexample at u-epsilon; finite past heights
converge to the infinite-past ones. On isolated cycles both
parity maxima are t' and period <=8, so enlarge N and take
eta<epsilon. A bilateral centered word of maximum t'
cannot have both eventual SCCs P (the entire path between
would lie in P), so the same result holds in at least one
direction. A finite subcover gives N and eta uniform on
compact subsets of J without S.

Conversely for t in S the verified all-2 padded
characterization supplies finite words with padded maxima
converging to t. Concatenate successively with growing 2
runs, choosing before each word enough twos that all
non-two digits through that word are a proportion <=1/j
of the length at its start. During the intervening run
the proportion only falls. Heights on the finite words are
uniformly close to the padded ones because the minimum
adjacent run length tends to infinity; elsewhere they are
below 4. The resulting limsup is t with digit 2 of density
one. Positive density-one implies arbitrarily long all-2
blocks (otherwise the complementary digit density would
have positive lower bound). These yield both parities low.
The preceding uniform result shows long low-parity blocks
are impossible for t outside S. Finally S subset L and
dim_P((L without S) intersect J)<1, so inclusion of J in L
forces J subset S. Relative closedness then gives the
equivalence with the low-parity property on just a dense
subset of J.

## 3. Left endpoint graphs and reflection

For a genuine left endpoint a choose a finite overlap graph
of lower-height windows with bound u strictly between a,b
and error small enough that all heights <b. In M every
path therefore has H<=a. In L every bilateral path in
any one recurrent SCC has H<=a: close growing finite
windows to periodic paths within that component, then
use their maxima in L below b. A genuine Lagrange peak
limit lies in one such component since its generator
eventually remains there. Outward arms at the centered
maximum are independent once a central graph edge is fixed,
and each must be extremal among admissible continuations.
Alternating greedy optimization in a finite graph updates
a finite set of states and parity, so both arms are
eventually periodic and quadratic. All subsequent L arguments
respect the single-component restriction, not arbitrary
transient paths.

At a centered nonperiodic witness with height a and quadratic
outward fraction x, writing c=central digit plus opposite
fraction, D_x=x-x', one has c+x'=a-D_x>0. If x'>=-1 this
is immediate since c>1; otherwise 1/x is reduced and purely
periodic. The corresponding periodic backward comparison
has height -x'+x at its cut, <=H=a as its entire orbit
occurs asymptotically in the original ray. Equality implies
c=-x', so by continued-fraction uniqueness the whole word
is periodic. This proves strictness for nonperiodic witnesses.
When both arms are eventually periodic a periodic whole
word gives a positive irrational of rational square; the
normalized trace is a-(D_x+D_y)/2, vanishing only in this
periodic case.

Suppose two outward fractions x=F_W(H_P), y=F_V(H_Q)
at centered nonperiodic witnesses have primitive periods
P,Q, where sigma^k P=reverse(Q); W,V are finite prefixes.
Orient the latter witness's y arm on the right. The
actual past read backwards at the cut after V is
u=F_{reverse(V)}(1/c), and the reversed periodic fraction is
tau=-1/H_Q'. With digit prefix matrix entries A,B,C,D,
the identity (C H_Q'+D)(c+y')=(B+cD)(1+u H_Q')
shows tau!=u and sgn(D_y)=(-1)^|V| sgn(tau-u),
using positivity of c+y', positivity of the nonconjugate
Möbius denominator and the determinant (-1)^|V|.
Splice the reverse second witness into the first after
W plus k+j|P| digits, deep in the common periodic stretch
so all overlap graph windows stay admissible. In L the
two components share the same periodic orbit after reversal
and hence coincide. The new height is <=a and differs
strictly by fractional comparison, thus
(-1)^(|W|+k+j|P|)(tau-u)>0 for all sufficiently large j.
This implies even |P| and sgn(D_y)=(-1)^(|W|+|V|+k);
interchange the arms (same k mod even period) to get
sgn(D_x) identical. This argument also applies to the same
arm twice. A period with reflection parity k consequently
has sign (-1)^k. If both reflection shifts are odd, the
two conjugate differences are negative, and every other
embedding increases the sum; degree is two or four.
In a nonperiodic L witness every eventual cycle admits
a departure within the same SCC (otherwise that SCC
would be just the cycle). Insert such a departure at an
arbitrary repetition far out. The strict lowering sign
forces an even primitive period. Equal cycles in any
such departure setting impose equal aligned prefix parities.

## 4. Rational left endpoints with two low tails

With one central-parity low tail, the whole word cannot be
periodic because its centered maximum would recur at even
positions. For M an increasing departure arbitrarily far
out would give H in (a,b), contradiction; section 1 forces
a table period. For L the eventual low cycle is connected
both ways to P by section 2, using reversal for the inward
connection (including the exception: the nonperiodic
witness itself supplies a departure). Choose a single
threshold u<b above the two connection costs and a, and
arbitrarily long graph radius. The component containing
the L witness thus contains P. Periodically close
arbitrarily long centered blocks through all-2 with longer
2 runs. Periodic heights lie below b and hence at most a
and converge to a, proving a in S. If there were a
strictly increasing all-2 termination below b, increase u
to exceed its cost. The modified path stays in that same
component (its left half in it and right tail P), so its
peak could be approximated periodically to violate the L
gap. Thus the increasing-departure exclusion and table
restriction are valid for the L witness as well.

Both outward fractions for rational a have the same field
and opposite conjugate differences. Exact discriminant
products and overlap of ceiling intervals in the 334 table
give only 390 ordered same-field pairs, all equal or
parity-preserving reversals. Reversed cycles are impossible
by section 3, so the outward periods are the same up to
even rotation, and not self-reflecting. Since the table
starts at the central parity (even), both aligned prefix
lengths are odd, so the rational unimodular transformation
between the two quadratic fractions has determinant one.
For its bottom row C,D the norm formula gives
N(Cx+D)=-1. This requires the discriminant to be a sum of
two rational squares. Excluding odd valuations at primes
3 mod 4 is justified by descent modulo such a prime; the
partial factor test is conservative. It leaves 18 rows,
nine after self-reflection exclusion.

On each of the nine periods, the archived UP words certify
one increasing departure ending all 3s. All new and nearby
sites are bounded above by exact directed reciprocal
arithmetic using 40 or 41 prior periodic digits; older
sites have at least 22 preserved following digits with
oscillation 1/F_23^2<epsilon and old period height <=b-epsilon.
All-3 endings can switch to 2s as in section 1. If b
strictly exceeded the direct cap, place the departure
far out with strictly increased central height, contradiction.
The lower bound b>=m+epsilon and the upper direct cap
already rule out one row.

On four further rows use the conjugate-sign-positive arm.
Read the actual past towards the center from its terminal
cycle. By the cut sign identity in section 3, the first
change from the reverse periodic orbit raises the earlier
even heights (increase digit at A or decrease at B).
Exhaust each such mismatch and all ternary continuations
through length 24, from all phases with 40 or 41 known
preceding periodic digits. Prune only if a 3 has a full
height lower bound strictly above the candidate floor.
No reduced cap for either parity is used here. The four
trees close at 29,29,43,31 nodes; hence a exceeds the floor.
Two more rows are excluded and two lower endpoints improved.
All remaining b windows are rounded outwards in units
10^-12. No mesh input is necessary for these b restrictions. To convert to
a windows, use the separately verified distance estimate in
[mesh review](../../../research/2026-12-28-codex-audit/mesh.md)
with tolerance 1/(2*10^13+1); the midpoint of (a,b) must be at
distance at least (b-a)/2 from L3 intersect M3, since that set
is contained in either classical spectrum. Therefore
b-a<=2/(2*10^13+1)<10^-13. This step does not require b itself
to be a point of either spectrum.
