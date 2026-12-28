# Comparing the distribution of a maximum and one site

Use [the notation in the statement](README.md), $s=d(b)$ and
$D=11/20$. Define two finite measures by summing over words
$W$ of length $n$, each counted with its specified origin:
$$
 \begin{aligned}
  \rho_{b,n}
     &=\sum_{H(W)\le b}e^{-s\lambda(W)}\delta_{h_0(\bar W)},\\
  P_n^*&=\frac1n\sum_{A<H(W)\le A+1}
               e^{-d(H(W))\lambda(W)}\delta_{H(W)} .
 \end{aligned}
$$
Here $H$ is the maximum in the periodic extension, and
$\lambda$ the negative log derivative over one period.
By [(23) of the normalization proof](../2026-12-28-periods/limits.md#3-a-measure-of-changes-in-the-maximum),
$$
         \sup_{J\ {\rm interval}}
            |P_n^*(J)-(B\nu)(J)|\le C e^{-cn}.                 \tag{4}
$$
The bound passes from half-open to arbitrary intervals by
limits, since $\nu$ has no atoms. We prove that if $w$ is
small, $n\ge C_0\log(e/w)$ with $C_0$ sufficiently large and
$n w^D\le1$, then
$$
          \|P_n^*|_I-\rho_{b,n}|_I\|_{\rm TV}
                      \le C n w^{2s}.                         \tag{5}
$$

## 1. Uniformly for every second position

Each rotation of the period has weight at most its
$\ell_W^s$. Any bounded number of consecutive disjoint
fragments in cyclic order covering the period can be
summed with independent weights $\ell_v^s$ over the
minimum-test words $\mathcal V(b)$. This is an upper bound
by submultiplicativity and the actual extension. Each length
sum is bounded by (1) of the
[word estimates](../2026-12-28-absolutely/words.md). Their
interval estimate (2) gives a cost $O(w^s)$ if the fractional
value of one outward fragment of length at least
$1+\log_2(1/w)$ must lie within $O(w)$ of a number determined
by the other fragments. One can replace an infinite tail by
the value with terminal argument 0 at this precision.
In particular $\rho_{b,n}(I)\ll w^s$ by considering one arm.

Fix any second site $j\ne0$ modulo $n$. Put the shorter
arc between the sites inside, rotating and reversing or
interchanging their names as necessary. Keep fixed the two
site digits $i,k$ and the whole intervening word $V$.
Both digits are at least 3 if both heights belong to $I$,
since $a\ge4$. Let $x,z$ denote the two outward arms going
into the longer arc. The two heights are exactly
$$
        i+x+F_{Vk}(z),\qquad k+z+F_{V^{\rm rev}i}(x).
$$
The two displayed cross terms are Lipschitz with constants
at most $1/9$ on $[0,1]$, since the continuant of either word
is at least 3. This includes $V$ empty. If two pairs of
arguments put both heights in $I$, the max distance between
them is at most $w$ plus $1/9$ of that same distance. Thus
each coordinate lies in an interval of length at most $9w/8$
determined by the fixed digits and $V$.

The longer arc has at least $n/2-1$ intervening digits.
Truncate its two outward arms to $\lfloor n/5\rfloor$ digits
each. These fragments are disjoint and long enough for
the interval estimate. Their target intervals need only
a fixed enlargement for truncation. Use the estimate on
both, then sum the middle remainder and $V$ by the length
bounds. This proves
$$
    \sum_{\substack{H(W)\le b\\h_0,h_j\in I}}
          e^{-s\lambda(W)}\ll w^{2s}                           \tag{6}
$$
uniformly, with no collision or primitivity assumption on
the cyclic word.

## 2. Rotation and the exponent

First use the exponent $s$ also for $P_n^*|_I$. By rotation,
for words with exactly one site in $I$ and $H(W)\le b$ the
measures now coincide. Indeed the factor $1/n$ counts the
uniform average over the $n$ positions of the indicator of
that unique site, and its height is the maximum. For words
with at least two sites in $I$ the total mass of the site
measure is $O(nw^{2s})$ by (6). The corresponding maximum
mass is no greater, by the same rotation average.

For $H(W)\in I$, $0\le s-d(H(W))\le d(b)-d(a)\ll w^s$
by (4) of [the word estimates](../2026-12-28-absolutely/words.md).
Also $\lambda(W)\le2n\log(A+1)$, so restoring the original
exponent costs a relative $O(n w^s)$ under the hypotheses
on $n,w$. The whole constant-exponent maximum mass on $I$
is at most $\rho_{b,n}(I)\ll w^s$. This proves (5).
