# An exact maximal gap just above 4.0805

Let $x(u,v)=[0;u,\overline v]$. With both strings in each pair read **outward** from the marked 3, set

$$
\begin{aligned}
\alpha&=3+x(1211331132,231113)+x(21321331,3313)\\
 &\phantom{=}=4.080500022282568900500952012888\ldots,\\
\beta&=3+x(1211331132,113231)+x(21321,3313)\\
 &\phantom{=}=4.080500049817431606258375486489\ldots.
\end{aligned}
$$

Then **$(\alpha,\beta)$ is a maximal open gap in both the classical Markov and Lagrange spectra**, with width about $2.75348627\cdot10^{-8}$. Both endpoints are in $L\cap M$. This is strictly below 4.1, so it neither contradicts Berstein's conjecture nor advances the connected verified interval inside the target.

It is distinct from the gap containing 4.080495 in [*Boundary of the Lagrange and Markov spectra near Hall's ray*, §5](https://arxiv.org/abs/2611.27731), whose right endpoint is approximately 4.080499962359. No literature priority is asserted.

## Exhaustive exclusion, not a restricted tail-language gap

Write $\lambda_j$ for the two-sided Perron height. For $m<22/5$ every digit is at most 4; then every tail is at least $1/5$, so a digit 4 would make $m\ge22/5$. Digits 1 and 2 have $\lambda_j\le18/5$ on the ternary alphabet. A Markov value in our window can be realized at a centered 3: translate a sequence along sites approaching its supremum and pass to a convergent subsequence in the compact ternary shift. All other heights are still at most the marked one.

Enclose ternary tails in $[5/19,19/24]$ by continuing the elementary $[1/4,4/5]$ bound one step. At radius $r$, enumerate every extension by one digit on each arm. Retain only rows whose marked height hull meets the target, and whose every visible rival 3 lower bound is at most the upper endpoint of this intersection. This never drops a true realization. The complete list is empty at radius 23 for the closed rational interval

$$
[A,B]=[4.080500022282568910,\ 4.080500049817431590].
$$

The branch-and-bound uses exact fractions in `verify.py` and outward-rounded 60-bit dyadic arithmetic in `audit.cpp`. Both checks independently give zero survivors.

## Bridging from the rational exclusion to exact endpoints

The remaining collars are $[4.08050002228256889,A]$ and $[B,4.080500049817431610]$. At radius 23 they have respectively 18 and 24 ordered retained pairs. In each collar a computable finite list of 133 short words is **necessary forbidden**: each word's visible centered 3 has rigorous lower height greater than the collar ceiling. These restrictions are used only to bound possible extensions from above or below, not assumed to characterize the spectrum.

For each retained pair, find each arm's largest possible continuation (left collar) or smallest possible continuation (right collar) in the finite avoidance automaton. The current suffix state and parity determine the alternating digit order. Remove states with no infinite continuation first; the greedy optimal policy is eventually periodic. No joint realizability is assumed in bounding the sum of two separately optimized arms. Compare all resulting pairs with exact rational bounds; reflected copies of the selected endpoint are detected by equality of ultimately periodic strings. The largest possible marked height in the left collar is at most $\alpha$, and the smallest in the right collar is at least $\beta$. Together with the rational exclusion this proves $(\alpha,\beta)\cap M=\varnothing$.

## Realization and maximality

Independently verify that the listed periodic-arm sequences have a strict maximum at the marked 3. A fixed finite radius covers the heads and all periodic phases, so the check also bounds the infinitely many remaining heights. For the Lagrange realization cut each long periodic arm at an explicitly checked safe phase and pad with 2s. Concatenate these marked blocks with arm lengths and separator lengths tending to infinity. Local limits close to each mark recover the Markov witness, while windows far from it are periodic, constant 2, or one of the checked seams. By uniform convergence of continued-fraction windows the right-hand limsup is the claimed endpoint. The endpoints belong to both spectra, so the excluded open interval is maximal in each.

## Replay and trust boundary

From this directory, run:

```sh
python3 -B verify.py
python3 -B verify-endpoints.py
bash independent.sh
```

The first command also checks two eventually-2 values bracketing the rational exclusion; they are useful controls but not the maximality argument. The second independently reconstructs all finite exclusions, extremizers, guards and seams using exact fractions. The third uses C++ to reconstruct the rational/collar prefix trees and an independent Node BigInt dyadic evaluator to verify all 133 necessary bans, all candidate extrema, the strict-centered realizations and the seams. No precomputed search mask or success flag is part of either proof. The only spectral input is the classical Perron characterization (and the standard inclusion $L\subset M$); this is not a Lean theorem.
