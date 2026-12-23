> Full source and exact receipts are in [island-source.tar.xz](island-source.tar.xz). Links in the extracted README refer to files inside that archive.

# 4.27–4.28 近傍の短語背景・失敗高さの局所細分

2026-12-23 JST 22:03開始。主基点 main `3dc70f67542719cef9f9ceff07a284e932ac3c45`、実験コード参照は draft #111 `3c82124eead8affc6c7fa13caae1c7f4ddbef746`、上流固定 `3d149dc34f94e67fee0bd2a9a51642a9ba8fd537`。区間台帳・図・上流を編集していない。**新たな背景の最大値・極大性、既知Budの閉表、未閉表での一段比較と新区間包含を区別する。**

## 1. 新しい短い安全背景の厳密な分類

数字は1,2,3。以下は中心を含む両側シフトで全位置に同じ禁止語を課したもの。\(X(F)\) は禁止語集合\(F\)を避ける両側列全体、\(B(F)=\max_{a\in X(F)}\lambda_0(a)\) とする。

| 名前 | 禁止語（反転を含め全リスト） | 最大値 |
|---|---|---|
| F4 | 1312, 2131, 1313, 3131 | \(\sqrt{165}/3=4.28174419288837634\ldots\) |
| S6 | F4 + 131113, 311131 | \((80-\sqrt{10})/18=4.26876235221286781\ldots\) |
| S5 | F4 + 1311131 | \((16-\sqrt{10})/3=4.27924077994387355\ldots\) |
| S8 | F4 + 11131113, 31113111 | \((80-\sqrt{10})/18\) |

S6/S8 は6語、S5は5語。S8 は CP26 の8語から11131112と21113111を外したもの。長さ8の局所言語の実出現語数では、S8はS6より22語多い。周期1131113が真包含を証明する。これは高い背景を作ること自体の探索であり、許容片尾の和に区間があることとは別。

**(a) 6桁の最小記憶。** S6 の合法語の長さ1～6の個数は3,9,27,77,224,649、F4との差は長さ6の追加2語だけ。生5桁グラフ224状態の強連結性により、各合法語は実際に両側無限に延長可能。S6を含む5桁以下のSFTはF4を含むため最大値4.28未満にできない。6桁以下の反転対称SFTで \(X(S6)\subseteq Y\subseteq X(F4)\) の範囲では厳密拡張はF4のみ。

**(b) 7桁の分類。** 上と同じ中間言語の範囲で、F4で合法・S6で非出現の7桁語の反転軌道はちょうど4個:
`1131113, 1311131, 1311132, 1311133`。ゆえに候補マスクは16個。最初の軌道を禁じるのはS6と同値（131113の直前はF4により必ず1）。後ろ3軌道を全て禁じるのもS6と同値。残りの4.275未満安全性を否定するには3候補（マスク6,10,12）での高さ>4.275の具体的な両側列で十分。そのほかのマスクはこれらいずれかの上位言語となる。4.28未満の場合、最初または2番目の軌道を禁じないと周期3111が残る。2番目だけを禁じたS5の鋭い最大値は上表のとおり。よって4.28未満ではS5が唯一の最大、4.275未満ではS6が唯一の最大（S6を含みF4に含まれる反転対称な7桁以下のSFTに限る）。

**(c) 8桁での厳密な拡張。** F4で合法・S6で非出現の8桁語の反転軌道は12個。4096マスクの全てを対象にするが、単調な包含関係を利用。危険な高さ>4.275の具体的な列を見つけるたび、その列で出現する8桁反転軌道を少なくとも一つ禁止する分岐だけを残す。同じ分岐を再訪せず、安全マスクの上位禁止集合は安全。34ノードで5極小マスクを得た。さらに別の生7桁グラフによる検算で全4096マスクを分類した（安全2372、危険1724）。5極小マスクのうち4つは実出現8桁語がS6と同一、残る1つ（マスク1）がS8。したがって4.275未満の中間言語としてS8が唯一の最大である。5候補全ての鋭い最大値は厳密に\((80-\sqrt{10})/18\)。この分類は**F4外の拡張を排除しない**。実際、別試行でF4外の周期113123と反転をS8に局所的に混合した8桁・33語背景でも同じ安全最大値を得た。混合時の安全性は改めて検査した。これは反転周期を1つずつ加えた候補探索であり、全言語の分類ではない。

