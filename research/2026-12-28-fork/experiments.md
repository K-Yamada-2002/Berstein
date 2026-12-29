# 8 規則に至るまで

2026-12-28 UTC。開始時の基点は `472208b4a9fc67fb21600b6a5cea92ca34e5f6bd`、
上流は `3d149dc34f94e67fee0bd2a9a51642a9ba8fd537` のまま。
同時に進めた [6 規則の実験](../2026-12-28-ninth/experiments.md) に
続く。以下の試行の名前は `work/fork` の作業ファイル。
`t` と配列 `past` は 6 規則の記録と同じ。Python 3.12.2、
GCC 14.2 と C++17 `-O3` をローカルで使用した。

## 候補

既存の 6 規則からの極値を与える語を使い、追加の禁止が効くかを
浮動小数点の高さで比較した。`pilot.py,high.py,wide.py` は
CPU 上限 8,7,7 秒。最初の二つは 1.27 秒と 0.86 秒、
いずれも十分な改善には至らなかった。
`runs.py` では警戒辺でない桁をまたぐので、
$19\to21$ の 1 と $19\to27$ の 3 から始まる規則を分け、
5 組の起動方法と 10 通りの長さを調べた（上限 15 秒、2.34 + 0.03 秒）。
`mix.py` は状態 32 の短い規則など 6 候補を合わせ、
`strong=2` で状態 24 から `211` を起動にすると
$4.3116673784524$ 付近まで（上限 16 秒、3.19 + 0.09 秒）。

`check(aux(2)+opts(m,strong=1,y=0))` を $m=13$ から 3 まで、
次に `aux(0)` で 11 から 3 まで試した。各上限 8 秒、
0.91 + 0.02 秒と 0.84 + 0.02 秒。後者で $m=9$ 以下にすると
$4.311576607$ 付近が得られた。これが状態 32 からの末尾条件と
19 からの数字 1 による起動の組である。

`width.py "$t"` は 531,071 経路を検査した（上限 30 秒、
4.10 + 0.03 秒）。印を作る試行では `runs` と `mix` の
インポートを取り違えて最初の実行は失敗（0.55 + 0.02 秒）。
修正後、次のように作った。

```sh
v=work/fork
(ulimit -t 66
 time python3 -BS "$v/marks.py" "$t" "$v/planA" > "$v/planA.json")
python3 -BS "$v/compile.py"
```

19.67 + 0.29 秒で 887,274 行の印を得た。
`compile.py` は 6 規則の探索器を 8 規則に変え、
最初の 6 規則の後に追加した 139,063 件を `new` に抜き出した。

## 最初の検査と制限の修正

