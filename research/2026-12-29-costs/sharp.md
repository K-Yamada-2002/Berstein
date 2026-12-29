# The shortest order of return, point by point

Use the two settings of [the counting bound](budget.md).
Let $u=R^b$ for a sufficiently small **fixed** $b>0$ and
$s\asymp R u$. Here $G$ is any matrix of the given determinant
with $G=C+O(R)$. It need not belong to a fixed one-parameter
family. Then the number of returns (1) of the
[cut lemma](cut.md) is at most
$$
                             O(R^{-\delta}u^2).                 \tag{9}
$$
We count pairs of digit words, even if no exact contact for
$G$ is known. All fixed comparability constants and any fixed
finite rational target set are allowed. The exponent is sharp
in both settings below.

## A scalar condition at scale R

By (2)–(4), the prefixes $P,Q$ have scales comparable to $R$,
the suffixes $L,M$ to $u$. A given $P$ allows only $O(1)$
choices of $Q$ since $x_Q=C(x_P)+O(R)$, by (1) and the prefix
bounds. For each choice there are only boundedly many suffixes
by the cut lemma. Also
$$
                         Z=Q^{-1} C P
$$
is in a fixed finite set, since $Q^{-1}G P$ is bounded,
$\lVert Q^{-1}(G-C)P\rVert=O(1)$ and $Z$ has bounded
denominator. All determinants are of absolute value one.

Put
$$
 \psi(z)=(1,-C(z))\frac{G-C}{R}\binom z1,\qquad
 \Phi(r)=\frac{\det Q}{\det Z}
       (r,1)\operatorname{adj}(D) Z\binom1{-r}.
$$
Here $C(z)=\sigma z+c$. The first polynomial has uniformly
bounded coefficients and the other is from a finite list.
Expanding both prefix matrices as in (4) gives
$$
 Q^{-1}(G-C)P=(\det Q)d_Qd_P R\,
       \psi(x_P)\binom1{-r_Q}(r_P,1)+O(R).
$$
In fact replacing $x_Q$ by $C(x_P)$ in the expansion costs
$O(R)$. From $(c_Q,d_Q) Z=(c_P,d_P)$ we have
$d_Q(1,-r_Q)^{\mathsf T}=d_P Z(1,-r_P)^{\mathsf T}/\det Z$.
As $\det(Q^{-1}G P)=\det Z$, this proves
$$
 \det E=\det(Z-D)-R\,d_P^2\,\psi(x_P)\Phi(r_P)+O(R).            \tag{10}
$$

For every valid cut at small $R$, $a=\det(Z-D)$ is nonzero.
Indeed subtract the rank-one expansion above from (4).
The magnitude of the determinant of the difference of the
two leading terms is
$$
          |\lambda|d_Pd_Q R\,|\psi(x_P)|
                      (1+x_M r_Q)(1+x_L r_P).
$$
If $a=0$ along a sequence this would imply
$\psi(x_P)=O(u+R)$. Thus $E$ would approach the finite list
of rational matrices $Z-D$, excluded by the irrational-limit
argument for $x_M$ in the cut lemma. Consequently $|a|$ is
bounded below. The same is true of $|\psi(x_P)|$ and
$|\Phi(r_P)|$ by (10).

Write $w=u^2$. Since $b<1/2$ and $|\det E|\ll u^2$, we have
obtained the relative window
$$
            \ell_P= R\,|\psi(x_P)\Phi(r_P)/a|\,(1+O(w)).       \tag{11}
$$
No identity of translated words was imposed.

## Renewal bound