### 独立検算

`audit_six.py`, `audit_extensions.py`, `audit8.py` は元のChart/Language/maxima実装を使わない。生の局所状態（5桁、6桁、7桁）の有限グラフと有理連分数計算を用いる。数字追加で交互辞書式順序が反転するため、各生状態と桁偶奇を記憶して極値を最適な周期尾にする。全合法中心窓を調べる際、和の厳密外上界が既知の実現値下界より小さい場合だけ省く。S6は44,260合法窓、S5は377,205合法窓を調べた。S8の独立7桁検算では同様に外上界で候補対を絞る。勝者の左右周期は連分数行列の正の不動点から二次根を計算し、表示式と照合する。1,2中心は高さ≤4のため候補最大値より低い。4.28未満と4.275未満の比較は有理数と平方の比較で行う。

8桁の分類では、各危険分岐の実現列を周期前置部付きの左右尾として保存した。周期部を十分に複製した有限語で全禁止語・出現語を照合し、先端以遠は自由尾[0,1]とした有理下界が4.275より厳密に大きいことを再検算した。各マスクは安全マスクを含むか、禁止されていない危険証人を残すかのいずれかであることを全4096について直接照合。

```sh
# このノートのディレクトリで
python3 -B audit_six.py | diff -u audit-six.json -
python3 -B audit_extensions.py | diff -u audit-extensions.json -
python3 -B audit8.py | diff -u audit8.json -
# 分岐探索から再生成
python3 -B optimize8.py 8 4.275
python3 -B audit8.py | diff -u audit8.json -
```

`sweep_languages.py` は新言語発見の乱数seed固定の候補探索、`extensions.py` は既存maxima.pyによる16候補の別計算。独立検算に依存しない発見経路として保存した。周期混合は `graft_period.py 4.275`。

## 2. 依存探索の改良: 要求済み供給優先・失敗位置による細分

原幅比表の固定整数検査器は変更しない。依存抽出時に次の探索順を追加した。
- `hybrid`: 各パラメータ箱で、要求済みかつ候補に残る子原子だけで一度供給を探索する。全て通る場合だけ既知原子を優先する旧方式と異なり、通った部分を保持して残りの高さだけ全候補を探索。閉被覆の厳密内射影と依存捕捉をそのまま使う。
- `local`: 各個別供給で要求済み子原子を先に使う（全幾何探索を繰り返さない）。
- `hint`: localを基礎に、失敗時の最後のパラメータ箱に残った未被覆区間を取る。高さの全体を二分するのでなく、その未被覆部に重なる原子だけを**単独で通常整数検査**して失敗確認後に除く。通った原子は依存を登録し、残りを一括再要求する。除去は候補生成の操作であり、実際の和集合やスペクトルからの排除ではない。生成した固定表は独立の元の整数検査器を全件通す必要がある。

Bud全候補マスク（元の証明済み根1593:[2,3]/36、S16、depth7）を同じクラウドで試した正の対照:

| 探索 | 閉表原子 | 厳密照会 | 固定検査の失敗 | 探索壁時間 |
|---|---:|---:|---:|---:|
| #111の通常二分 | 180,139 | 161,560 | 0 | 12.73s |
| hybrid | 99,815 | 117,666 | 0 | 21.65s |
| local | 179,470 | 161,409 | 0 | 11.09s |
| hint | 179,723 | 68,572 | 0 | 13.54s |

hybridは約44.6%少ない原子で閉じた。hintは照会を約57.6%減らしたが照会自体の負担が増え、Budでの壁時間高速化は確認していない。各ログは `receipts/bud/`。新規スペクトル区間ではない。

## 3. 粗い高さ格子による過剰削除の厳密診断

S6, W80,D80,memory1,両二択の36標本候補から物理根18916:[56,57]を通常局所修復。閉じず打切り。棄却ログの502原子を等間隔で抽出し、最後の残余候補を再構成。ここで**供給候補の幾何集合を全く変えず**、全ての端点を4倍してD320とする。同じ形状分割S=8,depth=8の元整数検査器に対し、粗い1高さ原子の判定と4細原子の判定を比較。

| 4細原子のうち一段合格数 | 粗い原子の個数 |
|---:|---:|
| 0 | 6 |
| 1 | 43 |
| 2 | 168 |
| 3 | 285 |

