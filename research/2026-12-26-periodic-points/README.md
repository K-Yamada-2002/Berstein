# Exact periodic point immediately inside a fixed-entrance hole

2026-12-26 JST, baseline main `248cac3abf3c38da8c025a7d2d8cf5f4bccd92ae`.

The 24 December local-gap record at `research/2026-12-24-local-gap-427`
proves that the fixed outward entrance 112/123 with its S6 or S9
tail languages has a hole beginning at
$a=(2606644-1804\sqrt{10})/609003$. In the S9 case the right endpoint
is
$b_9=305667/78514+(2/37)\sqrt{10}+(21/2122)\sqrt{437}$.
That earlier record already exhibits a global common spectral point
near the middle of this local hole.

Here is an explicit **79-digit periodic word**, read from left to right:

```
2111311131111211111211111131113111221233111133213113313231323111111111111111223
```

Repeat it in both directions. Its exact periodic Perron maximum
$m$ is about

$$
4.27081517042643245661960354560226819634893057\ldots
$$

and lies in $L\cap M$. It is strictly inside the above local
hole, **less than $2.3\times10^{-10}$ to the right of its exact
left endpoint $a$**. This is a genuine common spectral point,
not a gap exclusion or any interval inclusion; a smaller global gap
next to $a$ remains possible.

## Proof and independent checks

For a periodic bilateral word, its Markov supremum is the maximum
over the finitely many cyclic positions. For the one-sided continued
fraction with that repeat word, the Perron heights at visits to each
cyclic position converge to the corresponding bilateral heights:
the truncated left arm converges uniformly in its length to the
infinite left arm. Hence its Lagrange limsup equals the same maximum.

The first checker `periodic-audit.py` computes a rational outward
enclosure of **every one** of the 79 cyclic positions using radius 50
left and right prefixes and unrestricted exterior tails in
$[1/4,4/5]$. It takes the maximum of the lower bounds and the maximum
of the upper bounds. The second checker `periodic-matrix-audit.py`
computes every infinite periodic tail instead by multiplying the
integer matrices of the reciprocal maps $u\mapsto1/(d+u)$.
Writing the resulting fractional-linear map as
$(Au+B)/(Cu+D)$, its unique positive fixed point satisfies
$C u^2+(D-A)u-B=0$. An integer square-root bracket, verified also by
exact polynomial signs, gives rational bounds on this root. This
separately brackets the maximum over all cyclic positions.
Both checkers independently verify the inequalities with exact
rational brackets on $a$ and $b_9$, including the claimed distance
bound. They use no graph, necessary ban, search output, floating
height or Lean assumption. The input is only the digit period.

The word was discovered by closing a finite extreme-centered path
in a recurrent SCC of a necessary-ban graph (computed for the fresh
threshold 4.2708151702061505). Its period and exploration metadata
are in `period427.json`, but only the `period` string is consumed
by the proof scripts. The search needed no claim that the whole
candidate range is covered.

## Reproduce

```sh
python3 -BS periodic-audit.py period427.json 4.2708151702061505 50 --local-hole | diff -u period427-audit.json -
python3 -BS periodic-matrix-audit.py period427.json 4.2708151702061505 --local-hole | diff -u period427-matrix.json -
```

The exact interval registry and figure are unchanged.

## Two additional exact near-threshold points

The same two checkers accept these other periodic words at every
cyclic position. Each point is strictly to the right of the
indicated rational threshold and lies in both classical spectra:

| threshold | period length | periodic maximum (approx.) | distance from threshold |
| --- | ---: | --- | ---: |
| 4.100000007351 | 78 | 4.1000000073510918307667151648520403846945 | 9.18308e-14 |
| 4.162731982117 | 79 | 4.1627319821187953052707911396958769743452… | 1.795305e-12 |

The respective digit periods are:

```
112132111211111121111112221121321113211322211111133331333133311111111111112223

2132311111111111111111323112113112112113112121211121113231211211111111111111113
```

The first checker and the quadratic checker prove exact rational
brackets around each maximum. Neither point implies an interval,
membership of the threshold, or absence of smaller gaps.

```sh
python3 -BS periodic-audit.py period410.json 4.100000007351 50 | diff -u period410-audit.json -
python3 -BS periodic-matrix-audit.py period410.json 4.100000007351 | diff -u period410-matrix.json -
python3 -BS periodic-audit.py period416.json 4.162731982117 50 | diff -u period416-audit.json -
python3 -BS periodic-matrix-audit.py period416.json 4.162731982117 | diff -u period416-matrix.json -
python3 -BS compare-receipts.py
```
