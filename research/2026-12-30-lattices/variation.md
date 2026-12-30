# A strictly better increment bound off the integers

Use the sublevel dimension $d$, word weights and alphabet from
[the pressure argument](weights.md). For every integer $A\ge4$
there is an $\eta_A>0$ such that
$$
 \boxed{\quad d(u)-d(u-h)\ \ll_A\
       h^{d(u)}\left(\frac{h}{\|u\|_{\mathbb Z}+h}\right)^{\eta_A},
             \qquad A\le u-h<u\le A+1 .\quad}                  \tag{17}
$$
This holds also on $[3.9,5]$ for $A=4$. Conversely at **each**
integer $k\ge4$ one has
$$
           d(k+h)-d(k)\asymp_k h^{d(k)}
                       \asymp_k d(k)-d(k-h)
                         \qquad(h\downarrow0).                 \tag{18}
$$
In particular the one-arm exponent $d(u)$ is locally sharp
exactly at the integers for $u\ge4$. More precisely take the
supremum of $p$ for which $|d(u+v)-d(u)|=O_u(|v|^p)$ as $v\to0$.
At each noninteger that supremum exceeds $d(u)$ by at least
$\eta_{\lfloor u\rfloor}$, even though the implicit constant
can depend on the distance to the integers. At an integer it
equals $d(u)$. This describes regularity of the **one-sided**
sublevel dimension. It gives no lower variation at a noninteger.

## Proof of (17)

It suffices to take $h$ small. Put $M=\lceil\log_2(4/h)\rceil$,
$s=d(u)$ and
$$
 \mu=\sum_{U\in\mathcal V_M(u)}\ell_U^s\,\delta_{F_U(0)} .