粗い502原子は全て失敗だが496個（98.8%）で少なくとも一部の細原子は厳密な一段被覆を通った。これは子候補が正しいと仮定しての十分条件であり閉性ではない。粗い一つの失敗から、その全内部の不可能性を仮定してはいけない。高さ格子の細分、要求の一括処理、失敗部の局所二分という組合せに動機を与える。元残余の全区間を4倍しているため、他の供給条件差による比較ではない。

再現の入力は `receipts/six80/closed-root1.deletions.xz`。探索パラメータで標本36のseedを再生成し、原ハッシュを確認してから下のコマンドを実行する。500件を目安に等間隔抽出したため実際は502。

```sh
# Rはrepoルート、Dは本ノート、Wは空の作業ディレクトリとする
python3 -B "$R/research/2026-12-23-dependency-repair/checkpoint_discover.py" "$W/discover.cpp"
g++ -O3 -std=c++20 "$W/discover.cpp" -o "$W/discover"
cd "$W"
python3 -B "$D/prepare.py" 1 80 80 2.42 six80
BERSTEIN_CHECKPOINT_PREFIX=six80/out ./discover six80/graph 80 2.42 80 8 8 32 640 0 8 36 1 six80/seed.rows stage 0 -
# sample seed SHA-256: 314dbcaaf99ccdd00e0956049d7b6fd9a90ecd9e3a2df7a11a274131db0ba71b
xz -dc "$D/receipts/six80/closed-root1.deletions.xz" >deletions
python3 -B "$D/coarse_fine.py" six80 80 4 fine-diagnostic deletions
g++ -std=c++17 -O3 -I "$R/research/2026-12-20-width" "$R/research/2026-12-23-wave-conditioned/probe.cpp" -o probe
./probe fine-diagnostic/coarse.chart fine-diagnostic/coarse.rows 8 8 <fine-diagnostic/coarse.in >fine-diagnostic/coarse.log
./probe fine-diagnostic/fine.chart fine-diagnostic/fine.rows 8 8 <fine-diagnostic/fine.in >fine-diagnostic/fine.log
python3 -B "$D/summarize_fine.py" fine-diagnostic 4 | diff -u "$D/receipts/fine-diagnostic/summary.json" -
```

## 4. 新規根の探索と再現

S6の通常候補（22状態,W80,D80,memory1）は36標本で残率.838726、4箱掃引で.801957となり未閉。厳密な非中心guardが通った12根のうち112/123、18916:[56,57]/80を通常・hybridで試したが閉じず打切り。
S5の17状態,W160,D96,memory1では36標本.847411・箱3回.82643。1121/1221、23153:[10,11]/96はguard通過。hybridは未閉で打切り。
S8の37状態,W150,D96,memory2では36標本.843401。guard付き12根を得た。S6/S8の最大値を含まない4.268763以上4.28以下に物理根帯を選んだ。候補の広さや標本残率は証明ではない。

細分実験は以下の候補から。S6は箱4回の候補全走区間を4倍したD320。S8は標本36候補全走区間を4倍したD384。細分の時点では表が表す幾何集合を変えない。S6根18916:[225,226]/320の物理帯は [4.275314063869266268930905,4.275370040332306642921450]。S8根4778:[173,174]/384の物理帯は [4.275268727580238084625042,4.275278056485197812692018]。Python有理数とNode整数外丸めの両方の全非中心guard成功済み（`receipts/six320/`, `receipts/eight384/`）。固定閉表が得られるまでは、これらは**未証明候補**。

```sh
cd "$W"
python3 -B "$D/make_prefer.py"
python3 -B "$D/make_local.py"
python3 -B "$D/make_hint.py"
for v in hybrid local hint; do g++ -std=c++17 -O3 "$v.cpp" -o "$v"; done
g++ -std=c++17 -O3 "$R/research/2026-12-20-width/verify.cpp" -o verify
# S6 4箱を再生成
BERSTEIN_CHECKPOINT_PREFIX=six80/out ./discover six80/graph 80 2.42 80 8 8 32 640 4 8 0 1 six80/box4.rows stage 22 six80/seed.rows || test "$?" = 2
python3 -B "$D/refine_seed.py" six80/chart six80/box4.rows six320 4
cp six80/bans six320/bans
python3 -B "$D/bind_fine.py" six320 1 2.42 112 123 18916 225 226
printf '18916 225 226\n' | ./local six320/chart six320/seed.rows 8 8 1080 six320/local-root
# S8
python3 -B "$D/prepare.py" 2 150 96 2.42 eight150 11131113 31113111 1312 1313 2131 3131
BERSTEIN_CHECKPOINT_PREFIX=eight150/out ./discover eight150/graph 150 2.42 96 8 8 32 640 0 8 36 1 eight150/seed.rows stage 0 -
python3 -B "$D/refine_seed.py" eight150/chart eight150/seed.rows eight384 4
cp eight150/bans eight384/bans
python3 -B "$D/bind_fine.py" eight384 2 2.42 1231 11211 4778 173 174
printf '4778 173 174\n' | ./hint eight384/chart eight384/seed.rows 8 8 1180 eight384/hint-root
# Only if a fixed table is actually emitted:
# ./verify eight384/chart eight384/hint-root 8 8
```

