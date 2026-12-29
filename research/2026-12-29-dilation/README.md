# 片方を最小値に固定したときの区間条件

2026-12-29 UTC。[4.1 の転移](../2026-12-21-transfer/README.md)で用いる
cp35 に対する解析的な帰着と、有理数検査による補正幅の上限。
Berstein 予想の区間内に隙間を見つけたという主張ではない。

[128 頂点のグラフ](../2026-12-20-levels/levels.py)の頂点 $i$ から読める
連分数の値の集合を $K_i$、$p_r(x)=x/(1+rx)$ と書く。$o=75$ からは
$2$、$j=0$ からは $323111$ がループである。二つの中心を
$$
 \alpha=\sqrt2-1\in K_o,\qquad
 m=\frac{2\sqrt{26}-7}{11}=\min K_j
$$
と固定する。$r,s\in[0,1]$、$T\ne0$ に対し
$$
 D(r,s,T)=\{ p_r(x)-p_r(\alpha)+T(p_s(y)-p_s(m)):
                 x\in K_o,\ y\in K_j\}.
$$

## 条件の同値性

[証明](criterion.md)で次の同値性を示す。

* 転移の仮説 (H) が成り立つ。
* 全ての $r,s\in[0,1]$ と全ての非零の実数 $T$ に対し
  $D(r,s,T)$ が $[-c,c]\min(1,|T|)$ を含む共通の $c>0$ がある。
* $s_*=(2\sqrt{26}-7)/5$ とする。ある非空な開区間 $I\subset(0,\infty)$ で、
  各 $T\in I$ に対して $c_T,\epsilon_T>0$ があり、
  $|r-\alpha|<\epsilon_T$ なら $[-c_T,0]\subset D(r,s_*,T)$。
  長さや近傍の大きさが $T$ によらず一定である必要はない。
  倍率については $I$ の全てを要求せず、第 1 類でない集合で十分である。

二つの周期の倍率は乗法的に独立である。片方の中心に片側からしか
近づけなくても、他方で両方向を選べるためにこの形が取れる。

## 可能な幅の制約

$\Lambda=51+10\sqrt{26}$ とする。
[45 個の葉での除外](obstacle.md)により、全ての $|r-\alpha|\le10^{-6}$、$n\ge0$ と
$T\in[225.9,226.1]\Lambda^{2n}$ に対して
$$
 D(r,s_*,T)\cap[-0.00006105,-0.00006095]=\varnothing.
$$
さらに $s$ が任意でも、倍率を調整して同じ幅の禁止帯を得る。
従って上の一様な定数は $c<0.00006095$ を必要とする。
**正の下限は未解決。** 同じ高さの全ての中央表示を排除したわけでもない。

[有理数の検査](obstacle.py)と[出力](obstacle.json)の再現には
Python 3 の標準ライブラリを使う。

```sh
d=research/2026-12-29-dilation
python3 -BS "$d/obstacle.py" | diff - "$d/obstacle.json"
python3 -BS "$d/direct.py"
```

[試行と実行記録](experiments.md)には探索方法と計算範囲を記した。

## Independent review and stronger radius bound

The analytic equivalence was independently reconstructed, and both
original exclusion checkers were replayed. The
[independent review](independent-2026-12-29/proof-review.md)
also gives two new exact, smaller exclusions, found by adaptive
projection-hull screening and checked by two different literal
continued-fraction arithmetic implementations:

* `T∈[209.67,209.69]`, `e∈[0.00003192,0.0000322]`,
  `|r−α|≤10⁻⁷` (63 leaves);
* `T∈[221.695,221.705]`, `e∈[0.000031018,0.000031019]`,
  `|r−α|≤10⁻⁸` (74 leaves).

In each case `−e∉D(r,s*,T)` throughout the indicated real parameter
box. The latter gives the stricter necessary uniform bound
`c<0.000031018`. The exact periodic dilation transports each to
infinitely many scales for every second shape; for the latter use
`n≥2` and `u∈[221.6975,221.7025]` as in the review.
The lower bound needed for (H) remains unknown. This is not a gap
in L or M, nor a proof that (H) fails.

A finer follow-up, again accepted by both exact literal checks,
excludes `T∈[221.735,221.745]`, `e∈[0.0000309088,0.0000309096]`
for `|r−α|≤10⁻⁹` (78 leaves). Thus the strongest recorded
necessary bound is `c<0.0000309088`; the limitations above remain.
