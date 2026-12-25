# Berstein 予想と、両腕の過去を変える構成

2026-12-25 JST。基点 `Berstein` `688bf3a709898625e204203ef38fb0f0be33118f`。固定サブモジュール `3d149dc34f94e67fee0bd2a9a51642a9ba8fd537`。別作業木 `verify-freiman-constant` `def19cab708e8ff28fc13399ae29d3ec16f4cc0e`。後二者には変更を加えない。

## 証明が得られた範囲

ここでは $S=L_3\cap M_3$。数字を 1, 2, 3 に限る。いずれも古典的なスペクトルに対しても使える。

* [着地前後での被覆](local/README.md#8-四語を併せた追加検算)で **$[4.31180159050316831821970,4.52005]\subset S$**。以前の手が供給する部分のうち代替手で残った高さに限って、着地後も禁止語を避けられるか調べた。四語の印と全ての着地を禁止する 65 区画を含めて閉性を検査した。右側は[従前の包含](../2026-12-20-width/span.md)を使う。
* [全域からのファレイ判定](farey-cells/README.md)と[二組の競合](farey-cells/three.md)。$[4.1,4.312]$ で、分母上限 $F_{n+1}$ の各段 $n\ge8$ で反転を除き高々二組のセルしか現れない高さは、ちょうど $2+\sqrt5$ と $R_m$（$m\ge4$）である。全て $S$ に属する。第 $n$ 段までこの制限を満たす高さは $n^2/6+O(n)$ 個の区間に分かれ、極限までの Hausdorff 距離は $F_{n+1}^{-4/3}$ と同じ次数。反例があるならどこかの段で三組以上を経由する。
* [上限を動かしたときの次元変化](pressure/README.md)。$q=4.1$、全位置で高さ $t$ 以下となる列の片腕次元を $d(t)$、中央で $q$ を取る等号解の片腕次元を $\delta$ とする。$|d(q\pm r)-d(q)|\asymp r^{2d(q)-\delta}$ を得た。指数は 1.0569 と 1.0636 の間にあり、両側で変化するが $d'(q)=0$。両側に同じ五桁を置いて接合を制御する。
* [4.1 を端としない短い窓の定理](windows/README.md)。$r=\max(|b-q|,|a-q|)$、$w=b-a$。ある $\kappa>0$ があり、十分小さい $r$ と $w\ge r^{1+\kappa}$ に対し $d(b)-d(a)\asymp w r^{2d(q)-\delta-1}$。半径 $w$ で区別できる表示の数にも同じ形式の上下界がある。さらに狭い窓の平坦部を除外していない。
* [周期語と共役を使う有理数](trace/README.md)。周期行列の左下成分 $c\le H$ の構成で、$q$ の両側それぞれ $H^{-\gamma}$ と同程度の任意の固定倍率の範囲に、相異なる $H^{2d(q)(1-\gamma)+\gamma\delta+o(1)}$ 個の値を得た（$0<\gamma<1$）。最小の距離の桁 $1/H$ では $q\pm1/(10c)$ だけで $H^{\delta+o(1)}$ 個となる。どちらも区間性は未決。
* [長い手の末尾条件](pitch/README.md)で $[4.311892137543856,4.312]\subset S$。[従前の右側](../2026-12-20-width/span.md)と重ねて $[4.311892137543856,4.52005]\subset S$。非中央位置を制御するために使う着地の必要条件を保つ範囲で、一度に付ける左右の桁数を合計 12 まで広げた。置換後の回避まで必要な区画は 103 個。
* [二次の誤差で中央だけを分離する](separate/README.md)。中央が $q\pm3r$、全ての位置が $q+3r$ 以下、$q=4.1$。左右の小数尾を $O(r^2)$ 動かすと中央を保つ誤差も $O(r^2)$ で、他の**全て**の位置を $q-5r$ 以下にできる。周期列から始めると $S$ の値を得る。対を動かす距離の次数は 2 が最良であり、高さだけの最良次数は未決。
* [着地の前後での回避](steer/README.md)で $[4.311892650406071,4.312]\subset S$。入口を含む全行で、危険語を横切る手を入る前に置き換えるか、入った後に残りを同時に避ける。段階的に [一周期](match/README.md)、[分岐する警戒辺](branch/README.md)、[着地の置換](reroute/README.md)を扱った。小数の下端はすべて内側に取った有理数。成分の最小元は求めていない。
* [密度 1](density/README.md)では、$q=4.1$ の半径 $r$ の近傍から $3+K_2+K_2$ が取りこぼす**全ての長さの和**が $O(r^{1+\eta})$、$\eta>0$。$K_2$ は二数字の小数連分数の集合で、$3+K_2+K_2\subset S$。分母 220 以下の範囲内の既約有理数 6,184 点では $S$ に対して同じ評価。指数は非有効で、内点性は従わない。
* [厳密解の周りの次元の差](jump/README.md)では、この型の例外集合を除き、**全ての** $4.1$ の解の近くで各高さに次元 $>0.30141020346262$ の解がある。同時に $4.1$ ちょうどの解の次元は $<0.24449384479380$。前者に使った高次元の自然な積測度の高さ分布を有効な解に制限すると、後者のために $4.1$ での平均密度は 0 になる。
* [共通の縮尺の障害](scales/README.md)では、四禁止語の連分数集合の滑らかな像を使い、任意に部分集合を選んでも両座標で同時に孤立する小さな部分が現れることを示した。全ての組合せを残して分割する方法には限界がある。高さを保つ別の組の選択を許す議論にはこの否定を使えない。
* [長さに上限のない選び直し](deep/README.md)では、$4.1$ の任意の右近傍で、指定された左右の接頭語の凸包内部に、**両方**の接頭語を任意に長く変更しないと届かない帯を構成した。代替語対を許すと、任意の有限段まで、回収割合の下界が 1 に指数的に近づく。固定した一組でも 40 段、両腕で各 162 桁までの具体例を有理数検査した。危険な対を最初から使わない方法は妨げない。
* [局所的な空白と強制](farey/README.md)、[一桁の選び直し](redirection/README.md)では、実際に $4.1$ 近傍へ置ける二つの円筒を固定すると、広い重なりがあっても局所的に実現不可能な高さ帯が生じる。一部の例で、直前の数字を一個変えるだけで同じ帯に正測度の実現値を作れる。
* [非対称な重みを持つ一意な中心の無限族](family/README.md)では、$2+\sqrt5$ に集積する点列の両側の距離を、固定された重み付き和集合からの距離に二次誤差で帰着した。この和集合の所定範囲に穴が一つでも見つかれば真の反例になる。[二段目の拡大](mirror/README.md)では一つの方向の許容表示を 14 組に確定し、距離を三次誤差まで決める。
* [辺への小さい誤差と厳密な帰還](noise/README.md)。片腕の各辺を独立に有理な 23 通りにずらす全ての場合を通る交点の存在と、有限個の箱の内部への帰還の存在は同値である。[同期した配置への転送](noise/transfer.md)と[循環しない書き直しへの拡張](noise/erase.md)も示した。閉境界だけを許す被覆には同値性を課していない。
* [傾きの変化を許す判定](lipschitz/README.md)では、任意の小さい Lipschitz 変形での交点の存続が (H) を導く。有限外包の結果は凸・凹の制限によって異なる。[四点の複比による判定](alternation/README.md)は (H) の必要十分条件を与える。安全背景における (H) の成立は未決。
* [分母の同期の限界](synchronize/README.md)。$4.1$ の厳密解の分母どうしの整合を無限に多くの縮尺で要求すると、有限個の比率への $O(1/R)$ の整合を許しても $[4.1,4.103]$ にある高さの次元は $.981$ 以下。[折り返しを含む木の限界](turns/README.md)では、曲がり方の制約を全ての無向単純路で保つと、片側だけでも区間が不可能になる。
* [過去を選び直す三次元の帰還定理](bilinear/README.md)では、両腕を前に進めてから部分的に書き直す場合に使える十分条件を証明した。これを $4.1$ の安全背景で満たす領域が一つあれば[転送定理](../2026-12-21-transfer/README.md)が使える。[語の順序](order/README.md)で進行の判定を拡張した。[極端な値から出発する議論](ends/README.md)では、復帰先の正規化高さを制限して語長の増加条件を取り除いた。いずれも十分条件で、4.1 用の帰還領域は未確定。

## 比較に使った三つの方法

1. `verify-freiman-constant` の `doc/intervals.tex`、`kernel.cpp`、`verify_intervals.py`、`verify.py`。正規化した高さの一部を受け渡し、端点の差の符号を確かめると、各手を独立に丸めた際の損失を抑えられる。標識以外の高さの制御は必須である。
2. Berstein の[実幅比](../2026-12-20-width/README.md)と[両腕の同時監視](../2026-12-23-guard/README.md)。長短を交換して比率の範囲を半分にし、二択の制限で形の範囲を狭くできる。監視中にランクを消費する構造があると、無限の継続を有限検査で除外できる。
3. 前回の独立研究 `independent-lagrange` の `note.tex`、`verify.py`、`standalone.py`。補助区間・左右非対称の切り詰め、隣接する二本の供給端点の直接比較、二次式の Bernstein 係数による別検査を参照した。この研究のファイルは本記録の証明には不要である。照合用の SHA-256 を記す。

```text
78f607c4bc9f2e8d66596228d213ebc1eeaa73918351b00c6e796dfa5c5e9871  note.tex
9422b2d6199f1077d565a09db25e980a89673b3f0028b77d376894a2d9522b08  verify.py
6334d22faa87e89537a00394b529828893167e44d2a00cb54ebff31bdb117976  standalone.py
```

## 検算

各節末にコマンドと仮定を記した。数論的な不等式や有限グラフの部分は有理演算または整数で検査する。測度と次元の論証には外部の解析定理を使う。[一様な平滑化補題](density/smoothing.md)に使う定理とその箇所を記した。証明本体を読む必要があり、検算コードだけで解析定理や無限列への移行を機械検証するわけではない。

リポジトリ直下で、拡張区間の下側と上側を順に再計算する場合は以下を使う。下側は数時間かかり得る。`CXX` は C++17 と符号付き 128 ビット整数の使えるコンパイラ。Python 3.10 以上で assert を有効にする。Node.js も使用する。

```sh
set -eo pipefail
d=research/2026-12-25-revisable
python3 -BS "$d/local/walk.py" | diff -u "$d/local/walk.json" -
python3 -BS "$d/local/four.py" | diff -u "$d/local/four.json" -
python3 -BS research/2026-12-20-width/span.py hazel
```

他の短い数値検査には次を使う。[縮尺の障害の二つの実装](scales/README.md)は別に実行できる。

```sh
set -eo pipefail
d=research/2026-12-25-revisable
for t in farey-cells trace pressure separate turns synchronize noise
do
  python3 -BS "$d/$t/check.py" | diff -u "$d/$t/results.json" -
done
python3 -BS "$d/farey-cells/three.py" | diff -u "$d/farey-cells/three.json" -
python3 -BS "$d/noise/graph.py" | diff -u "$d/noise/graphs.json" -
python3 -BS "$d/windows/check.py" | diff -u "$d/windows/result.json" -
python3 -BS "$d/deep/check.py" | diff -u "$d/deep/verification.json" -
python3 -BS "$d/ends/four.py" | diff -u "$d/ends/four.json" -
python3 -BS "$d/redirection/check.py"
python3 -BS "$d/family/check_family.py"
python3 -BS "$d/mirror/check.py" | diff -u "$d/mirror/results.json" -
python3 -BS "$d/farey/proof.py" | diff -u "$d/farey/results.json" -
python3 -BS "$d/density/check.py" | diff -u "$d/density/results.json" -
python3 -BS "$d/jump/check.py" | diff -u "$d/jump/results.json" -
```

## 次の問題

全区間と $4.1$ の右近傍は未解決。射影した高さを保ったまま両腕を選び直すこと、あるいは非対称な重みの和集合に真の穴を見つけることが中心となる。台帳と図は変更していない。