ログの現在の停止点は別ファイルに記す。探索の時間・残率は候補生成器と処理系に依存する。残余候補の削除ログは不可能性の証明ではない。完全な閉性確認、物理根の包含と全位置guard、既存無限構成の適用を全てそろえた場合だけ新区間を主張する。

## 5. Activeな依存グラフを保った探索再開

候補削除一覧だけを保存すると、次回同じ根から全依存をもう一度求める必要がある。`make_resume.py` は失敗位置指向の探索に HINT2 バイナリ状態を追加する。候補表、要求ビット集合、FIFOの順番、まだ生きた証明ブロックとその供給依存、累積カウンタを保存し、テンポラリファイルからの原子的renameを使う。復元時に次を直接確認する。

- Chartの全バイト同一、S/depth/格子/根の同一
- 復元候補は与えた初期候補の部分集合
- 各証明ブロックの親原子・供給原子は候補に存在し、要求済み
- 証明済みビットは重複せず、全生ブロックから再構成した個数と保存数が一致
- 未証明の有効要求原子ならFIFOにその行が存在

reverse dependencyと要求優先候補も作り直す。これは**探索再開用の状態**であり、内部の部分ブロックを未来の独立検証器が信頼する必要はない。最終的な出力は元の固定整数検査器で再検算する。

Budで3秒で中断（21,676 pops, 75,839活動原子, 3,790待ち, 4,075生ブロック）、約698KBの状態から再開し、無中断hint出力とバイト完全一致。照会数68,572・閉原子179,723・固定整数検査0失敗も同じ。死ブロックを保存しないため再開後の内部ブロック番号や累積hybrid局所カウンタは一致を要求しない。

```sh
cd "$W"
python3 -B "$D/make_resume.py"
g++ -std=c++17 -O3 resume.cpp -o resume
# Bud chart/full.rows は #111 replay-bud.sh と同じ作成法
printf '1593 2 3\n' | BERSTEIN_ACTIVE_STATE=bud/hint.state ./resume bud/chart bud/full.rows 16 7 3 bud/resume-half.rows
# CAPPEDは終了2、状態ファイルが保存される
printf '1593 2 3\n' | BERSTEIN_RESTORE_STATE=bud/hint.state ./resume bud/chart bud/full.rows 16 7 120 bud/resume.rows
./verify bud/chart bud/resume.rows 16 7
cmp bud/resume.rows bud/hint.rows
```

定期保存間隔は BERSTEIN_ACTIVE_EVERY（既定65536 pops）。同じ名前をBERSTEIN_ACTIVE_STATEとBERSTEIN_RESTORE_STATEに指定すれば再開途中も上書き保存される。旧削除一覧からの再開とHINT2直接再開は混在させない。

## 6. 失敗高さの位置と供給順の診断

探索がまだ閉じていない時点の棄却ログの集計（`deletion_diagnostic.py`）:

| 候補 | 最端原子の全候補中比率 | 最端原子の棄却中比率 |
|---|---:|---:|
| S6 D80 | 9.95% | 40.37% |
| S6 D320 | 3.92% | 18.99% |
| S8 D384 | 2.58% | 22.04% |

S8 D384の95,441棄却時点で、端から4細原子以内は全候補の9.47%に対し、棄却の40.70%を占める。これは走区間の端に棄却が集中する記述的な結果であり、同じ証明書の比較でも実際のスペクトルの穴でもない。

