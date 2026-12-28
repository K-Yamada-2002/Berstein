# Every denominator up to 200,000 on the remaining interval

28 December 2026. Based on `8782414cf8349f60907d82435cc53de064c1cead`,
upstream pinned at `3d149dc34f94e67fee0bd2a9a51642a9ba8fd537`.
This is a uniform finite-denominator theorem. The parameter $t$ ranges over
a real interval, with the same cutoff and the same slack at every point.

## Statement

For every $4.1\le t\le4.311783$ there is a $z$ modulo 1 such that
$$
           \left|(p-qz)^2-\frac{t^2}{4}q^2\right|
                    >1+\frac{1}{10000}
         \quad(p\in\mathbb Z,\ 1\le q\le200000).                   \tag{1}
$$
The entire closed arc of radius $10^{-16}$ about this $z$ satisfies the
same inequalities with $1/20000$ in place of $1/10000$.

The [circle criterion](criterion.md) equates $t\notin M$ with a cover of
the circle by finitely many explicit open intervals, each with a
denominator. Thus **every such cover in the range above needs a
denominator exceeding 200,000**. The [verified interval on the
right](../2026-12-28-parts/README.md) already covers the rest of the
conjectured range $[4.1,4.52]$. By the [support
criterion](../2026-12-28-components/README.md), if Berstein fails, there
must be a nonempty open interval in this range missing even from $M$.
Indeed, if $M$ contains the range, a flat interval of the dimension
function there would contradict the bound on $M$ off its support. Strict
increase gives inclusion in $L$ too. This argument for the whole range
does not assert equality of the two spectra at arbitrary points.

The cutoff in (1) remains finite. Neither the existence of a simultaneous
$z$ for all denominators nor any new interval in $M$ follows from (1).

## Approximating center and both arms

Use the [finite proximity proof](../2026-12-28-mesh/proof.md), sections
2–4, with the following data. Write $B_k=k\cdot 10^{13}+1$.
For every $t$ in a row, the projection gives two infinite continued fraction
arms with a central 3 of height $t_0$ satisfying $|t_0-t|\le 1/B$.
Only the existence of such arms in the indicated graphs is used.
The guard on other positions will be proved directly.

|row|range for $t$|$B$|graph and entries|
|:--|:--|--:|:--|
|fine|$[4.1,4.217]$|$B_2$|[previous fine certificate](../2026-12-28-mesh/fine.json), 20 pairs|
|tri|$[4.217,4.227]$|$B_2$|[new certificate](tri.json), 3 pairs|
|extra|$[4.227,4.235]$|$B_4$|[new certificate](extra.json), previous one graph, 79 pairs|
|one|$[4.235,4.311783]$|$B_2$|[previous one certificate](../2026-12-28-mesh/one.json), 79 pairs|

The `tri` graph excludes `131`, `2313` and `3132`. Its entries are the
pairs `11/11`, `11/112313` and `11/1123132`. As in the other rows
the graph applies **after** reading the specified stems. In particular,
an internal occurrence of `2313` is allowed there. The graph state for
each stem is selected by [the same suffix rule](../2026-12-28-mesh/geometry.py).
The [new checker](forms.py) verifies the extremal tails and the normalized
transform bounds with the [second arithmetic](../2026-12-28-mesh/audit.py).
The integer induction and the projection of certified bands are unchanged.
The two new ranges use windows of length $.001$, with left endpoints
rounded down and right endpoints rounded up in units of $2^{-58}$.
The Python check also compares the actual overlaps. Details
of the searches and replays are in [experiments.md](experiments.md).

## The cost of varying the discriminant

Let $x,y$ be respectively the right and left continued fractions so that
$t_0=3+x+y$. Use the single real lift $z=x-t_0/2$ throughout. Set
$Q=200000$, $\epsilon=1/B$ and $\delta=4.312\epsilon/2$ in each row. Then
$$
       |F_{t,z}(p,q)-F_{t_0,z}(p,q)|
                 \le q^2 |t-t_0|(t+t_0)/4 < q^2\delta .
