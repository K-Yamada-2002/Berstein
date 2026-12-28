# Inserting many different peaks at a prescribed scale

For the rational levels of the uniform approximation theorem,
$$
 \min\{d(r+h)-d(r),d(r)-d(r-h)\}
                  \gg h^{2d(r)-1/201}\quad (h\downarrow0).
$$
This uses the [finite word pressure bounds](../2026-12-28-absolutely/words.md)
for the full alphabet $1,2,3,4$. We give the argument for a fixed
construction of [Section 2](proof.md#2-the-exact-difference).
Only finitely many $r$ in the indicated proximity range have the
stated denominator bound, so the implicit constant and smallness
threshold may also be taken common after choosing one construction
per such $r$. For density with unbounded denominators, replace
$1/201$ by any positive exponent strictly smaller than
$\log 2/\log((5Q(P))^2)$ for the chosen construction.

## A supply of finite words

Keep two distinct separators. Write $\Phi_u$ and $\Psi_u$ for
compositions of $\phi_s$ and $\psi_s$ along the finite code $u$.
Their derivatives vary in absolute value by a factor at most 4 on
$[0,1]$, by the continuant formula. Also
$$
          \Phi_u(X_\alpha)-\Psi_u(X_\alpha-\Delta)=\Delta .
$$
This identity of fractional-linear functions holds on an open
interval about $X_\alpha$ by (2) of the proof. In particular the
two cylinder scales are comparable by differentiation.

Stop each binary code at the shortest prefix $u$ with
$\operatorname{diam}\Phi_u([0,1])<h/4$. These diameters are
$\asymp h$ by bounded distortion and the finite alphabet of maps.
All lengths are $O(1+\log(1/h))$ by uniform contraction. Each
stopped cylinder has mass at most $C h^\sigma$ in the equal-probability
measure, with $\sigma=\log 2/\log((5Q(P))^2)>1/201$ by the cylinder
gaps in the proof. Thus at least $c h^{-\sigma}$ prefixes occur.
Choose a single length keeping at least $c' h^{-1/201}$ prefixes,
absorbing the logarithm by the strict exponent inequality.

For each retained $u$, take diagonal codes through $u$ and use
**different** next choices on the two sides. The two children
of $\Phi_u(K)$ are separated by at least $\gamma h$ with a constant
$\gamma>0$ independent of $h,u$, by bounded distortion and the
first-level gap. Choose the order so $X_\alpha-X_\beta$ lies
in $[\gamma h,h/4]$, or in $[-h/4,-\gamma h]$ for the lower family.
Append a fixed further number of ordinary choices on both sides.
The cylinder diameters on the right and left are then each less
than $\gamma h/4$ even with arbitrary remaining arguments in
$[0,1]$. This follows from the scale comparison above, the complement
identity on the left and uniform contraction. The number of extra
choices can be taken independent of $h,u$.

Finish at the outermost ordinary seams by including their stems
and padding to 2 loops. Keep at least 13 twos beyond each pad.
The [radius comparison](guards.md) still works at every noncentral
3 inside such a word for **all** exteriors on $1,2,3,4$, since
the compared windows are inside the word and all remaining CF
arguments belong to $[0,1]$. At 1 or 2 the height is below 4.
The central height stays strictly inside the chosen interval
$(r,r+h)$ or $(r-h,r)$. For small enough $h$ all other sites
of the word are below $r-h$ by the fixed guard margin.
These words have equal length $l=O(1+\log(1/h))$ and a fixed offset
of the marked digit within each family. Indeed, changing a separator
changes only one digit, and the exterior pads start at the same
two vertices. They are distinct by the code positions.

The continuants of both arms of these words have inverse squares
comparable to $h$. At stopping this follows from the cylinder lengths
and distortion. A bounded number of additional choices, stems and
pads have a bounded cost for the fixed construction. The first
complement on the left preserves the continuant. Hence each entire
word $W$ satisfies $Q(W)^{-2}\asymp h^2$.

## Pressure

Write $(a,b)=(r,r+h)$ or $(r-h,r)$ and put $s=d(a)\le d(r)$.
At this exponent the total weight of the constructed words satisfies
$$
           \sum_W Q(W)^{-2s}\ \ge\ c h^{2d(r)-1/201}.
$$
For the other factor take all sufficiently long words safe at
$a$ for arbitrary exteriors. At each such length their weight
sum is bounded below by a positive constant uniform in $a$,
by [the safe-word estimate](../2026-12-28-absolutely/words.md#5-other-end-conditions-including-safe-words).
Concatenate any positive number of pairs consisting of a safe word
and a marked word, with 2 tails outside. The results belong to
$X_b$. The only positions above $a$ are precisely the marked digits.
For a finite concatenation the exterior 2 tails are fixed, so the
positions and hence the complete parsing can be recovered from
the resulting finite word.

Introduce a weight $e^{-z n}$ for length $n$. The safe factor
summed over lengths is then at least $c_1/z$ for small positive
$z$. Each pair costs at worst a factor $4^{-2s}$ for the two
continuant joins. Thus the series for all words of $X_b$ diverges
at $z=c_2 h^{2d(r)-1/201}$ for a sufficiently small fixed $c_2>0$.
Here $zl\to0$ since $d(r)>11/20$. The pressure at $s$ is at
least $z$. Its absolute slope is at most $\log 25$, and it vanishes
at $d(b)$, giving the claimed increment. Both sides use the same
argument with the order of the two choices reversed.
