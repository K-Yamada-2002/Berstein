# 片腕に一度だけ 2 が続けば得られる内点

2026-12-29 UTC。対象は [window](../2026-12-29-window/README.md)
の 143 状態のうち、状態 16 に読みかけなしで到達した後の 133 状態である。
従来の両入口からの全ての後続も含む。
各頂点から許される無限尾の連分数値全体を $K_i$、
$p_r(x)=x/(1+rx)$ と書く。

## 結果

$0\le r,s\le1$ と任意の非零実数 $A,B$ を取る。
$x\in K_i$ または $y\in K_j$ のどちらかで、十分先に一度でも
**2 が 21 桁連続**すると
$$
 A p_r(x)+B p_s(y)\in\operatorname{int}(A p_r(K_i)+B p_s(K_j)).
$$
さらに形と係数を少し動かしてもこの点の固定近傍が入る。
元の表示は変わり得る。21 は十分な桁数で、最短性は未検討。

* [開始条件と有限検査の証明](argument.md)。
  2 の連続の中で左右の桁数を別々に選ぶ。
  どの位置でも旧表に入れないための必要条件を、
  右腕に残せる座標の有限個の閉区間で追う。
  右腕だけを進める場合には同じ予算の条件を再び使える。
* [定量形と次元の証明](radius.md)。
  $o$ を 2 のループの頂点、$\alpha=\sqrt2-1$ とすると、
  $K_o,K_o$ の対応する和は $(A p_r+B p_s)(\alpha)$ を中心に
  半径 $10^{-33}\min(|A|,|B|)$ の閉区間を含む。
  また、**全ての実射影変換を合わせても**不安定な交点になれる各腕の
  packing 次元は $\dim_H K_i$ より小さい。

[転移の仮説](../2026-12-21-transfer/README.md)より強い形の内点の十分条件が
この言語で得られた。高さの上限が 4.1 より大きいので、cp35 の仮説や
Berstein 予想はここからは従わない。
既存の固定入口に戻した場合、中央以外の上限を厳密に超える安定な内点では
そのまま $L_3\cap M_3$ の内点性を結論できる。
上限との等号では左側の近傍を結論できない。

## 検算

[window の全手と非中央の検査](../2026-12-29-window/README.md#再現)に加えて
以下を実行する。Python 3 の標準ライブラリと `__int128` のある C++17 を用いる。

```sh
d=research/2026-12-29-twos
python3 -BS "$d/verify.py" --check
```

ランクまで再生成済みなら `--cached-ranks "$CACHE"` を追加できる。
以前の [11 規則](../2026-12-28-run/README.md)の全印のファイルまで
保存していれば、さらに `--alarms "$PLAN"` を加えられる。
この場合は `chart,rows,lowres,bres` と印の全ダイジェストを確認し、
今の消去検査を初めから実行する。`--sanitize` は未定義動作の検出を加える。
[検証記録](verification.json)と[実行記録](experiments.md)を参照。

**適用の区別。** 記録にはさらに、元の 11 規則に対する 16 桁と
[二つの核](https://github.com/K-Yamada-2002/Berstein/blob/baf19fd6b990ead995cc3e676af465aa61022e00/research/2026-12-29-paths/README.md#被覆の次の候補)に対する
15 桁の消去検査もある。これらはそれぞれの言語の全手の検査を別途要する条件付きの含意。
`verify.py` 単体ではどの言語についても全手を再検査しない。

[Independent complete replay and mathematical review](independent-2026-12-29/README.md).


**2026-12-30:** [the full reserved E11 independent replay](../2026-12-29-reserved/independent-2026-12-30/README.md) now discharges the eleven-rule long-past coverage hypothesis for the sixteen-2 finite tracker. Its 268 state-16 omissions are unchanged, and none of the 265 reserved cells touches state 16. The pair alternative remains conditional.