$$
By [the word estimate (4)](../2026-12-28-absolutely/words.md#4-cost-of-increasing-the-parameter),
$$
 d(u)-d(u-h)\ll_A
    \sum_{j=3}^A (\mu*\mu)[u-j-2h,u-j+2h].
$$
For $A=4$ the same proof down to 3.9 uses exactly the bounds in
[the word argument](weights.md), and heights at digits 1 and 2
are below 3.9. The mass of $\mu$ in any interval of length $4h$
is $O_A(h^s)$ by the same first-stop proof as for (5), summing
the remaining fixed-length weights by the upper word estimate.

For the first word in any contributing pair, append all 2s to
both words. This changes their sum by at most $2^{2-M}\le h$.
Consequently the first word has a continuation $x\in F_U(E_A)$
with $d(u-j-x,E_A)\le3h$. Its total possible weight, summed
over such words, is $O_A((h/(\|u\|_{\mathbb Z}+h))^{\eta_A})$
by [the second bound of (14)](cover.md#a-uniform-estimate-down-to-the-exceptional-integer).
Multiply by the interval bound on the other arm. For the
two-sided assertion at a noninteger use (17) at $u$ and
$u+h$ for the two directions and monotonicity of $d$.

## A supply of safe words at any small scale

We give a detail used to obtain a constant-factor estimate
in (18). Work on the alphabet $1,\ldots,k$ at a ceiling
$a\in[k-1/10,k]$, using the preceding word estimates with
$A=k$ for $a=k$. For $a<k$, $k\ge5$, we can instead use
the alphabet $1,\ldots,k-1$ and the estimates for $A=k-1$.
For $k=4$ use the extension in [the word argument](weights.md)
throughout. For each sufficiently small $h$ there is a prefix-free
family $\mathcal F$ of safe words for $a$, with
$$
           c_k h\le\ell_B\le h,\qquad
                   \#\mathcal F\gg_k h^{-d(a)}.                 \tag{19}
$$

Indeed give the safe length-$N$ words probabilities proportional
to their weights at $d(a)$, and take a subsequential limit as
before. Denote this law by $\omega$. Its cylinder upper bound
is $C\ell_P^{d(a)}$ by the two total weight bounds. If both $P1$
and $Pj$, $j\ge3$, have positive $\omega$-mass, then $P2$ is
safe. For any site of $P$ and any left exterior compare its
right fraction with safe long-word extensions having the two
different next digits. The continuation starting with 2 lies
between them. Safety at the new digit is automatic.

At first stop $\ell_P\le h$, the sum of $\ell_P^{d(a)}$ is
bounded by the comparable-scale bound. A total mass at most
$C e^{-c m}$ can avoid such a split over the next $m$ candidate
prefixes starting at the stop. This follows by summing the
no-split bound on the support tree of $\omega$ after each
stop and using the cylinder upper bound. Choose a fixed $m$
so less than half the mass can avoid a split. There are at least
$c h^{-d(a)}$ distinct stops with such an extension, by the same
upper bound. For each choose one splitting extension and append
2. The extra length is bounded, and the resulting words are safe
and prefix-free. This proves (19). The same proof works uniformly
at **any** $a\in[A,A+1]$ using the alphabet of size $A$ and constants
depending only on $A$. No proximity to an integer was used here.

## One marked position in a long word

For the increment below $k$ set $a=k-h,\ b=k$, and for the
increment above $k$ set $a=k,\ b=k+h$. Use the same alphabet for both
ceilings in each comparison, as specified above at $a$.
At $b=k$ the smaller alphabet suffices for the sublevel since
a digit $k$ would have height strictly greater than $k$. In
the case $k=4$ the alphabet of size four works on both sides.
Put $s_a=d(a)$, $s_b=d(b)$, $\Delta=s_b-s_a$.
The upper bound in (17) without the gain gives
$\Delta\ll_k h^{11/20}$.

Choose a central digit $k-1$. On the two arms, reading away
from this digit, specify
$$
                        2\,B\,i,\qquad 1\,1\,B\,j,
                       \qquad B\in\mathcal F .
$$
Here $\{i,j\}=\{1,2\}$. If $z,z'$ are the fractions starting
at the two copies of $B$, the central excess over $k$ is
$$
               F_2(z)+F_{11}(z')-1
                     =\frac{z'-z}{(2+z)(2+z')}.
$$
The sign is forced by the order of $i,j$ and the parity of
$|B|$. Choose it negative when $b=k$ and positive when $a=k$.
The absolute value is positive and at most $h/4$ for all
exteriors. Thus the central height is in $(a,b]$. Every other
site of the specified block has height at most $a$ regardless
of exterior digits, by safety of $B$ and its reversal and the
bounds for 1 and 2.

In a length-$N$ word place the mark at any site of the middle
third, and fill the two remaining lengths with arbitrary
words safe at $a$. Take $N\ge C_k\log(1/h)$ large enough that
both remaining lengths have the lower weight bound. This is
possible since $|B|=O_k(\log(1/h))$. All constructed words
belong to $\mathcal W_N(b)$, by padding outside with 2s.
Different positions are disjoint as only the marked site
can exceed $a$, and for a fixed position the prefix-free choice
of $B$ is unique given the word.

Sum their weights at $s_b$. Each filler of length $m$ has total
available weight at least $c(k+1)^{-2m\Delta}$ by comparison
with the lower bound at $s_a$. The fixed number of joins
costs a constant by the product inequality and reversal
preserves the weight. Using (19) gives
$$
         C\ \ge\sum_{U\in\mathcal W_N(b)} \ell_U^{s_b}
             \ge c\,N h^{2s_b-s_a}(k+1)^{-2N\Delta}.            \tag{20}
$$
For $\Delta=0$ this is impossible as $N\to\infty$. Otherwise
take $N=\lceil1/\Delta\rceil$, allowed for small $h$ by the upper
bound on $\Delta$. This proves $\Delta\gg h^{2s_b-s_a}$.
Since $\Delta|\log h|=o(1)$, the power is comparable to
$h^{d(k)}$, as is $h^{s_b}$. This proves (18).

## Sharpness on the marked fibers

At $k$ we can set $z=z'$ instead. For any small $\epsilon>0$
take a fixed large length $m$ and concatenate independently
all length-$m$ words safe at $k-\epsilon$ for the common
infinite tail. The same construction with $2$ and $11$
on the two arms gives a strict central maximum $k$, with a
uniform gap to every other site. The tail set has dimension
at least $d(k-\epsilon)-\gamma$ for any $\gamma>0$ and
sufficiently large $m$. Indeed at that exponent the block
weight sum exceeds $4^{d(k-\epsilon)-\gamma}$ by the lower
bound at $d(k-\epsilon)$ and $\ell_B\le2^{1-m}$. The product
estimate and independent probabilities proportional to the
block weights give the cylinder mass bound at the smaller exponent,
with a bounded loss for an unfinished block. First stopping
gives the interval mass bound. The fixed prefix maps are
bi-Lipschitz. Letting $\gamma,\epsilon$ go to zero and using
continuity proves that even the strictly marked fiber has
Hausdorff dimension $d(k)$. The full fiber has upper box
dimension at most $d(k)$ by the one-arm bound and the finitely
many central digits. Compare [the noninteger bound (16)](cover.md#marked-heights).
