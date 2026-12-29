# Two signs with bounded denominator cost

Use the [transpose fold](../2026-12-29-transpose/fold.md) and
its notation. The change here is to use two **nonsingular**
quadratic forms. The [finite checks](joins.py) supply the inputs
for every reduced rational $q$ of denominator at most 300 in
$[4.1,4.52]$. We use $q=4+p/n$ in lowest terms.

## Exact pairs

Take [the 11,508 source rows](../2026-12-28-language/dual.py)
with [21 replacements](changes.txt). These are separate choices
for this proof. We do not change the source witnesses. A row
lists a guard type, stems $u,v$, and two return pairs $a/b,c/d$.
Call the first column the primary one. The two primary labels
$a,c$ have different first digits. Use
$$
 C=\begin{pmatrix}-n&n+p\\0&n\end{pmatrix},\quad
 M=[u]^{-1} C [v].
$$
Here $[w]$ denotes the matrix of $F_w$ in reading order.
The check gives $[a]M=M[b]$, $[c]M=M[d]$ and
$$
               (c_a+d_a)(c_c+d_c)<2^{50}
$$
using bottom rows. Thus every infinite succession of the paired
words after the stems, with one common code, gives the exact
sum $q-3$. For a repeating code this follows from the intertwining
of the product matrices, using squares for positivity. Dominant
eigenlines correspond since the matrices are conjugate, and
$M$ has nonzero determinant. Approximate any other code by
periodic repetitions of increasing prefixes. The dimension
$\delta_q$ of this primary code set satisfies
$$
                         \delta_q>1/50.                         \tag{1}
$$
Indeed the minimum derivative bounds to the power $1/50$
sum to more than one by the arithmetic-geometric mean inequality.
The pressure argument uses separation of the first digits and
bounded distortion. Prepending a fixed word or a fixed number
of returns leaves the dimension unchanged.

The program first fixes a common initial code of copies of the
first return so both extended stems have at least 31 digits.
Possibly exchange the two arms, then write $A_0,B_0$ for the
extended and oriented stems. The first two digits of $B_0$ never
require a 4 in $Z_0=\bar B_0$, the complement giving $1-F_{B_0}$.
Write $X_i,Y_i$ for the corresponding labels in oriented order,
$i=0,1$. Use the residual
$$
 H=[Z_0]^{-1}\begin{pmatrix}n&-p\\0&n\end{pmatrix}[A_0].
$$
Since $H[X_i]=[Y_i]H$, the same formula holds for $A,B$ obtained
by any common continuation and $Z=\bar B$. Paired labels have
the same length parity since their determinants agree.

## Two choices at the far end

Append to the stems a common code with an even total number
of **digits** in the primary column. This leaves $\det[Z]$
fixed. Include in this code a last fixed positive even number
of copies of the first return. For $(i,j)=(0,1)$ or $(1,0)$ take
$$
           U=X_i^4 e_i\, 2^{24}\,(Y_j^4 f_j)^* ,
$$
where star means reversal, and $e_i,f_j$ are exits of at most
two digits checked below. As in the fold, the ordinary and
marked blocks and the skew are
$$
      P=A U Z^*,\qquad T=A U B^*,\qquad
      V=H[U],\qquad k=\det[Z] (V_{12}-V_{21}).
$$
With $D=d_P$, the value $r=4+([P]_{12}-[P]_{21})/D$ satisfies
$$
 nD=(c_B,d_B)V(c_B,d_B)^{\mathsf T},\quad
 r=q+\frac{k}{nD},\quad
                  D/|k|\le\operatorname{den}(r)\le D.           \tag{2}
$$
The last inequality follows since any cancellation divides $k$.
The checker tests both signs directly and $|k|>2n$. Thus
$k^2-4\det V>0$, even when $\det V=n^2$. The two joins,
separators and determinant signs are independent of the
length of the common code subject to the above conditions.

## Height and exit checks

Use $J=[5/19,19/24]$ for ternary tails. This is invariant,
with separated digit images. We record the details because
a formal rational displacement does not ensure membership of
the spectra.

* The two ordinary languages forbid respectively
  `131,2132,2312,2313,3132` or just `131`, with radii 2 and 1.
  Tags F,Y use the first and S,X the second. Any allowed window
  of the indicated radius centered on a 3 gives an upper bound
  $139957/34155$ or $4369/1032$ respectively, for all exterior
  tails in $J$. Both lists are closed under reversal. These
  bounds are below $q-1/1000$ for the rows using them.
  Digits 1 and 2 always give heights below 4.
* The [stem and continuation tests](../2026-12-28-language/dual.py)
  are rerun on every chosen row. Inside the original stems
  in $u^* 3 v$ use the same window test when it applies,
  and otherwise extend both arms independently to all possible
  first four **new** digits, using outward interval bounds.
  Every rival height is below $q-1/1000$ there. Old bans are
  allowed within the stems. No ban may end after a stem, using
  all continuations of the two returns on its side. For this
  test track the last $l-1$ digits, with $l$ the maximum ban
  length. Every 3 beyond the stem is therefore safe by the
  window test, because its window uses at most two stem digits,
  fewer than the shortest ban. For the portion $X_i^4 e_i$,
  the four repeats determine these last $l-1$ digits even
  with the shortest return. Test that no ban ends at the exit
  or during the following run of 2s. Use the same test on the
  other side of $U$ in the reverse reading. No centered window
  at a 3 sees through the 24 twos. Thus every relevant window
  after the stems remains safe through the far join.
* At an ordinary seam $Z^*s A$, the checker chooses **at least
  two** digits $s$, including 2. Bound the height at $s$ if
  necessary using $Z_0,A_0$ and $J$. Test the first 15 sites
  of $Z_0$ and $A_0$ separately, using $s$ before each of
  these words and arbitrary exterior tails, with the cut
  $q-1/10000$. All further sites on either part agree with
  a site of the marked construction through at least 13
  digits toward the changed seam, accounting for the two
  digits in the complement. The change costs at most
  $2^{-12}$ in the inward tail and the old bound has slack
  exceeding $1/10000+2^{-12}$. Here the comparison at an
  ordinary seam uses the **same** exterior toward the far join.
  Equivalently, for a site inside a first half ending at the
  24 twos, compare to the half beginning at the marked seam,
  keeping its return code, exit and all digits beyond that
  half fixed. The single-arm bounds at a marked seam allow
  any such exterior. All windows are checked looking from
  one end of the block or the other. At the two outside ends
  one may use constant 2s, since the required single-arm
  estimates use only the preceding 2 with any earlier tail.
* The central height is within $2\cdot2^{-30}<10^{-8}$ of
  $q$, by agreeing through the two common extended stems with
  an exact code pair. Consequently all noncentral heights
  are below the central one by more than $1/20000$.

Use just one block $P$ and its two or more separators for each
$r$. The [substitution](../2026-12-29-transpose/fold.md#using-a-common-difference)
and the [finite exit argument](../2026-12-29-transpose/guards.md#passing-to-the-spectra)
apply without change. The outside cuts can be taken immediately
before the leftmost ordinary $P$ and after the rightmost $P$.
They give
$$
      r+K-K\subset S\cap L_3\cap M_3,\qquad
      \dim_H K\ge\frac{\log2}{2\log(4D)} .                        \tag{3}
$$
The two equal codes give strict marked pairs at $r$ of at
least this dimension. In particular this also gives nonsofic
sublevels at these new rationals by the
[splicing argument](../2026-12-28-traces/proof.md).
