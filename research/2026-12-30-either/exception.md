# The exceptional exponent at continuant 26

Use [the two tests (7)](radius.md#reduction-to-two-ordinary-intervals),
$k=\alpha=3-2\sqrt2$ and $q=26$. The limiting displacement is
no longer given by $t=0$.

## Formula

Use the following two products of transformed hulls $Z(K[26])$,
taking opposite endpoints as specified. Each named word is a
stopping prefix. The numbers are exact algebraic endpoints, computed
by continuing greedily with alternating extremal direction.

|$i$|$x_i$|$y_i$|
|---:|---|---|
|1|minimum at `2133`|maximum at `11222`|
|2|maximum at `2111111`|minimum at `111132`|

The infinite strings are respectively
$2133\overline{3133}$, $11222311\overline{132311}$,
$21111113\overline{231113}$, $111132\overline{311132}$ before
applying $Z$. In nine the third rewrite
$2111111\overline{323111}$ gives the same string.

Put $a_i=x_i+y_i$, $b_i=1+k^2 x_i y_i$, $c_i=y_i-x_i$.
Define $(t_*,s_*)$ by
$$
             a_i t_*+b_i s_*=c_i,\qquad i=1,2 .
$$
Then
$$
  R_{k,26}=R_\circ=\sqrt{2(t_*^2+k^2s_*^2)}
                 \in[.0215721859,.0215721860].
$$
The coordinates are approximately $t_*=-.00774502908$,
$s_*=.07659318975$. At $t=t_*,\ u=v=s_*$ there is one contact
per row on each of the two copies (in reciprocal coordinates
the direction is reversed). On every other product the absolute
value of
$$
                 x-y+(x+y)t_*+(1+k^2xy)s_*
$$
exceeds $.000009$. These are interval evaluations in `vertex` of
[one.py](one.py). The determinant is nonzero. The two rows
$(a_1,b_1),-(a_2,b_2)$ have a strictly positive linear combination
equal to $(t_*,k^2s_*)$, with both coefficients exceeding $1/2$.

Thus taking $u=v=s$ and moving $(t,s)$ a little to satisfy
$$
                   a_1t+b_1 s>c_1,\qquad a_2t+b_2s<c_2           \tag{8}
$$
gives displacements of both copies, proving the upper bound.

## Excluding smaller displacements

For $\|z\|\le .021573$ we have $|t|<.015260$,
$|k^2u|,|k^2v|<.003710$. The following table gives guaranteed
contact for the first test in (7) over $[0,L]$, uniformly for
$|k^2v|$ in this range.

|$\lvert t\rvert$ from|to|$L$|
|---:|---:|---:|
|0|.007|.0900|
|.007|.0083|.0763|
|.0083|.010|.0760|
|.010|.012|.0680|
|.012|.014|.0552|
|.014|.01526|.0360|

In the **second** row for **negative** $t$ the same coverage holds
all the way to $.09$ if we also allow the following extra interval.
Take the lower endpoint of product 1 and the upper endpoint of
product 2. If a displacement belongs to this interval, it must be
above the upper end of product 1 and below the lower end of product
2. For **positive** $t$ in this row we need ordinary coverage all
the way to $.09$.

Apply the table after inversion if $u<0$ and apply it with $u,v$
exchanged for the second copy, inverting independently if $v<0$.
Outside the second row, $2t^2+2k^2L^2>.021573^2$. Inside that
row
$$
             2t^2+k^2(.0763^2+.09^2)>.021573^2.
$$
Hence both tests of a displacement in this ball have to use
the extra interval. The signs of $u,v$ are equal, so after common
inversion if necessary $u,v>0,\ t<0$. Add the two strict inequalities
for product 1 on the two copies, then those for product 2.
We obtain (8) for $s=(u+v)/2$. By the positive linear combination
at the vertex,
$$
 \|z\|^2\ge 2(t^2+k^2s^2)>2(t_*^2+k^2s_*^2).
$$
This proves the lower bound, as well as uniqueness up to inversion
for sequences converging to a limiting displacement at this radius.

## Finite checks

[one.py](one.py) checks every entry and both extra requirements
using the same endpoint enclosures as [before](radius.md#verification-of-the-bounds).
See [the output](one.json). For (7) the second variable for
subdivision is $k^2 v$, padded here to $[-.00371,.00371]$.
On each rectangle a product covers from the maximum of its lower
endpoint over the rectangle to the minimum of its upper endpoint.
This uses inward hulls. The extra interval also uses these hulls.
Membership there and failure to meet the true hulls still force
the two strict inequalities for the true endpoints.

The filtering in `tests` saves repeated work. It maintains a
finite increasing list of closed intervals still to be covered.
First remove the preceding common intervals of contact and take
closures of any positive length remainders. Isolated remainders
cannot be missed. The removed union is finite and closed, so its
complement in each nondegenerate test interval is relatively open.
The loop keeps the current covering interval if it runs beyond
one test interval into the next. Then a product need only be kept
for the children if its **widest** range from the minimum lower
endpoint to the maximum upper endpoint meets a remaining interval.
The same rules apply to the extra interval. Subdivision splits a
coordinate and requires both closed halves. Counting all the tests
and all their descendants gives 908 rectangles for cp35 and 982
for nine. All operations use integer or rational bounds.

## An actual displacement closer in

Set
$$
      t=-.00691053433,\qquad u=v=.07656077535 .
$$
The [ordered sweep](miss.py) uses the **outer** hulls at
continuant 780. The contact form
$$
                    x-y+(x+y)t+u+k^2u xy
$$
increases in $x$ and decreases in $y$. With the rows in increasing
order of $x$, maintain the count of $y$ intervals for which the
minimum is positive. This count cannot decrease. The least positive
minimum occurs at the last of these intervals and the largest
remaining maximum at the next interval. The code first uses
$\lfloor u(3-2(\lfloor S\sqrt2\rfloor+1)/S)^2 S\rfloor/S$
for $k^2u$. The error in the form from this substitution is less
than $2/S$. After the error allowance every test has absolute
margin $>3\cdot10^{-10}$. The [counts](miss.json) certify both
copies, since $u=v$. The norm is less than $.02099064$.

Thus for the true infinite sets in both languages the interval
above for $R_\circ$ is already too high. The sign of $R_\alpha$
is open.
