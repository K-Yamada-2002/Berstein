# 尾の言語は変えず、着地形状に応じた行を追加する

元状態と全く同じ許可数字・辺の行先・尾の極値・次桁制限を持つ部分形状状態を追加する。形状凸包 [a,b] の中点 m、幅の1/8を p とし [a,m+p]、[m−p,b] を採用した。追加語の一次分数行列 f=(a,b;c,d) と親形状 r に対して着地形状は r'=(ar+c)/(br+d)。親形状箱の両端でこの分数を厳密に外向き評価し、全域がある部分形状区間に入る場合に限ってその行を供給に使う。元状態の行も候補。尾集合と極値が同じなので円筒射影の幾何計算は変更せず、子行番号だけを変える。

部分形状行への切替だけの零桁移動は許さない。元の「数字を追加するか実際の次桁制限を付ける」という進捗条件を維持するため、従来の無限降下が成立。固定整数検査 [verify-variant.patch](verify-variant.patch) は部分状態の極値・数字辺・二択先が元と一致すること、全数字辺の形状不変性、実際の着地形状区間の包含を照合する。入力の尾言語と極値の意味は元 Chart 生成の監査に依存。

[正の対照](variant_control.py) は既知Petalに3状態の部分形状6行群を追加して同じ尾集合の高さ帯を複製。26状態・10,816行・335,570原子の固定整数検査で全行成功（失敗0、[記録](variant-control.json)）。

Wave7禁止語・直前1桁・23二択の通常22状態に、幅の広い6状態だけ12部分形状状態を加えた。[設定生成](prepare_shape_variants.py)。双方とも48幅比ビン・64高さ区画・対数幅2.42・合計8桁。元22×22状態対だけの46,464行を対応させた比較：

| 元の行に残る原子 | 通常 | 部分形状 | 増えた原子 | 失った原子 |
|--|--:|--:|--:|--:|
| 24標本 | 2487125 | 2492327 | 5202 | 0 |
| 箱2回 | 2440495 | 2456405 | 15910 | 0 |

24標本後に増えた原子のうち決定的600個を選び、それぞれの候補子表に対してS=8,T=64の整数一段検査：通常0、部分形状272合格。[集計](variant-results.json)。**未閉表なので一段認定は候補子表を仮定する。新区間ではない。** 元の行で実際に新しい供給が可能になったことを確認した。計算量は増加：標本のuser CPU24.8秒→59.8秒、箱2回24.5秒→168.1秒。性能上の一般的優位は未確認。

## 再現

リポジトリ直下。work/wave_dual を新しく作る。build-experimental.sh でビルド。prepare_shape_variants.py が variant.graph、variant-base.graph、variant.chart、variant-base.chart、variant.map を作る。

- 通常探索: discover_conditioned_fast variant-base.graph 48 2.42 64 8 8 32 640 0 8 24 1 variant-base.sample stage 0 -
- 部分形状探索: VARIANT_MAP=variant.map discover_variant variant.graph 48 2.42 64 8 8 32 640 0 8 24 1 variant.sample stage 0 -
- 箱2回: 同じ引数列で rounds=2, seed_steps=0、stage に通常22または部分形状34と対応sampleを渡す。出力 variant-base.box2, variant.box2。未閉時の終了2は想定内。
- variant_compare.py work/wave_dual が比較とvariant-gained-old/new.txtを作る。通常probeに元chart/sample、部分形状probeに新chart/sampleおよびVARIANT_MAPを指定、S=8/depth=8でそれぞれのリストを入力する。
- 固定表には verify_variant を使用。候補探索の浮動小数結果は処理系に依存し得る。