`clean` と `focus` は [前回と同じ探索方法](../2026-12-28-ninth/experiments.md#局所検査と追加制限)
で警報と着地制限を調べる。`clean` には全域での簡単な検査もあり、
`focus` は局所の 32 分割から始める。`v0` は `n8` の 3,464 件を
読み、`new` だけに対象を限定した。上限 645 秒、559.72 + 10.65 秒、
保留が順に 3,172、370、338、259、163、149、129。
`SHORT=1` のためそこで止まり、終了コード 1。
`v1` は `n10` の 3,465 件から始めた。
探索用 `known` の履歴の添字を本検査と同じ 97 条件に対応させた。
`v0` の `fail` 行 134 本を処理、追加 196 件は共通の部分区画。
合計 3,661 件、うち部分区画 3,046、対象区画は 1,704。

```sh
(ulimit -t 645
 time TARGET="$v/new" SHORT=1 LIST="$v/v0list" \
   "$v/clean" "${past[@]}" "$v/base" < "$v/planA" \
   > "$v/v0.raw" 2> "$v/v0.log")
awk '/^fail / {print $2,$3,$4,$5,$6,0}' "$v/v0.log" > "$v/failed"
awk '{$8=0;print}' work/ninth/n10 > "$v/b10"
```

`known` は毎回直前の制限の第 8 列を 0 に戻して入力。
閾値は表の `LEAVES,UPTO,CALLS` の順で示す。履歴によらない
制限が条件付きの印の検査で追加されると `warning unconditional` を出す。
より広く適用する候補を作ったもので、全体の成立は別に検査する。

```sh
(ulimit -t "$cap"
 time TARGET="$v/$target" SCALE=1 RES=32 MAX=0 PART=1 CANDIDATE="$v/$log" \
    HISTORY=0 WIDER=0 LEAVES="$leaves" META=0 UPTO="$upto" \
    CALLS="$calls" CLIP=1024 "$v/known" "${past[@]}" "$v/$start" \
    < "$v/planA" > "$v/$log.raw" 2> "$v/$log.log")
```

|log|対象|開始|閾値|CPU 上限秒|ユーザー秒|システム秒|入力行、警報、編集、呼出し|
|:--|:--|:--|:--|--:|--:|--:|:--|
|v1|failed|b10|24000,1100,1550|460|87.17|2.52|134,34,237,196|
|v3|v2all|v1|24000,1450,1730|480|118.15|2.13|220,80,430,292|
|v5|v4all|v3|26000,900,1270|340|50.32|1.90|44,13,78,72|

この 3 回は探索中の直接の保留は 0 で終了。入力に無い区画や
先に通過した区画の成立までは保証しない。

## 間の検査

```sh
d=research/2026-12-28-fork
python3 -BS "$d/bridge.py" "$v"
"$t/cxx" "$v/main.cpp" -o "$v/main"
"$t/cxx" "$v/forward.cpp" -o "$v/forward"
cut -d' ' -f1-7 "$v/v1" > "$v/pass1"
(ulimit -t 42
 time "$v/forward" "$t/chart" "$t/rows" "$t/bres" "$t/lowres" \
    "$v/p0" "$v/p1" "$v/p2" "$v/p3" "$v/p4" "$v/p5" "$v/p6" \
    "$v/pass1" < "$v/planA" > "$v/testf.json")
(ulimit -t 2550
 time "$v/main" "$t/chart" "$t/rows" "$t/bres" "$t/lowres" \
    "$v/p0" "$v/p1" "$v/p2" "$v/p3" "$v/p4" "$v/p5" "$v/p6" \
    "$v/pass1" < "$v/planA" > "$v/v2.raw" 2> "$v/v2.log")
```

`p0` から `p6` は `bridge.n.headers()` の各行。
`pass1` は 3,661 行で SHA-256 は
`be26ea614917846664daa4fb36cdb5323581d52497a94a1834ee7aa67595f9bf`。
順方向の検査は 8.36 + 0.48 秒で通過。
`v2` は 1,880.47 + 27.88 秒、終了コード 1。
保留は 8,908、5,766、5,253、4,145、1,364、878、53、48。
最後の 82 件のうち第 6 規則は 7 履歴に展開して
`v2all` の 220 行とした。`v3` は 3,944 件、うち部分区画
3,329 件、履歴によらないもの 1,095 件、区画数 1,940。

```sh
awk '/^fail / {if($6==5){for(j=1;j<=7;j++) print $2,$3,$4,$5,$6,j}
               else print $2,$3,$4,$5,$6,0}' "$v/v2.log" > "$v/v2all"
awk 'NR==FNR {if($1=="checking")p[$2,$3]=1;next}
     FNR>11 && ($1,$2) in p{print}' "$v/v2.log" "$v/planA" > "$v/cases"
"$t/cxx" "$v/focus.cpp" -o "$v/focus"
(ulimit -t 990
 time TARGET="$v/cases" BANS=1 SHORT=1 LIST="$v/v4list" \
    "$v/focus" "${past[@]}" "$v/v3" < "$v/planA" \
    > "$v/v4.raw" 2> "$v/v4.log")
```

`v4` は前回の `checking` と同じ区画の印 956 件と全制限を検査。
556.78 + 15.99 秒、2,426 区画から 6、5 と残り、終了コード 1。
保留の 26 件から同じ方法で `v4all` を 44 行作った。
`v5` は 4,008 件、うち部分区画 3,393 件、履歴によらないもの
1,159 件、区画数 1,998。

## 2 通りの着地生成

```sh
(ulimit -t 90
 time python3 -BS "$d/signals.py" "$t" "$v/prodA" > "$v/primary.json")
cmp "$v/prodA" "$v/planA"
(ulimit -t 90
 time python3 -BS "$d/separate.py" "$t" "$v/prodA" > "$v/second.json")
```

19.57 + 0.29 秒と 13.95 + 0.39 秒。1 回目は試行版と一致し、
2 回目の必要分を全て含んでいた。`prodA` の SHA-256 は
`7820f3d63f716aae77def79199096e541d1da4cf093e87a7a49a0fb83472a2d5`。

## 全件検査と残り 7 区画

```sh
cut -d' ' -f1-7 "$v/v5" > "$d/holes.txt"
(ulimit -t 2700
 time CXX="$t/cxx" python3 -BS "$d/fork.py" --cached-ranks "$t" \
    > "$v/v6.json" 2> "$v/v6.log")
```

`v6` は 2,016.80 + 33.39 秒、終了コード 1。
4,008 行の SHA-256 は
`f71c8c521467f1a5ed97a81e0c8dfff8de899a41466bb77f5296daf8f5c705d9`。
9,295 区画から 6,062、5,549、4,441、1,372、886、8、7 と減った。
残った 7 件は全て履歴に依存しない制限。親 302246 でランク 1 の
同じ部分からの手だった。`v6all` を `v4all` と同じ方法で作り、
`v5` の第 8 列を 0 に戻し、上と同じ `known` で `v7` を作った。
`LEAVES=26000 UPTO=900 CALLS=1270`、上限 340 秒、8.93 + 0.57 秒。
7 件の最初で行 302246、区画 206 の内部の $[863,865]/1024$ を
全履歴で制限すると、残りも通った。追加 1 件、連鎖 1 件で保留なし。

`fork.py` は毎回制限ファイルのハッシュを当該版に合わせてから
検査した。`v5` または `v7` の先頭 7 列が入力であり、公式の入口の
チェック、生成する C++ のソースと警報のハッシュは共通である。

## 入口の交換

旧 884 組に新規則の印と `v5` を照合して衝突する行があり、
[旧入口の探索方法](../2026-12-28-marked/experiments.md)を
8 規則のグラフと印に変更した。試行名は `work/fork`。

```sh
(ulimit -t 32
 time CUTS=v5 python3 -BS "$v/rgo.py" 3.64 4.366462 16 close 1660 1e-13)
(ulimit -t 12
 time CUTS=v5 python3 -BS "$v/rgo.py" 4.36646122617288 4.3664618165 22 close2 200 4e-15)
(ulimit -t 6
 time python3 -BS work/marked/winhole.py 4.366461226173 4.366461270 4.3115766072 20)
(ulimit -t 6
 time python3 -BS work/marked/winhole.py 4.366461270 4.366461820 4.3115766072 20)
```

最初は 3.88 + 0.17 秒、945 組で 4.366461226172895 まで。
次は 1.70 + 0.13 秒で同じところまで。最後の二つは
1.38 + 0.05 秒と 0.43 + 0.02 秒。各 1,200 候補制限で未判定。
`parts.py` は既定の制限ファイル名が違うため最初は失敗
（1.25 + 0.13 秒）、`v5` に直すと上限 8 秒で 0.99 + 0.05 秒。
以前の最後の 2 組を調べると状態 21 で一つだけ過去の範囲がはみ出す。
`limit.py` はこの枝を両端の過去ごとに最大 12 桁まで追った。
上限 5 秒で 0.83 + 0.03 秒、どちらも 19 節点だった。

```sh
(cat "$v/close"; tail -2 work/marked/r64all) | cut -d' ' -f3- > "$d/chain.txt"
```

[厳密検査](entries.py)の `entries` にランクを保存した場所と
`planA` を渡した。`v5` の制限で上限 22 秒、4.37 + 0.12 秒。
通過した 947 組について新たに追う部分は 19 節点、最大 7 桁。

## 8 規則の全件検査の完了

`v8` では上の `v5` を `v7` に替えて 4,009 件の
[着地制限](holes.txt)を使用した。SHA-256 は
`fdb9502753921e5c7cba3f8b8efce7a1bd9149bc06d6e9a9ce7aa46b68e1b2e3`。
`t/cxx` は手元の macOS 用 SDK を指定した GCC 14.2 のラッパー。

```sh
set -eo pipefail
d=research/2026-12-28-fork
v=work/fork
(ulimit -t 2700
 time CXX="$t/cxx" python3 -BS "$d/fork.py" --cached-ranks "$t" \
    > "$v/v8.json" 2> "$v/v8.log")
cmp "$v/v8.json" "$d/verification.json"
(ulimit -t 14; time python3 -BS "$d/fork.py" --audit)
```

1,907.13 + 25.55 秒、実時間 33 分 6.17 秒、終了コード 0。
保留を 9,296 から 6,063、5,550、4,442、1,368、882、1、0 と減らした。
最後の 1 件は行 840040、区画 52 の第 6 規則で、64 分割で解消した。
[記録](verification.json)の SHA-256 は
`b3ac69abf2a649f3f9f5666226706e37f0e8e051064ec19ec04ab586089b81ff`。
保存した結果を `--audit` で照合した（2.69 + 0.02 秒）。
この軽量照合は高さの上界、以前の結果との重なり、記録の整合性を
調べる。全ての被覆を検査するには上の `--cached-ranks` か、
ランクも作り直す引数なしの再生が必要である。

```sh
(ulimit -t 33; time python3 -BS "$d/entries.py" --cached-plan "$v/planA" \
    > "$v/fromplan.json")
(ulimit -t 104; time python3 -BS "$d/entries.py" --cached-ranks "$t" \
    > "$v/fromranks.json")
cmp "$v/fromplan.json" "$v/fromranks.json"
cmp "$v/fromranks.json" "$d/entrances.json"
```

入口 947 組は `v7` の制限で再検査した。警報のキャッシュから
7.07 + 0.10 秒、ランクから 26.53 + 0.48 秒。
いずれも終了コード 0。[記録](entrances.json) の SHA-256 は
`6a8f9522f3296106523c5b7ed0e0b96fdb419d32ae0e961a3bfff0dabfb99419`。
接続の最小余裕を小数第 24 位で切り捨てて
$0.000000000170072435244095$。最後の高さを同じ精度で切り捨てて
$4.366461816466582552794908$。特別に 19 節点を調べた部分での
上界は $4.311223476874$ 未満。次は状態 8,27、19 の起動から
8 桁で、その後の 2 を条件にできるかが課題である。

## 別のコンパイラと制限演算の全件照合

コミット `bf728d706e5aa923c0c36b14307c7e4edd8d17eb` の検査を
Apple Clang 21 でも再生した。[前の照合](../2026-12-28-ninth/experiments.md)
と同じ `w=work/escape` のラッパー
`exec clang++ -fsanitize=undefined -fno-sanitize-recover=all "$@"`
を使った。ランクは保存済みのものを読む。

```sh
(ulimit -t 5200
 time CXX="$w/clang-ubsan" python3 -BS "$d/fork.py" --cross --cached-ranks "$t" \
    > "$v/ubsan.json" 2> "$v/ubsan.log")
cmp "$v/v8.json" "$v/ubsan.json"
cmp "$d/verification.json" "$v/ubsan.json"
```

3,583.72 + 29.77 秒、実時間 1 時間 1 分 2.50 秒、終了コード 0。
未定義動作の報告はなかった。出発時に 1,408,190 回、着地時に
322,271,141 回、目標の反転で 34,464,434 回、区画内の補間で
300,680,290 回、演算を別式と照合した。各段階の保留数と
[出力全体](verification.json)が GCC 版と一致した。
被覆の判定には同じ実装を使っている。