We spell out the inputs for counting (11). The prefixes $P$
come from a finite primitive graph of dimension $\delta$, allowing
bounded initial and terminal exceptions. In the diagonal case
this is the given graph. In the marked case apply
[proximity and deterministic reading](../2026-12-29-tangencies/pasts.md#reading-one-stream)
to either arm of an exact witness at $q$ within $O(R)$ of
the given mark. Reversal exchanges the arms. By separation at the
first unequal digit, disagreement before the end of $P$ can
only change a bounded number of terminal digits. After the
bounded entrance the matching part is readable from some
vertex of the deterministic graph, as in the
[earlier scalar argument](../2026-12-29-efficiency/windows.md#stopping-at-both-ends).

Split $P=I V W$, with a bounded initial segment $I$ absorbing
any entrance, and $W$ the shortest suffix of scale at most $w$.
Thus $\ell_W\asymp w$ and $\ell_V\asymp R/w$. The suffix includes
the bounded terminal exception. There are $O(w^{-\delta})$
possible $W$, by the cylinder bounds on its readable part.
For $z=F_W(0)$ the first digit is readable directly after $V$,
and $z$ is in its outgoing interval on $J$ since the remaining
finite tail has length tending to infinity. We have
$r_P=r_W+O(w)$ and
$$
 x_P=F_I(F_V z),\qquad
 \ell_P=|F_I'(F_V z)|\,|F_V'(z)|\,\ell_W.
$$
Equation (11) requires $-\log |F'_V(z)|-\log(w/R)$ within
$O(w)$ of
$$
                 \log\frac{|a|\,(\ell_W/w)\, |F'_I(y)|}
                              {|\psi(F_I y)\Phi(r_W)|},
                      \qquad y=F_V z.
$$
We can smoothly truncate away from zero inside the denominator
by its uniform lower bound on the contributing words. The resulting
function and its first derivative are uniformly bounded.

Apply [renewal estimate (2)](../2026-12-29-diagonal/operator.md#the-two-argument-operator)
with the two arguments equal to $z$. Use a nonnegative smooth
majorant of this window, with one spatial derivative and up to
$N$ time derivatives costing at most $O(w^{-N-1})$. The
weighted count is bounded by
$$
                 C\left(w+(R/w)^{\eta'} w^{-N-1}\right)=O(w)
$$
for $2b(N+2)<(1-2b)\eta'$. Each term on the required window
has weight comparable to $(R/w)^\delta$. Multiplying by the
number of suffixes proves (9).

## Matching lower bounds

In the diagonal case impose the hypotheses of the
[transposed return](../2026-12-29-returns/returns.md#return-in-projective-coordinates).
Those include the nine-word background below 4.1.
For every $G$ with $\lVert G-I\rVert\asymp R$ that construction
gives $\gg R^{-\delta}u^2$ pairs for small fixed $b$,
with $F=I$ and suitable fixed constants. The two initial
words differ. The chosen lift near $I$ is positive in sign by
$G A=B H$ and positivity of the matrices $A,B$ on positive
columns. Thus (9) is sharp for each transformation, without averaging.

In the marked case take either $G=C+\tau N$ with $\tau=R$ or
with $\tau=-R$, and $C_3=2$. We prove the matching lower bound
with a **single finite list** of targets independent of $R$ and
the sign. The witnesses for the guard condition can be chosen
with all competing heights uniformly below $q$. We describe the
cut carefully because it changes the scale of the initial words.

Take the [Farey neighbor construction](../2026-12-29-heights/windows.md#farey-neighbors-at-41-and-43)
with exponent $2b$. Use the unlocalized count and take $b$
sufficiently small for that argument too. It gives
$\gg R^{-\delta} u^2$ distinct primary words $B_0$ before
accounting for multiplicity of heights. With the notation
$A_0,B_0$ for the completed outward pair, put
$Z_0=\bar B_0$ so that $F_{Z_0}=1-F_{B_0}$. The first digits
allow this complement with ternary digits. The scales of
$A_0,B_0$ are both comparable to $R$. With
$P_0=A_0 Z_0^*$ and a common allowed separator $e$, the
resulting mark has height $r$, where
$$
 |r-(q+\tau)|\le R u^2,\qquad |r-q|=1/(10 d_{P_0}).
$$
The full initial words can be taken to be
$A'=P_0 e,\ B'=B_0 A_0^*e$. Indeed by the
[translation identity](../2026-12-29-transpose/fold.md#blocks),
with $T_z$ denoting translation by $z$,
$$
             (B')^{-1}(C+(r-q)N)A'=T_{-(r-4)} .
$$
To see the orientation, compose the identity
$T_{-(r-4)} P_0[e]=[P_0^*e] T_{-(r-4)}$
on the left with $z\mapsto1-z$. The lifts agree since the
bottom rows of the two sides of the continued-fraction identity
have the same positive first entry. The
[original guard checks](../2026-12-29-transpose/guards.md#returning-from-all-marks-at-41-and-43)
apply to the entire extended mark. Both full initial scales
are comparable to $R^2$.

Take suffixes $L,M$ of $A',B'$ of scales comparable to $R/u$,
leaving prefixes $A,B$ of scales comparable to $R u$. The
initial words include all of $A_0,B_0$ for small $R$ since
$u\to0$. The fractional identity at $r$ gives
$$
 B^{-1}G A=M T_{-(r-4)} L^{-1}+O(R u^2/(R u))
           =M T_{-(q-4)} L^{-1}+O(u).
$$
Here replacing $r$ by $q$ in the middle costs $O(R/(R/u))$.
The left side is bounded since the actual mark gives fractions
matching $G$ within $R u^2$, both prefix scales are comparable
to $R u$, and the cross determinants are bounded as in the
cut lemma. Thus $F=M T_{-(q-4)} L^{-1}$ is from a fixed finite
list, having bounded entries and denominator dividing 10.
We have $C A\ne B F$ since
$\lVert B^{-1}(G-C)A\rVert=R\,d_A d_B\asymp1/u$
whereas $\lVert B^{-1}G A-F\rVert=O(u)$.

For each truncated $B$ there are only boundedly many prefixes
$B_0$ of the original scale $R$. The lower bound on the number
of pairs follows. The witness at the nearby $r$ is used for
the cap condition. Its central height need not be $q+\tau$.
Nor does this produce a way to iterate these choices with
nonincreasing error since $u=R^b$ is much **larger** than $R$ here.
