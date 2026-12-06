# Freiman-type accumulation inside one restricted R7 chart

**Result.** The arithmetic sum of the two one-sided languages at #53's unique exceptional Markov window, shifted by 3, has infinitely many open gaps approaching η from the left. This is **not a statement about gaps of M or L**. Every one of the 15 finite example gaps isolated here contains eight independently verified periodic maxima in both spectra, from a different center window.

The comparison is the period-rescaling argument used to locate gaps near Freiman's gap by [Jeffreys–Matheus–Moreira, §4](https://www.numdam.org/articles/10.5802/jtnb.1280/) and the general two-Cantor-set argument of [Erazo–Matheus–Moreira, Lemma 2.8](https://arxiv.org/html/2611.27731v1). This calculation uses only the simpler two-tail sum and does not transfer their spectral-localization conclusions.

## Arbitrarily close in the restricted sum

In the exceptional window, use the two one-sided forbidden languages in the respective outward orientations. After the fixed windows their maxima are the rays in `gap-controls/proof-exact.json`. The phase after two digits of period 3132 on the left and the phase after three digits of period 12131113121212 on the right both have a genuine one-sided gap just below the maximal child cylinder. This is checked by maximizing over the next best digit and minimizing over the maximal child. The evaluation uses exact rational continuants and an enclosing tail [1/4, 4/5]. These digit-cylinder hulls are pairwise disjoint and ordered at the first differing digit with parity, so other allowable first differences are farther from the maximum. The finite suffix states and parities return after each full period; the same cuts recur under the period's fractional-linear map.

Let B denote the distance from the side maximum to the nearer gap endpoint, and G the gap width. At the return state, write p for the maximizing raw tail and u,v for the near and far raw endpoints. Both the preparatory prefix and the continued period maps have nonnegative matrix entries. For any such composition F with bottom row (c,d), the transformed ratio is

    B/G = |p-u|/|u-v| · (c v+d)/(c p+d)
        ≤ |p-u|/|u-v| · max(1,v/p).

Exact bounds from `src/local-thickness.py` are 0.314 on the left and 0.631 on the right (rounded outwards), with product strictly less than one. Each length is asymptotic to a strictly positive constant times the n-th power of the contraction ρ of its period. The two ρ are respectively about 6.935e−4 and 6.873e−9. They lie in distinct quadratic fields Q(√10), Q(√252590); each has norm one and conjugate its reciprocal. A positive power of one cannot equal a positive power of the other, since it would then be rational and equal to its own reciprocal. Hence the ratio of their logarithms is irrational.

For the two sides, choose arbitrarily large powers n,m to have simultaneously B_R<G_L and B_L<G_R: the strict product bound gives a nonempty open interval for the relative scale ρ_R^m/ρ_L^n, and density of the irrational rotation supplies such choices. A sum of deficits from the two maxima is either at most B_L+B_R (both in the upper cylinder) or at least min(B_L+G_L,B_R+G_R) (one outside it). The strict interval between them misses the sum. By taking both powers to infinity these absent intervals converge to η on the left. No global restriction on other center windows follows.

## Exact counter-controls for global exclusion

The finite generator compares 8,320 phase/repetition pairs and gives rational intervals strictly inside 15 gaps of this restricted sum. Their widths range from about 4.73e−22 to 1.34e−69. For each restricted gap the proof files contain eight alternative prefixes. The independent Node program repeats a word with those two arms and a separator of 141 digits 2, checks a Perron value inside each of eight separate rational bins, and compares against every other rotation of the entire period. Across the 120 periodic words it checks 34,241 unmarked rotations using rational tail bounds. Periodicity makes a checked maximum simultaneously a value of L and M. Thus none of these 15 whole intervals is absent from the full spectra, even though every one is absent from this particular arithmetic sum. Smaller genuine gaps are not excluded.

From this directory:

```sh
python3 src/local-thickness.py gap-controls/proof-exact.json gap-controls/proof-exceptions-python.json > /tmp/restricted-gaps.json
cmp /tmp/restricted-gaps.json gap-controls/gaps.json
node src/independent-restricted-cuts.mjs gap-controls
node src/independent-periodic-check.mjs /tmp/restricted-gaps.json gap-controls
```