また候補総体あたりの棄却率は23/23二択状態対で通常/通常状態対より高かったが、HINT2の生状態を読み要求された原子に条件づけると（`active_diagnostic.py`）S6 D320の32,768 pops時点で23/23は0.303%、通常/通常は0.299%、12/12は0.239%である。前者の大きい差はどの状態対が要求されやすいかを含んでおり、23の状態自体がその倍率で脆弱だとは言えない。

通常移動を最初に試すことは変えず、同じ二択制限の全移動集合の順を12先、23後に替えた探索（`make_order.py`）。Petal全候補マスク・根1036:[12,13]/36, S16,depth7の正の対照で、旧hint閉原子160,334、照会72,033、壁時間19.08sに対し、新順は139,764原子、64,613照会、22.70s。いずれも元整数固定検査失敗0。新順は閉表を約12.8%縮小し照会も減らしたが、壁時間の高速化を示さない。真正な新区間での優位性は未確認。

探索診断は見つかった根への実際の依存経路に関するものであり、名目上の状態の特徴だけを理由に供給を一律排除しない。常に全候補へのフォールバックを残す。

## 7. 依存グラフのroot到達可能部分の回収

通常の逆依存修復はブロックを無効化しても過去の子要求を残す。結果として現在の根から切り離された要求まで永続的に追跡する。Hazel側の並行実験でも同型のGCを開発しており、こちらでは失敗位置hintとHINT2復元版へ接続した（`make_gc.py`）。

根要求を出発点とし、要求原子と重なる生ブロックを集める。そのブロックの親区間全体と捕捉済み子依存を新たな要求に加え、到達可能要求の閉包を再構成する。生ブロックのうち到達しないものを回収し、証明済みビット・逆依存索引・要求優先マスクを再構成する。過去のFIFOのうち必要な行は順番を保存する。一度棄却した候補原子は元に戻さない。生ブロックの妥当性には従来どおり依存検査が必要で、最終表は元の固定検査を通す。

Bud全候補で4096 popsごとGCを行うhint版が171,177原子の閉部分表を生成（66,042照会、7.74s、元固定検査失敗0）。通常hintは179,723原子、68,572照会、13.54s。負荷の違いがあるため壁時間の一般的優位までは主張しない。

S6 D320の実際の32,768 pops時点のHINT2を、探索を進めずに一度だけGCしたところ、要求3,963,007→2,434,169、証明済み原子758,476→682,625、待ち行38,410→28,371、生ブロック12,467→10,154。要求の38.6%はその時点の根到達可能閉包には不要だった。状態ファイル9.6MB→9.2MB。復元可能な探索候補の削減で、新しい閉表の証明ではない。

```sh
python3 -B "$D/make_gc.py"
g++ -std=c++17 -O3 gc.cpp -o gc
# Positive control
printf '1593 2 3\n' | BERSTEIN_GC_EVERY=4096 ./gc bud/chart bud/full.rows 16 7 180 bud/gc.rows
./verify bud/chart bud/gc.rows 16 7
# HINT2 saved snapshot: restore, GC, continue, save (command line same as resume)
# BERSTEIN_RESTORE_STATE=... BERSTEIN_ACTIVE_STATE=... BERSTEIN_GC_EVERY=32768
```

`gc` はHINT2状態をそのまま読める。復元直後とBERSTEIN_GC_EVERYの倍数popsでGCを行う。0は無効。

## 8. 同一最大高さでの語の成長因子

`audit_entropy.py` は生DFAの正の経路数ベクトルを整数で160回反復し、Collatz–Wielandtの行比の最小・最大からPF成長因子を厳密に挟む。

| 背景 | 成長因子の下端 | 上端 |
|---|---:|---:|
| S6 | 2.903630821429 | 2.903630821430 |
| S8 | 2.905206050835 | 2.905206050836 |
| S5 | 2.905779212969 | 2.905779212970 |

S8はS6と最大高さが同じだが語の成長因子は厳密に大きい。増加は約0.054%で小さい。これは位相エントロピーの指数（許容語数の指数的な成長率）であり、カントール集合のHausdorff次元や区間和の成立を示すものではない。

## 9. 未閉の活動表から閉部分を抽出する・別入口への付替え

