# Finite families and the cost of exits

For $a=1,2,3,4$ write $F_a(t)=1/(a+t)$, $F_{uv}=F_u F_v$
by composition, $Q_u$ for its continuant denominator and
$\ell_u=Q_u^{-2}$. On $[0,1]$,
$$
     \ell_u/4\le |F_u'|\le\ell_u,\quad
     \ell_{uv}\in[\ell_u\ell_v/4,\ell_u\ell_v],\quad
     25^{-|u|}\le\ell_u\le 2^{1-|u|}.
$$
Use $J_4=[1/5,5/6]$ for fractional tails. Its one-letter
images are separated.

## 1. Definition

Choose a central digit $a_0$, outward entrance words $U_0,V_0$
and at least two pairs of nonempty words $(u_i,v_i)$.
The $u_i$ are all distinct with a common length, and likewise
the $v_i$ with a possibly different length. Put
$A_i=F_{u_i}$ and $B_i=F_{v_i}$. For a finite code $W$
write $u_W,v_W$ for the concatenations. Require that

* after the entrance, **every** infinite common code gives
  $h_0=q$,
* for fixed ending words $P,Q$ and a fixed $c<q$,
  for **all independent** finite codes $W,Z$ (including
  empty), the outward strings
  $U_0 u_W P,V_0 v_Z Q$ about $a_0$ have every noncentral
  site **of the resulting finite word** at most $c$, under
  arbitrary infinite exteriors on the four digits.

These are the families defining $\delta_2$ in [the statement](README.md).
Each supplies a compact subset of the strict fiber, by
taking limits of the second condition. Its dimension $D$
is that of either projected code set, since the exact
coordinates sum to $q-a_0$. It is positive by separation
and a uniform lower bound on derivatives. Passing from
single symbols to all pairs of symbols as new symbols
leaves $D$ unchanged and makes both lengths even.

There is a conjugacy. With
$T=F_{V_0}^{-1}(q-a_0-F_{U_0}(\cdot))$ in fractional-linear
notation, $T A_i=B_i T$. Indeed these identities hold on
the infinite left code set by concatenation, hence as
projective identities since that set has at least three
points. Conversely this finite test suffices for the first
condition if $T$ sends an attracting code point to the
corresponding point on the other side. Apply all finite
codes to this point and use continuity on the projective
line and contraction. The second condition with a strict
margin admits finite verification. For every site truncate
both directions at a common radius, using full exterior
tail intervals $J'_4$ given by the extrema of the actual
four-digit shift. These can be computed by iteration or
the two alternating periodic expansions. Test the finite
set of possible windows with the site inside the finite
word. It is obtained from the regular languages of the
independent strings and arbitrary extensions. The excess
in an upper bound tends uniformly to zero by contraction,
so the tests eventually certify a possibly smaller margin.

## 2. From a strict family to an exit

Let a family as in the first condition be uniformly strict
at all other sites on infinite common codes. This is the
output of [the rational dimension theorem](../2026-12-28-rational-dimension/README.md).
Write $q-\gamma$ for a common noncentral bound.
The bi-infinite concatenations of the $u_i$ alone, in
either orientation, have **all** their heights at most
$q-\gamma$. Each finite piece at each site occurs
arbitrarily far down a common code, away from the entrance.
Pass to the limit. The same holds for the $v_i$.

Take a threshold $q-\gamma<u<q$ and the graph
$A(u,k)$ of [finite minimum tests](../2026-12-28-components/interpolation.md#1-the-finite-graphs)
on the four-digit alphabet with $u+e_k<q$. Each of these
two bi-infinite languages lies in a single component for
its arm. Indeed any two finite pieces with indicated
block phases occur successively in either order in legal
concatenations. In each case the dimension of one-sided
tails in this component is at least $D$, since forgetting
the finite entrance is bi-Lipschitz. Assume both components
are principal, meaning they contain the all-2 cycle.

Choose a fixed $R$ so that changing either of two tails
beyond $R$ digits affects a height by less than
$\min(\gamma,q-u-e_k)/8$. At the beginning append to
the entrance a fixed common code with at least $4R+4k$
digits on either arm. At the end of each freely chosen
code append a fixed word of whole blocks long enough
that the last $2k$ digits are fixed. From the resulting
vertex take a path in the corresponding graph to the
all-2 cycle and continue with at least $2R+2k$ twos.
These give fixed endings $P,Q$.

To check safety, sites at distance at most $R$ from
the marked center have the same radius-$R$ window as
on a common infinite code. A farther site before the
new exit path matches such an individual arm in that
window if the window stays before the exit. For windows
reaching the exit, take the fixed final string of whole
blocks with at least $4R+4k$ digits. The string through
the exit and the 2s there is part of a path from a
bi-infinite concatenation to the all-2 cycle. Such
windows therefore have comparison height at most $u+e_k$.
Any positions too near the end for this comparison are
2s and have height below 4. This proves the common margin
with independent codes, including the empty choices.
The fixed preliminary common code preserves $D$.

## 3. When all the dimension can exit

For $\delta>0$ there are strict families as in Section 2
with $D$ arbitrarily close to $\delta$, by
[the extraction theorem](../2026-12-28-rational-dimension/closure.md).
For each family take $u<q$ sufficiently close to $q$
and $k$ sufficiently large. We have the following bounds
on nonprincipal components in $A(u,k)$.

* For $q\le4.127328$ or $4.216371<q\le B_1$ use
  [the two separator menus](../2026-12-28-crossings/separators.md#the-nonprincipal-components).
  Here $B_1=4.324137906377829448\ldots$ is the
  [second chain value](../2026-12-28-chains/README.md).
  All nonprincipal cyclic components are simple cycles.
  Since $D>0$, neither arm can lie in one.
* At any $q$ in the [closed bands](../2026-12-28-bands/README.md)
  one may use the [same split proof](../2026-12-28-bands/check.md#the-graph-argument)
  with $u$ just **below** $q$. The upper tests in the
  relevant subdivisions only improve as $u$ decreases,
  and the actual inserted heights are bounded by a
  fixed $c<q$. Choose $u>c$ and retain the upper error
  requirement on $u+e_k$. At either subdivision endpoint
  choose a containing subdivision separately for each
  split. A nonsimple cyclic component has a split in
  either direction. Each designated child for a separator
  has more than one infinite future in that component.
  Choose one unequal to the limiting separator and then
  sufficiently long padding to make the comparison strict.
  The [two-cut argument](../2026-12-28-components/interpolation.md#1-the-finite-graphs)
  makes the component principal.
* For the remaining rational $q\le4.49$, choose $u$ in
  $[4.115,4.2171]$ or $[4.319,4.4901]$, respectively,
  and below $4.49$. The [past-dependent tests](../2026-12-28-components/refinement.md#the-parameters-tested)
  bound both one-sided dimensions of every nonprincipal
  component by $0.06$ (the all-4 cycle has dimension zero).
  Take $D>0.06$ when $\delta>0.06$.
* For $4.49<q\le4.52$ take $u>4.49$ and apply the
  four-digit row of the same tests with $D>0.08$.

In all these cases Section 2 applies to families with
dimensions tending to $\delta$, so $\delta_2=\delta$.
For $\delta=0$ this equality is automatic. At a rational
in the conjectured interval where $d'$ exists in
$(0,\infty)$, the upper increment bound forces
$\delta\ge2s-1>0.1$, since $d(t)>11/20$ by the
[word pressure bound](../2026-12-28-absolutely/words.md).
Thus $\delta_2=\delta$ and the lower bound forces
$\delta\le2s-1$ as well.
