# The test using side determinants alone

Use the generic tiling in [cells.md](cells.md). Call a side
available if its determinant is at least $1/2$. This is a
preliminary test on an itinerary. The actual height test is
[(8)](height.md#the-local-test-at-a-side).

**Proposition.** Through any prescribed available side there
is a doubly infinite path of available sides with at most three
successive crossed sides incident to any one site. The path is
realized by a chord with non-site endpoints.

First, every cell has at least two sides with determinant at
least $1/\sqrt3$. Otherwise $ab+cd=1$ would be strictly less
than $(2/\sqrt3)(1/\sqrt3)+1/3=1$ by (2). Thus every arrival
has an exit, even with this higher cutoff on exits.

For the cutoff $1/2$, call a turn at $W$ forced when the only
two available sides of the cell are its two sides at $W$.
If their determinants are $d,b$, the other two $a,c$ are
less than $1/2$, so (2) gives $d+b>2$.

There cannot be two such consecutive forced turns around $W$.
Write the three successive neighbors in the star chart at
$W=\infty$ as $U_-,U,U_+$, with positive denominators
$r,d,s$. Write $R_-,R_+$ for the opposite vertices to $W$
in the two cells. They are distinct integers since each
has determinant one with $W$. From the two small sides at
$U$ we have
$$
       d|R_+-R_-|=[R_-,U]+[R_+,U]<1 .
$$
In particular $d<1$ and $r,s>2-d>1$. Also $d>2-2/\sqrt3$.
Consecutive opposite-color neighbors form a basis by the other
diagonal assertion. Use representatives with positive denominators.
The identity $U_-+U_+=N U$ holds for an integer $N$ by the
equal signed determinants and primitivity. But
$$
       2<\frac{r+s}{d}=N<
       \frac{4/\sqrt3}{2-2/\sqrt3}=1+\sqrt3<3 .
$$

To start at the prescribed side choose an exit in each of
its two cells. Prefer an available opposite side, and otherwise
coordinate the choices so the exits do not both turn around the
same endpoint of the initial side. This would only be impossible
for two consecutive forced turns. Continue outwards in both
directions. After any turn prefer an exit not sharing the last
turn's vertex. If the same vertex is kept twice in succession,
the second turn must have been forced. A third would give two
successive forced turns. This gives the required bound also
at the initial side. The dual tree and the last observation
of [cells.md](cells.md#stars-and-paths) prove the proposition.

## Finite local coordinates

The future at an entrance $WU$ has only three possible exits.
Normalize $W=(1,0),U=(0,d)$ with the cell ahead on the positive
side. The two other vertices are
$R=(a/d,1),V=(1/d,b)$, using (2).
If $\xi=dx$ for the future endpoint $x>0$, then
$$
 \begin{array}{c|c|c}
 \text{exit in the order (first color, second color)}
       &\text{new determinant}&\xi\text{ in terms of }\xi'\\ \hline
 RU &a&a\,\xi'/(d+\xi')\\
 WV &b&(1+d\,\xi')/b\\
 RV &c&(1+a\,\xi')/(b+\xi')
 \end{array}
$$
Here $\xi'$ is the ratio of absolute determinants with the
second and first exit sites, respectively, in that order.
These formulas are immediate by evaluating at $(x,1)$ on the
three exit arcs.

Across $WU$ itself let the other cell have data
$a',b',c'$ in the same convention, reflected. The two other
vertices of the first color lie on opposite sides of $U$ and
form bases with $W$. The corresponding assertion holds in the
other color. Therefore
$$
      a'=i d-a,\qquad b'=j d-b,\qquad
      c'=c+i b+j a-i j d
$$
for positive integers $i,j$. The last equality follows from
(2). At an available side both integers are at most four, by
the upper bound $2/\sqrt3$ on all sides. These are necessary
relations. An arbitrary list of such relations is not assumed
to come from a tiling.
