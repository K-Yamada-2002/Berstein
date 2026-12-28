# Two separated observations

Here is a further consequence of the arbitrary-length estimates
for distinguished blocks. For two disjoint finite strings of
coordinates separated by $g$ intervening digits, the joint law
under $\omega_t$ differs from the product of its two marginals
in total variation by
$$
                            O(e^{-cg}).                         \tag{24}
$$
The constant is independent of both string lengths. In
particular the equilibrium probabilities are exponentially
absolutely regular (the usual $\beta$-mixing estimate).

Work at zero perturbation, with $b$ fixed as in
[the open-word proof](open.md). Take two distinguished blocks
of any lengths $\ge b$ in a circle, with $k$ ordinary blocks on
one arc between them and $l$ on the other. Keep their two values
$U,V$ unintegrated, using their product block measure. We
claim that the density of this projection of the periodic
sum differs in $L^1$ by $O(e^{-c\min(k,l)})$ from the product
of the limiting densities of the two blocks separately.

Indeed use [(12)](cuts.md#4-a-circle-of-blocks). Write
$J_{ij}(U)$ for the kernel from [the single distinguished block](cycles.md#2-a-distinguished-block)
with $U$ left unintegrated and no test, so that $J_{ij}(F)$
is its integral against $F(U)$. Its trace norm integrated in
$U$ is $O_b(e^{-cb(i+j)})$, by the same estimate from (9),
taking absolute values before integration. Use analogous
notation for $V$.

If the two distinguished segments are distinct with nonempty
remainders in both arcs the density is given, up to the stated
errors, by the sum of
$$
  \operatorname{tr}\big(J_{ij}(U)R_{k-j-p}
                         J_{pq}(V)R_{l-q-i}\big)
  \qquad(j+p<k,\ q+i<l).
$$
By (14) replace both $R$ terms by $Q$. The total $L^1$ cost
is $O(e^{-c'\min(k,l)})$ by the geometric bounds. Extend both
index sums to infinity at the same cost. Since $Q$ has rank
one, $\operatorname{tr}(JQJ'Q)=
\operatorname{tr}(JQ)\operatorname{tr}(J'Q)$. The result is
the product of the two single-block limits (19), which give
the marginals of $\omega_t$ by their definitions.

Here are details for the omitted terms. They must be bounded
uniformly even when the longer arc tends to infinity.

* Two distinct but adjacent distinguished segments have
  $j+p=k$ or $q+i=l$ (possibly both). Use just one bounded
  direct link for a zero remainder, and otherwise integrate
  the remaining chain via $R_m$ between the two bounded links.
  The latter expression is bounded pointwise in the neighboring
  variables because $\|R_m\|$ is uniformly bounded and both
  link sections have bounded $L^2$ norms. Thus integrating the
  absolute values of the two distinguished $D$ factors costs
  at most $C e^{-c b(i+j+p+q)}$. Sum over the indicated indices.
* A single segment containing both distinguished blocks covers
  a complete arc of $k$ or $l$ ordinary blocks. If it covers
  the first one and takes $i,j$ more blocks at its ends in
  the other arc, bound the remaining chain or closing link
  as above and integrate the absolute value of this one
  $D$ factor. The cost is $O(e^{-cb(k+i+j)})$ by (9).
  Sum over $i,j\ge0$ and also use the other choice of arc.

This proves the claim. Pad either specified string into its
block by digits on the outside as needed, and absorb at most
$b-1$ digits of the gap into a block to make the shorter
prescribed gap a multiple of $b$. Send the exterior arc to
infinity and use convergence on every fixed finite marginal.
Project away any padding to obtain (24), with bounded $g$
absorbed into the constant. Taking increasing finite strings
gives the same bound for the two half-lines, since the cylinder
algebras approximate measurable sets in the sum of the joint
and product measures.
