# 7 履歴全てを同じ核にするまで

2026-12-28 UTC。探索は [前回](../2026-12-28-shorter/README.md)
`14463e2d61da4e478dee9f3e724f7e512ad4f987` から、
記録時の基点 `472208b4a9fc67fb21600b6a5cea92ca34e5f6bd`。
上流 `3d149dc34f94e67fee0bd2a9a51642a9ba8fd537` を維持。
ローカルの Python 3.12.2、GCC 14.2、C++17 `-O3` を用いた。
作業用の探索器から [数値のみの制限](holes.txt) を取り出し、
[本検査](ninth.py) で全件を最初から判定した。

## 前回の二つの方針のうち、全ての起動を扱う方

[前回の探索](../2026-12-28-shorter/experiments.md)の `plan9` に戻る。
第 5 規則の `21` を `2` にし、始点を 31 まで広げる。
第 6 規則は `113121123` の末尾に何が続いても避ける。
最大を与える語を `probe9.py` と `combined.py` 等で比較して選んだ。
`t` は固定表の場所、`cv=work/ninth`、`hw=work/shorter`、
`past` とその他の作業用ディレクトリ名は前回の記録と同じ。

```sh
python3 -BS "$cv/prepare.py"
(ulimit -t 68
 time python3 -BS "$cv/marks.py" "$t" 9 > "$cv/marks.log")
python3 -BS "$cv/prepare.py"
"$t/cxx" "$cv/focus.cpp" -o "$cv/focus"
"$t/cxx" -I "$yw" -I "$xw" "$cv/late.cpp" -o "$cv/late"
cp "$hw/batch.py" "$cv/batch.py"
awk '{$8=0;print}' "$hw/c2" > "$cv/start"
```

`marks` はユーザー 19.94 秒、システム 0.16 秒で 748,211 件。
`prepare` は前回の `c4.raw` から局所で検証した第 5,6,7 規則の印を取り、
後ろ二つの番号を統合して今回の入力にあるものを `hard` とした。
851 件のうち新第 6 規則が 799、第 5 規則が 52。
探索用 C++ では履歴の格納時だけ核に `1` を足していたので、
条件番号は 104 個の方式である。起動前の制限は履歴番号と
語の長さで書き出し、検証時は 9 桁の核をそのまま使う。
97 条件の通し番号に旧番号を流用していない。

## 局所検査と追加制限

以下は作業中のコマンドの形。`bin=focus` は直接局所 32 分割から、
`bin=clean` は本検査と同じ順序で試す。`SHORT=1` なら 64 分割に入る前に
10 区画より多く残るとその時点で打ち切る。`BANS=1` は
`TARGET` を指定しても全ての着地制限を検査対象に含める。

```sh
(ulimit -t "$cap"
 time SHORT=1 LIST="$cv/${log}list" TARGET="$cv/$target" BANS=1 \
   "$cv/$bin" "${past[@]}" "$cv/$start" < "$cv/plan9" \
   > "$cv/$log.raw" 2> "$cv/$log.log")
python3 -BS "$cv/batch.py" "$log" "${log}t"
awk '{print; if($5==5)for(j=$6+1;j<=7;j++)print $1,$2,$3,$4,$5,j}' \
    "$cv/${log}t" > "$cv/${log}all"
```

|log|bin|対象|制限|上限秒|ユーザー秒|システム秒|32 分割の前後の保留|追加探索の行数|
|:--|:--|:--|:--|--:|--:|--:|:--|--:|
|n0|focus|hard、BANS なし|start|430|248.92|6.48|826 → 111|111 → 590|
|n3|focus|n0list から制限を除く|n2|620|300.52|4.39|2,077 → 43|145 → 153|
|n5|clean|全件、TARGET なし|n4|1,680|1,093.79|15.69|803 → 97|169 → 397|
|n7|focus|n5list から制限を除く|n6|700|330.19|4.73|1,966 → 8|38 → 44|

いずれも保留を残して終了コード 1。`n5` の 16 分割での推移は
7,516 → 5,107 → 4,642 → 3,582 → 1,311 → 803。
`n7` は 64 分割でも 8 区画が残った。各段で残った印と履歴のうち、
第 6 規則については失敗した履歴以降を全て次に送る。

