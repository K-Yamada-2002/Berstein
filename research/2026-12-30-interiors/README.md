# 内点集合の成分と境界の次元

2026 年 12 月 30 日 UTC。解析的証明案と有限検査。
古典的な Lagrange スペクトル $L$ と Markov スペクトル $M$ を扱う。
数字の上限はあらかじめ設けない。
$X_t$ を全位置の Perron 高さが $t$ 以下の両側列、
$d(t)$ をその片腕の連分数集合の Hausdorff 次元、
$S$ を $d$ がどの近傍でも定数でない点の集合とする。

## 結論

$4.4<t<4.528$ に制限すると
$$
 S=L'=\overline{\operatorname{int}L}
     =\overline{\operatorname{int}M},\qquad
 \operatorname{int} S=\operatorname{int} L=\operatorname{int} M,
 \qquad M'=M'' .
$$
プライムは集積点集合を表す。開区間内の等式なので、端での切断による
人工的な境界点は含めない。この共通の内点集合を $U$ と書く。
同じ結論は [既知の区間包含](../2026-12-29-reserved/README.md)
と [局所次元の結果](../2026-12-28-bands/README.md) により
$E_{11}<t<4.528$ で成り立つ。ここで $E_{11}=4.31135005545\ldots$
はリンク先の正確な左端である。

**無限個の成分。**
$\nu=4.5212920725004\ldots$ を
[Erazo, Matheus, Moreira の式 (4)](https://arxiv.org/pdf/2611.27731#page=4)
の数、$\nu_F=4.527829566\ldots$ を [Freiman 定数](https://arxiv.org/pdf/2612.39774#page=2) とする。
$a=\nu,\nu_F$ のそれぞれについて、任意の $\epsilon>0$ に対し、
$(a-\epsilon,a)$ で次の性質を持つ点の集合は正の Hausdorff 次元を持つ。

* 点は $L,M,U$ の全ての境界に属する。
* 点の左右それぞれに、$U$ の相異なる有界な連結成分が無限に集積する。
  従って $L$ と $M$ に共通の正の長さの閉区間成分も無限に集積する。
* それらの区間の間に $M$ の真の開いた隙間を取れる。

$\nu_F$ の場合は Hausdorff 次元の下界を $0.0456$ とできる。
逆に $[E_{11},\infty)$ 上で $\partial L\cup\partial M$ の
**上ボックス次元は 1 未満**である。
この上界に使う議論は cp35 の [仮説 (H)](../2026-12-21-transfer/README.md)
が成り立てば $[4.1,\infty)$ にも適用できる。
(H) と 4.1 の内点性はここでは未解決である。

## 境界から成分への推論

上の開範囲で $\partial U=S\setminus U\subset\partial L\cap\partial M$。
逆に $L$ は閉で $L'=S$ だから $\partial L\setminus\partial U$ は
孤立点だけで高々可算である。従って任意の部分区間内で
$\partial U,\partial L,\partial L\cap\partial M$ の Hausdorff 次元は等しい。
[Erazo, Matheus, Moreira の Theorems 1.1, 1.2](https://arxiv.org/pdf/2611.27731#page=3)
を両点の十分小さい左近傍に適用し、端点自身を除けば主張の下界を得る。

さらに $\mathbb R\setminus S,\mathbb R\setminus M,U$ それぞれの
開区間成分の端点を除く。これも高々可算である。残った各点の左右
どちらにも $U$ と $\mathbb R\setminus M$ が集積する。
実際、片側に $U$ が来ないなら $S=\overline U$ からその側は $S$
の補集合の区間となる。片側に $M$ の補集合が来ないならその側は
$U$ の区間となる。いずれも除いた端点に当たる。
区間と隙間を交互に選べば、各側で相異なる成分が無限に取れる。
$L,M$ の閉性と内点の一致により、範囲内に閉包を持つ $U$ の各成分の
閉包が両スペクトルの非退化な連結成分である。

## 証明と再現

1. [定数列の対を含む和](projection.md)。
   禁止語 `1313`, `3131`, `21312` の
   [射影表](../2026-12-28-projective/cover.md) へ任意の非零係数比で入る。
   基準点から片方の腕を動かす向きも指定できる。
2. [有限語を両側とも 2 で延長](density.md)。
   その最大値が $(4.4,5)$ に入るとき、最大位置が二つあっても
   値そのものが内点になる。主成分の議論を四数字で延長し $S=\overline U$ を得る。
3. [順序を保つ接続](ordered.md)。
   4.52005 以上の必要な帯での $L'=S,M'=M''$ を証明する。
   それより下では [従来の結果](../2026-12-28-bands/README.md) を使う。
4. [境界の上ボックス次元](boundary.md)。
   両腕で厳密な接続が可能な尺度では、元の値の近くにその尺度に比例する
   長さの内点区間を挿入できる。残りの経路は接頭語の個数で抑える。

Python 3.10 以降の標準ライブラリで [射影表の再現](../2026-12-28-projective/README.md#reproduction)
に加えて以下を実行する。

```sh
set -eo pipefail
p=research/2026-12-30-interiors
for c in projection sides wide ordered; do
  python3 -BS "$p/$c.py" | diff -u "$p/$c.json" -
done
python3 -BS "$p/inspect_sides.py"
```

[探索の記録と限界](experiments.md)。この結果から $[4.1,4.52]$
全体の包含は得ていない。区間台帳と図に変更はない。