$$
We write $F$ as in the [criterion](criterion.md).
It suffices to consider coprime $p,q$ by homogeneity. If the initial
absolute value exceeds $1.1$, the desired inequality follows directly
since $Q^2\delta<.004312$. Otherwise (2) and (3) of the criterion give a
noncentral position on one of the two arms and
$|F_{t_0,z}(p,q)|=t_0/h$ with $h$ its height. The denominator is the
continuant of the stem strictly between this position and the center,
including the case of the empty stem.

### Positions after the entry

At every graph state $i$ let $I_i$ enclose the outgoing tails using the
two checked extrema. To enclose the inward tails let $J_i$ initially be
empty. For each ordered pair of stems $w,u$ ending in states $i,j$,
insert into $J_i$ the interval
$$
             F_{\operatorname{rev}(w)3}(F_u(I_j)).
$$
Here and below $F_w$ with a word subscript denotes the composition of
the digit maps $s\mapsto1/(a+s)$, with the first digit on the outside.
Do this in both orders. Take convex hulls, and propagate $F_a(J_i)$ into
$J_j$ for every edge $i\xrightarrow a j$ until the vector is unchanged.
All intervals are rounded outwards on the $2^{-40}$ grid. The checked
inclusions imply the inward bounds by induction for every finite prefix.
Thus an upper bound for all positions beyond the stems is
$$
        H=\max\left(2+2\cdot\frac{19}{24},\
              \max_{i\xrightarrow3 j}(3+\sup J_i+\sup I_j)\right).
$$
The first term suffices for digits 1 and 2 anywhere on the arms.
If $t_*$ is the lower endpoint of the row, the slack is at least
$(t_*-\epsilon)/H-1-Q^2\delta$.


### Positions inside the entry

For a rival 3 within an entry, write its stem as $w=v3u$. Take
$\left(\begin{smallmatrix}a&b\\ c&d\end{smallmatrix}\right)$ to be the
matrix for $F_v$. Put $X$ equal to the entire opposite arm and $Y$ to
the outgoing tail beyond the rival 3. Thus $Y\in F_u(I_i)$.
The height ratio from the transposed matrix identity in the [entry
proof](../2026-12-28-mesh/proof.md) is
$$
      \frac{t_0-h}{t_0}=
              \frac{b-c+d(X-Y)}{b+d(3+X)} .
$$
The right side increases in $X$ and decreases in $Y$, since
$c+d(3+Y)>0$ and the denominator is positive. Let $D$ denote the
lower bound obtained with the enclosed minimum of $X$ and maximum
of $Y$. Independently bound
$h=3+F_{\operatorname{rev}(v)3}(X)+Y$ above by $H_v$.
Here the convergent denominator is $d$. Hence the slack is at least
$$
           \max\left(\frac1{1-D},\frac{t_*-\epsilon}{H_v}\right)
                       -1-d^2\delta .
$$
The second term uses the target range and applies to the selected
approximants. Other heights in the projection computation need not
satisfy its lower endpoint condition.

The following are outward decimal bounds on the [exact
results](verification.json). Both slack columns account for the
discriminant change.

|row|upper bound on $H$|lower bound on outer slack|entry comparisons|lower bound on entry slack|
|:--|--:|--:|--:|--:|
|fine|4.080473|.0004736|31|.0006212|
|tri|4.176570|.0053682|4|.0008999|
|extra|4.216371|.0003650|109|.0003589|
|one|4.216371|.0001064|109|.0005784|

All lower bounds exceed $.0001$. This proves (1), including both
rational endpoints of every row. For the arc assertion, suppose
$|z'-z|\le10^{-16}$ in the chosen lifts and some absolute form value
at $z'$ is at most $1.00005$. Then
$|p-qz'|/q<99/40$, whence the change in that value from $z'$ back to
$z$ is at most $5Q^2\,10^{-16}=.00002$, contradicting (1).

## Replay

Run from the root with Python 3.12 and a C++17 compiler supporting
128-bit integers. Set `CXX` to select a compiler if necessary.

```sh
f=research/2026-12-28-forms
python3 -BS "$f/forms.py" --audit
python3 -BS "$f/forms.py"
python3 -BS "$f/forms.py" --all
```

The first checks the inputs, hashes, receipt accounting and rational
margins. The second also rebuilds the two new covers from scratch.
The last additionally regenerates the two cited earlier covers. None
of these commands uses the exploratory grid cache.