```sh
(ulimit -t "$cap"
 time TARGET="$cv/$target" SCALE=1 RES=32 MAX=0 PART=1 \
   CANDIDATE="$cv/$log" HISTORY=0 WIDER=0 LEAVES="$leaves" META=0 \
   UPTO="$upto" CALLS="$calls" CLIP=1024 \
   "$cv/$bin" "${past[@]}" "$cv/$start" < "$cv/plan9" \
   > "$cv/$log.raw" 2> "$cv/$log.log")
```

|log|bin|対象|制限|LEAVES|UPTO|CALLS|上限秒|ユーザー秒|システム秒|結果|
|:--|:--|:--|:--|--:|--:|--:|--:|--:|--:|:--|
|n1|late|n0all|start|26000|800|900|375|370.58|5.68|時間切れ|
|n2|known|more|n1|20000|1340|1550|460|103.28|2.37|164 行、40 警報、2,002 編集、1,292 呼出し|
|n4|known|n3all|n2|18000|1420|1640|395|40.15|0.97|153 行、39 警報、210 編集、163 呼出し|
|n6|known|n5all|n4|20000|1420|1640|460|126.52|2.42|397 行、207 警報、781 編集、580 呼出し|
|n8|known|n7all|n6|26000|620|720|160|9.63|0.71|44 行、11 警報、22 編集、22 呼出し|

`n1` は 434 行付近で中断（152）。その時点の出力は 2,162 行で
追跡対象 564 行。430 行を超えるものとそれ以前の未処理 4 行を
`more` で再開した。`known` は既に不足と分かった範囲を外向きに
丸め、探索中に再び訪れないようにした。`n2,n4,n6,n8` はそれぞれ
対象内で保留 0。これらの処理で得た範囲が十分かは全件検査で決まる。

```sh
python3 -BS "$cv/known.py"
"$t/cxx" -I "$yw" -I "$xw" "$cv/known.cpp" -o "$cv/known"
awk '/alarm.* end 0 / {print $2}' "$cv/n1.log" > "$cv/missed"
awk 'NR==FNR {a[$1]=1;next} (FNR in a || FNR>430)' \
    "$cv/missed" "$cv/n0all" > "$cv/more"
"$t/cxx" "$cv/clean.cpp" -o "$cv/clean"
awk '$5!=-2' "$cv/${previous}list" > "$cv/${log}nb"
awk '{$8=0;print}' "$cv/$start" > "$cv/next"
cut -d' ' -f1-7 "$cv/n8" > "$ci/holes.txt"
```

`n4,n6,n8` の入力の第 8 列（探索用フラグ）は直前の制限を
`next` に移す際に 0 とした。`n4` の 2,936 行のうち部分区画が 2,321、
`n8` の 3,464 行のうち全区画が 615。

## 再検査

`ci=research/2026-12-28-ninth`。`landings.py` の出力は `plan9` と
`cmp` で一致した。独立に作った順方向の照合器も単独実行した。

```sh
(ulimit -t 95
 time python3 -BS "$ci/landings.py" "$t" "$cv/alarms" > "$cv/first.json")
cmp "$cv/alarms" "$cv/plan9"
(ulimit -t 100
 time python3 -BS "$ci/independent.py" "$t" "$cv/alarms" > "$cv/bounds.json")
python3 -BS "$ci/sources.py" "$cv" --cross
"$t/cxx" "$cv/forward.cpp" -o "$cv/fwd"
```

順に 17.47 + 0.32 秒、12.36 + 0.37 秒。順方向はコンパイル
4.15 + 0.37 秒、実行 8.16 + 0.51 秒で 244,738,081 組一致。
入力は `past` の最初の 4 ファイル、次の 7 ファイル各々の先頭行、
`holes.txt` で、標準入力は `alarms`。

最初の全件検査では失敗箇所を記録する C++ の改行のエスケープに
誤りがあり、コンパイルで終了（36.32 + 1.28 秒）。修正して両方の
ソースを `-fsyntax-only` で検査した。以後の全件検査は以下。

