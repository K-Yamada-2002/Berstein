# 4.2 の近傍評価と禁止語長の統合

区間台帳・図・上流固定版は変更しない。4.2 の内点性や実際のギャップの存在は未解決。

- [禁止語長](../2026-12-13-angular-slices/length.md)。全ての位置の Perron 高さが $t$ 以下の列の集合を $X_t$ とする。$X_{4.2-\epsilon}\subseteq Y\subseteq X_{4.2+\epsilon}$ を満たす有限型近似では、$\rho^{-n}/2000\le\epsilon\le\rho^{-n}/1400$（$\rho=49+20\sqrt6$）に対して必要な最大禁止語長の最小値は $8n+13$。例：$\epsilon=10^{-43}$ では 173 桁。[状態数の評価](../2026-12-13-angular-slices/memory.md) から $X_{4.2}$ 自体に有限ラベルグラフの表示はない。内点構成に使う一部の列に長い禁止語が必須とは言わない。
- [角度と縮尺](../2026-12-13-angular-slices/README.md)。$S=L_3\cap M_3$ とし、$|e|\le R$ なら $\operatorname{dist}(4.2+e,S)\le |e|/(2B+1)$。近傍に全体が収まるギャップは、4.2 から近い端までの距離 $d$ に対し幅 $\le d/B$。両符号を検査する。
- #80 は $(B,R)=(10^{11},1.7\times10^{-24}),\ (10^{14},6.8\times10^{-41})$。統合時の追加検算で前者の $R$ を **$9.35\times10^{-23}$**、後者は同じ $R$ で $B$ を **$2\times10^{14}$** に改善した。前者の角度半幅を $15000/2^{48}$ から $20000/2^{48}$ に広げ、目標窓の上端も広げ、27語対を選び直した。26語対でも半径 $2.304\times10^{-23}$ をカバーする。後者の角度半幅は $5000/2^{48}$ のまま。固定表、窓内の誤差評価式、非中心上界は不変。
- [固定した座標表の不成立](../2026-12-13-projective-search/grid.md)。全長5以下の合法後続・両向き・境界を認めても、指定の4,499,456セルには非空の閉族を作れない。全長6以上、別の座標表やスペクトル自体はこの主張の外。

## 再現と信頼境界

```sh
python3 -B scripts/check_upstream.py
python3 -B research/2026-12-13-angular-slices/length.py
python3 -B research/2026-12-13-angular-slices/memory.py
python3 -B research/2026-12-13-angular-slices/controls.py
python3 -B research/2026-12-13-42-integration/audit-splices.py
python3 -B research/2026-12-13-projective-search/verify.py
python3 -B research/2026-12-13-angular-slices/verify.py
python3 -B research/2026-12-13-42-integration/verify-extensions.py
```

元の表と再生成表には指紋が異なる場合がある。各行の不等式の全件検算、非中心位置の厳密検算、両符号の射影、任意の縮尺へ移す有理数検査が全て通ることを要求する。今回の再生成表は SHA-256 `442c482b601badd3142bf9ec8c8cf96b8b353bba6498c43388e08591dc8ba83a`、固定検査 6,105,675 行、失敗 0。元の検算記録は変更していない。Lean による検証ではない。

追加検算は射影器の探索回数上限と許容 $B$ 上限のみ変更する。丸め・状態・原表の採用ビット・誤差判定式は同じ。$B\le2\cdot10^{14}$、error $\le4\cdot2^{48}$ より積 error × (2B+1) × 10001 は $2^{113}$ 未満。front $<2^{39}$ と各 bottom $<2^{28}$ から反対側の積は $2^{109}$ 未満。どちらも符号付き128ビットの範囲内。語対の探索は浮動小数点で候補を選ぶだけで、採用には [有理数の検査](verify-extensions.py) と [固定リスト](wider27.txt) を使う。

統合対象は [#73](https://github.com/K-Yamada-2002/Berstein/pull/73)、[#79](https://github.com/K-Yamada-2002/Berstein/pull/79)、[#80](https://github.com/K-Yamada-2002/Berstein/pull/80) のこの部分と実行依存先。別の中心に関する未監査の結果と、元の作業枝はそのまま残した。
