# A circle covering criterion, with a finite discriminant test

Use $t>4$, $T=t^2/4$, and a real parameter $z$ modulo 1.
For integer $p,q$ let
$$
                   F_{t,z}(p,q)=(p-qz)^2-Tq^2 .
$$
Write $M[Q]$ for the set of $t$ for which some $z$ satisfies
$|F_{t,z}(p,q)|\ge1$ for every $p\in\mathbb Z$ and
$1\le q\le Q$. One may check reduced pairs only by homogeneity.
There is no condition at $q=0$ beyond the automatic minimum 1
on nonzero vectors there.

## 1. All denominators

The following is the indefinite-form description of the Markov
spectrum in coordinates with a chosen minimum. We give a proof
to keep track of the denominators and both signs.
$$
                  M\cap(4,\infty)=\bigcap_{Q=1}^\infty M[Q].
                                                                  \tag{1}
$$
For a marked bilateral sequence with central digit $a_0$ and
outward fractions
$$
           x=[0;a_1,a_2,\ldots],\quad
           y=[0;a_{-1},a_{-2},\ldots],\qquad t=a_0+x+y,
$$
choose $z=x-t/2$. Then
$F_{t,z}(p,q)=(p-qx)(p-q(x-t))$.
For each $j\ge1$ let $p/q=[0;a_1,\ldots,a_{j-1}]$, using $0/1$
when $j=1$. In lowest terms one has
$$
                 |F_{t,z}(p,q)|=t/h_j ,                         \tag{2}
$$
where $h_j$ is the Perron height at position $j$. Indeed
the two roots at a cut are the right fractional tail and
$-a_i-[0;a_{i-1},a_{i-2},\ldots]$. Their distance is that cut's height.
Moving the cut to the right by one applies $u\mapsto 1/u-a_j$
to both roots. After $j$ steps the matrix is unimodular with
bottom row $\pm(q,-p)$ by the convergent recurrence.
Taking differences yields (2). For the left side a convergent $r/q$ of $y$ gives the corresponding height with
$z_y=y-t/2=-z-a_0$, since
$F_{t,z_y}(r,q)=F_{t,z}(-r-a_0 q,q)$.

The distance to the closer root when $|F_{t,z}(p,q)|\le c$
for $1\le c\le 11/10$ is at most
$$
   \sqrt T-\sqrt{T-c/q^2}
        =\frac{c/q^2}{\sqrt T+\sqrt{T-c/q^2}}
        <\frac1{2q^2}.                                         \tag{3}
$$
This is the larger of the possible distances on the inner
and outer sides. By Legendre's convergent criterion, for a
reduced pair and irrational roots $p/q$ must therefore be a
convergent of $x$ or $-p/q-a_0$ must be a convergent of $y$,
since the negative root is $-a_0-y$. The denominator stays $q$ and integer translation
of the argument is accompanied by the corresponding translation
of the numerator. Thus the absolute form value in (3) comes
from a noncentral height at a prefix of denominator $q$ on
one of the two arms.

If $t\in M$, shift a representing sequence to positions of
heights tending to $t$ and pass to a bilateral limit. Its
digits are bounded and its center attains $t$ as the global
maximum. By (2),(3) no form value can be strictly smaller than
1 in absolute value. Conversely, if all finite tests pass,
the compact circle and nested closed sets give a simultaneous
$z$. The roots are irrational since a rational root would
give value 0. Choose the lift for which $x=z+t/2\in(0,1)$.
Write $t-x=a_0+y$, $0<y<1$, $a_0\ge3$. Use the continued
fractions of $x,y$ to construct the two arms. Equation (2)
bounds every noncentral height by $t$, giving (1).

## 2. Rational holes

For each reduced $p/q$ with $q\ge1$ remove on the $z$ circle
the two open intervals
$$
 \left(\frac pq+\sqrt{T-1/q^2},\frac pq+\sqrt{T+1/q^2}\right),
 \qquad
 \left(\frac pq-\sqrt{T+1/q^2},\frac pq-\sqrt{T-1/q^2}\right).     \tag{4}
$$
Using one complete residue system for $p$ suffices.
These are exactly the forbidden positions. Thus $t\notin M$
if and only if finitely many of these open intervals cover the
whole circle. Contact only at endpoints leaves the contact
point admissible unless covered by another open interval.

In the root coordinate $x=z+t/2$ the description is
$$
 K_t=\mathbb R/\mathbb Z\ \setminus\!
       \bigcup_{p/q}\left(\frac pq-\beta_q,\frac pq+\alpha_q\right),
 \qquad t\in M\ \Longleftrightarrow\ K_t\cap(t-K_t)\ne\varnothing,
$$
where $\beta_q=\sqrt{T+1/q^2}-t/2$ and
$\alpha_q=t/2-\sqrt{T-1/q^2}$.
The sets $K_t$ increase with $t$. The reflected translate moves
as well, so membership of $M$ does not follow by monotonicity.


## 3. Exact finite events

On any compact parameter interval, $M[Q]$ can only change at values
where **$t^2$ is rational**, with a small description in terms
of the denominators. Between coincidences of endpoints of (4)
the cyclic order is constant. The status of full coverage of the
circle by the open intervals is determined by this order and the
oriented endpoint pairs. Each interval has length strictly below
one. The test at the event itself must still include all endpoint
positions.

Choose lifts at a coincidence, writing the two fractions as
$p/q,r/s$ by allowing integer translations. There are signs
$\varepsilon,\eta\in\{1,-1\}$ with
$$
          (p-qz)^2-Tq^2=\varepsilon,\qquad
          (r-sz)^2-Ts^2=\eta .
$$
If $p/q=r/s$, reduction and $T>4$ force the same endpoint
function, so this cannot change the order. Otherwise put
$D_1=ps-rq\ne0$. Subtraction gives
$$
 2z=\frac{p}{q}+\frac{r}{s}
              -\frac{\varepsilon s^2-\eta q^2}{q s D_1},\qquad
 t^2=\frac{(D_1^2+\varepsilon s^2-\eta q^2)^2
                      -4\varepsilon s^2 D_1^2}{q^2 s^2 D_1^2}.   \tag{5}
$$
In particular both $z$ and $T$ are rational there. Only boundedly
many lifts need be considered on a fixed compact interval, since
$|p/q-z|$ and $|r/s-z|$ are bounded. This is a finite list of
necessary candidates, including coincidences that do not affect
coverage. The signs of the square roots in (4) and endpoint
coverage must be checked separately.

In $(4,5)$ one has $|D_1|<6qs$ by the triangle inequality.
Thus a squared height at an internal endpoint of $M[Q]$ has
reduced denominator less than $36 Q^8$. In particular every
bounded complementary interval of $M[Q]$ with both endpoints
there has length $>1/(12960 Q^{16})$. This last separation is
very weak. We use a quantitative margin on actual approximating
sequences instead. Equation (5) makes no rationality assertion
about endpoints of the limiting spectrum.
