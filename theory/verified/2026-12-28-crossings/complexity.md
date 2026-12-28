# Counting marked words

Use the [gap assumptions, range and family $Y$](README.md).
A marked window may be defined using the minimum over all ternary
completions. The marker condition is increasing under enlargement
of the window and invariant under reversal. For every $\theta$
with $\max(c,a)<\theta<b$, there is a single radius $r$ such that
each position of height $\ge\theta$ has a marked radius-$r$ window,
by uniform continuity on the ternary shift.

## The count

Let $W$ have length $n$ and contain a marked window. Consider
any subcollection of two-sided extensions $dWe$ occurring in $Y$.
By the [order inequality](README.md#proof-of-the-order) the pairs
$(d,e)$ satisfy
$$
         (-1)^n(d-d')(e-e')\ge0.
$$
Both first-digit comparisons of fractional values reverse order.
Thus, after ordering the left digits increasingly and the right
digits increasingly for even $n$, decreasingly for odd $n$, the
pairs form a chain in the product order. With $l$ left and $r$
right choices there are at most $l+r-1$ distinct pairs. Equivalently
the sum over all left digits of the excess of the number of possible
right digits over one is at most $r-1$. This remains true with
arbitrary deletions of pairs, ignoring empty rows.

Let $\mathcal B_n$ be the length-$n$ words occurring in $Y$ in which
every length-$N$ subword contains a marked window. Write $R(v)$
for the number of right extensions of $v$ **in the full language
of $Y$** minus one. For $n\ge N$,
$$
 \sum_{v\in\mathcal B_{n+1}}R(v)
 \le\sum_{w\in\mathcal B_n}\sum_{d:\,dw\text{ occurs}}R(dw)
 \le\sum_{w\in\mathcal B_n}R(w).
$$
The first inequality uses nonnegative excesses and deletion of
the first digit. Hence
$$
 |\mathcal B_n|\le |\mathcal B_N|+(n-N)\sum_{w\in\mathcal B_N}R(w)
       \le 3^N(1+2(n-N)).
$$
Indeed deleting the last digit bounds the increase in cardinality
by the previous total excess. The finite stretches need not continue
satisfying the distance condition.

For any bilateral shift-invariant family contained in $Y$ where
all length-$N$ subwords are marked, use its own language throughout.
Its first complexity difference $p(n+1)-p(n)$ equals the total
excess. This nonnegative integer is nonincreasing for $n\ge N$
and eventually constant. In a minimal subshift of maximum $b$
every orbit visits some fixed marked window with bounded gaps.
For instance take an open cylinder around a point with $h_0=b$,
then take a finite subcover by its translates. Thus each point
has limsup $b$ in both directions, and the result applies unless
this is the omitted periodic orbit. For that orbit the eventual
complexity is just its period.