```sh
(ulimit -t 2050
 time CXX="$t/cxx" python3 -BS "$ci/ninth.py" --cached-ranks "$t" \
    > "$cv/$log.json" 2> "$cv/$log.log")
```

`n9` は `n8` の制限（SHA-256
`bebb8614c902639c8bde80705d00f44f34264616f9233817cc30f0514b12c1f8`）を使い、
1,201.28 + 18.72 秒で保留 1、終了コード 1。行 862389、区画 178、
右腕の第 6 規則の既読 2 桁、履歴 6 で、行 832477 を通る旧手に不足があった。
`n10` でこの印を 7 履歴とも `known` に渡した。`n8` の第 8 列を
0 にした入力を使い、`LEAVES=26000 UPTO=855 CALLS=960`、
上限 250 秒、9.23 + 0.91 秒。1 警報、2 編集、2 呼出し、保留なし。

```sh
awk '{$8=0;print}' "$cv/n8" > "$cv/next"
awk '/^fail / {for(j=1;j<=7;j++) print $2,$3,$4,$5,$6,j}' \
    "$cv/n9.log" > "$cv/n9all"
# n10 は上記 known のコマンドを使う
cut -d' ' -f1-7 "$cv/n10" > "$ci/holes.txt"
```

履歴 6 の右腕で 1 桁読んだ条件で、行 832477、区画 33 に
$[377,401]/1024$ を加え、行 797508、区画 193 の $[42,49]/1024$ を
$[30,49]/1024$ に広げた。

`n11` は `n10` の 3,465 件（SHA-256
`7990477c62da558623045ea7061cc6cdff0b1555687f16f50f863b27c590116f`）
で本検査。上限 2,050 秒、1,330.61 + 23.83 秒。
最終保留 1、終了コード 1。同じ印の履歴 7 で、行 688450 に
着地する手が不足していた。`n12` は上の手順で `n9,n8` を
`n11,n10` に置き換え、上限 260 秒で 8.74 + 0.70 秒。
1 警報、1 編集、1 呼出し、保留なし。履歴の添字 6、左腕の
起動前の語を読む前に、行 688450、区画 28 の
$[0,47]/1024$ を除いた。

最後に `n13` として `n12` の先頭 7 列を抽出し、[3,466 件](holes.txt)
（SHA-256 `f7548f4b449a1fe6f3835e239f8e8c4aa4ff64375d2954808c4755e93cb99742`）
に対し同じ本検査を実行した。上限 2,050 秒、1,337.30 + 18.32 秒、
終了コード 0。7,706 区画から 5,297、4,830、3,771、1,306、801、
0 まで保留を減らした。64 分割は不要だった。
[記録](verification.json) を保存し、`--audit` でも照合した。

## 別のコンパイラと制限演算の照合

`w=work/escape` として [前の全件照合](../2026-12-28-shorter/experiments.md) と
同じラッパーを使った。中身は
`exec clang++ -fsanitize=undefined -fno-sanitize-recover=all "$@"`。
Apple Clang 21、CPU 上限 3,940 秒。

```sh
(ulimit -t 3940
 time CXX="$w/clang-ubsan" python3 -BS "$ci/ninth.py" --cross --cached-ranks "$t" \
    > "$cv/ubsan.json" 2> "$cv/ubsan.log")
cmp "$cv/n13.json" "$cv/ubsan.json"
cmp "$ci/verification.json" "$cv/ubsan.json"
```

2,909.45 + 44.01 秒、実時間 51 分 0.94 秒、終了コード 0。
未定義動作の報告はなかった。別式との比較を出発時 848,883 回、
着地時 240,711,045 回、目標の反転 16,016,303 回、
区画内の補間 173,821,120 回行った。
GCC 版との保留数の推移および [出力](verification.json) が一致し、
SHA-256 は `993d506aeace6ec29040330d3ddf46ce531956378e0c0f1cfbf1482c24471543`。
被覆の判定自体には同じ実装を使っている。

次に 別の 2 規則を加え、
状態 32 で末尾の 2 を条件にし、状態 19 では桁 1 で起動する場合を検討する。