Hazel側でも独立に同型の閉成分抽出を開発した。こちらの `make_core.py` はHINT2から全生証明ブロックを読み、未証明の供給を一つでも必要とするブロックを除去し、その親原子を使う他ブロックへ逆依存で伝播、固定まで反復して残存表を書き出す。生ブロックの親証明に必要な全供給が残存集合内にあるので、非空の場合は元の固定表検査にかけられる。探索全体の閉性は不要だが、最終固定検査と物理根・非中心guardは不可欠。

S6 131,072 pops の1,117,576生原子（20,023ブロック）、S8 262,144 pops の8,636,990生原子（124,722ブロック）の双方で反復除去後は0。これはその時点の記録済み証明依存に閉部分が無いという探索上の結果で、スペクトルの否定ではない。

S8では同時点の別のguard済み物理入口125119:[297,298], 113843:[205,206], 126369:[277,278]が一段検査済みだったため、根をそれぞれ置換して既存依存グラフの到達可能部分を調べた（`make_retarget.py`）。3つとも要求17,839,983、生証明原子8,636,284、待ち124,316と同じ数になり、元根の17,841,343 / 8,636,990 / 124,321とほとんど同じ依存網に帰着した。別入口を試すことは一般には有効でも、この候補での3例は根を変更するだけで難しさを減らせなかった。

```sh
python3 -B "$D/make_core.py"
g++ -std=c++17 -O3 core.cpp -o core
printf '4778 173 174\n' | BERSTEIN_RESTORE_STATE=eight384/core.state BERSTEIN_EXTRACT_CORE=eight384/core.rows ./core eight384/chart eight384/seed.rows 8 8 0 eight384/core-unused
# 非空なら ./verify eight384/chart eight384/core.rows 8 8
python3 -B "$D/make_retarget.py"
g++ -std=c++17 -O3 retarget.cpp -o retarget
printf '4778 173 174\n' | BERSTEIN_RESTORE_STATE=eight384/core.state BERSTEIN_RETARGET='125119 297 298' BERSTEIN_GC_EVERY=8192 ./retarget eight384/chart eight384/seed.rows 8 8 0 eight384/retarget-unused
```

`make_urgent.py` は新たに無効化された親行をFIFO先頭に置く試行。Bud全候補で172,128原子の閉表・71,614照会・13.21s、元検査失敗0。既存GCの171,177原子/66,042照会/7.74sより改善せず、本探索の通常経路には採用しなかった。

固定根の候補物理帯内に規則的128個の小窓を置いて厳密外凸包による排除も試した（`probe_root_gaps.py`）。両根とも排除窓は見つからなかった。深さ・有限精度で途中終了する探索であり区間包含や穴の不存在は主張しない。

閉部分抽出の独立した正の対照：Bud hint無中断の最終HINT2（179,723原子、9,023生block、待ち0）から抽出すると179,723原子全てを保持し、無中断の固定表と出力バイト完全一致、元固定整数検査6,377行失敗0（receipts/bud/core-positive-verify.json）。

# Final stopping points

2026-12-23 22:52:52 JST freeze, both processes interrupted without a closed-table export. Task started approximately 22:03 JST. The current certified interval registry is unchanged.

| language and root | saved HINT2 pops | active proved-but-not-closed atoms | waiting rows | live blocks |
|---|---:|---:|---:|---:|
| S6 D320, 18916:225 | 163,840 | 1,114,765 | 35,309 | 21,216 |
| S8 D384, 4778:173 | 491,520 | 11,850,088 | 133,926 | 191,988 |

S6 last printed search count 192,512 pops (1,204,494 active atoms, 48,265 waiting rows); S8 last printed 503,808 pops (12,058,404 active atoms, 142,889 waiting rows). These latest printed counts occur after the last fully saved state. The private restart checkpoint stores the latter, not a speculative partial table claiming closure. Source and seed hash details in the README and receipts.

The final core extraction at each saved state yielded zero surviving blocks. This is a statement about the currently recorded dependency proof blocks, not about true nonexistence of intervals. Neither selected fine-grid physical entrance was proven as an interval. Multiple alternate S8 entrances retargeted to nearly the same huge demand graph. The guarded physical entrance bands remain useful candidates.

The independently verified contributions in this round are: short-background exact maximum/finite-language classification and growth brackets, Bud/Petal positive controls of the dependency algorithms and exact active checkpoint replay, and the controlled one-step coarse-fine diagnostic (496/502 partial fine successes). New interval inclusion, endpoint, actual spectral gap, or Lean theorem: none. Upper-level parent research may have separate results.
