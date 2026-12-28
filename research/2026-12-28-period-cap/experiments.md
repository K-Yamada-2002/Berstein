# 周期への制限と 10 規則の検査

2026-12-28 UTC。開始時の基点は `b71f96352cbd7d58022f2f87efef59a9f05680fd`、
上流 `3d149dc34f94e67fee0bd2a9a51642a9ba8fd537` は固定。
以下の短い名前は探索用のローカルファイル。`w=work/run`、
`v=work/fork`、`o=work/period-cap`、`d=research/2026-12-28-period-cap`。
`t` と配列 `past` は[前回の検査](../2026-12-28-fork/experiments.md)と
同じ 4 表、7 履歴。Python 3.12.2、C++17、GCC 14.2 の `-O3`。

## 2 本の核

[閉路の全ての出現を一様に扱う試行](../2026-12-28-runs/README.md)と
[11 規則を試した記録](../2026-12-28-run/experiments.md)を参考に、
8 規則の極値の内側と外側に別々の条件を課した。
`routes.py` の `maxi` を使って次の 2 族の効果を見積もった。

```python
def x(n):
    return ((27,), "", ("1123" + "1323"*5)[:n], "")

def y(n):
    return (([32,33,17,30][(7-n)%4],), "", ("3231"*4 + "3211312")[-n:], "2")
```

$n=9,\ldots,15$ で両方の長さを同じにし、第 10 規則の後置桁
の有無、単独で周期を切る 4 通りの開始位相との比較をした。
CPU 上限 12 秒、2.88 + 0.03 秒。`progress.py` で短い核に
代わりの後置条件を課した比較も実施（上限 9 秒、2.11 + 0.02 秒）。
候補のうち次の 3 種を印の置換でも比較した。
列「上限」は丸めた候補の比較値である。

|入力|長さ $x,y$|上限の概算|全件|追加分|
|:---|---:|---|---:|---:|
|`p4`|9,9|4.311576607146089|1,259,464|372,190|
|`p5`|12,11|4.311576607154459|931,049|43,775|
|`p6`|13,11|4.311576607154474|923,910|36,636|

`p4` は `prof4.py`、後二つは両核とも長さ 10 から 17 について
`multiplan.py` で一括生成した後、使う 2 組だけを残した。
それぞれ上限 72 秒、23.37 + 0.22 秒と上限 78 秒、22.00 + 0.24 秒。
`assemble.py` は 0.40 + 0.03 秒と 0.38 + 0.03 秒。
`p6` は後で単独でも再生成し照合した。

```sh
python3 -BS "$w/prof4.py" "$t" "$w/p4" > "$w/profile4.json"
awk 'NR>13 && $5>=8' "$w/p4" > "$w/fresh4"
awk 'NR%27==1' "$w/fresh4" > "$w/s4a"
python3 -BS "$w/multiplan.py" "$t" "$w/all5" > "$w/all5.json"
python3 -BS "$w/assemble.py" 12 11 5
python3 -BS "$w/assemble.py" 13 11 6
```

## 部分検査

探索用 `aclean,aknown,afocus` は[8 規則の置換コード](../2026-12-28-fork/experiments.md)
と[短い核の試作](../2026-12-28-run/experiments.md)から、
第 6 規則だけを 7 履歴で扱う 10 規則版とした。
コンパイルは順に CPU 上限 72,25,32 秒、
3.47 + 0.15、3.65 + 0.28、3.69 + 0.31 秒。
`SHORT=1` では 32 分割の後で 10 区画を超えて残ると 64 分割を省く。
初めの制限は 8 規則の 4,009 件。`s5a` は `fresh5` の
0 始まりで 1 番目以降 7 件ごと。探索の基本形を示す。

```sh
(ulimit -t "$cap"
 time TARGET="$w/$target" SHORT=1 LIST="$w/$log"list \
    "$w/aclean" "${past[@]}" "$v/v7" < "$w/$plan" > "$w/$log.raw" 2> "$w/$log.log")
```

|試行|入力・対象|印|CPU 上限秒|CPU 秒|残った項目（規則 9,10）|
|---|---|---:|---:|---|---|
|`r37`|`p4,s4a`|13,785|188|171.49 + 1.51|12,42|
|`r38`|`p5,s5a`|6,254|155|35.70 + 0.74|4,0|
|`r39`|`p6,fresh6`|36,636|311|174.46 + 1.41|11,4|

`r38` だけ 64 分割まで実施した。`p6` は上限の改善は一番小さいが、
追加分を全て調べても、保留が 15 件だった。以後は `p6` を検査した。

## 着地制限の更新

`aknown` は保留区画の手の親に未解決部分の逆像を追加し、
新しい制限も同じ方式で調べる探索。`v7` から始めるときも含めて
第 8 列の再検査ビットを一旦 0 にする。末尾の 0 は通常、
第 6 規則の印の場合には 1 から 7 の履歴番号を与える。

```sh
awk '/^fail /{if($6==5){for(j=1;j<=7;j++) print $2,$3,$4,$5,$6,j}
              else print $2,$3,$4,$5,$6,0}' "$w/$prev.log" > "$w/$target"
awk '{$8=0;print}' "$start" > "$w/$init"
(ulimit -t "$cap"
 time TARGET="$w/$target" SCALE=1 RES=32 MAX=0 PART=1 CANDIDATE="$w/$log" \
    HISTORY=0 WIDER=0 LEAVES=26000 META=0 UPTO="$limit" CALLS="$calls" \
    CLIP=1024 DIGITS=14 "$w/aknown" "${past[@]}" "$w/$init" < "$w/p6" \
    > "$w/$log.raw" 2> "$w/$log.log")
```

* `r40` は `r39` の 15 件、`v7` から `UPTO=780 CALLS=1200`、
  上限 198 秒、30.13 + 0.60 秒。編集 32 回、検査 21 件、計 4,030 件。
* `r41` は `r40` で全 923,910 件を `aclean SHORT=1` で検査。
  上限 2,690 秒、1,730.28 + 11.75 秒、実時間 1,747.28 秒、
  終了値 1。5,734,587,978 語対、初期の保留 11,189 件。
  制限を合わせた区画数 9,538 から順に 6,206、5,675、4,541、
  1,428、940、99 へ。64 分割は省略。
* `r42` は保留 246 件から履歴を展開した 402 件。
  上限 680 秒、147.83 + 2.07 秒。警報 144 件、編集 598 回、
  新規・変更 455 件の局所検査を終え、合計 4,477 件。
* `r43` は `r41` の 32 分割で検査した区画にある印 1,094 件と
  `r42` の制限全てを合わせて再検査。CPU 上限 900 秒、
  548.00 + 5.70 秒、実時間 9 分 16.04 秒、終了値 1。
  2,865 区画中、32 分割後も 64 分割後も 6 区画保留だった。
  行と区画は `982361/12,1337926/148,1339134/153,1339135/153,1364368/44,1469991/110`。
* `r44` はその 6 区画にある制限 24 件から
  `UPTO=950 CALLS=1300` で再探索。上限 380 秒、11.51 + 0.52 秒。
  警報 8 件、編集 16 回、変更 15 件の局所検査を終え、計 4,486 件。

```sh
(ulimit -t 2690
 time SHORT=1 LIST="$w/r41list" "$w/aclean" "${past[@]}" "$w/r40" \
     < "$w/p6" > "$w/r41.raw" 2> "$w/r41.log")
awk 'FNR==NR {if($1=="checking")p[$2,$3]=1;next} FNR>13 && ($1,$2)in p {print}' \
   "$w/r41.log" "$w/p6" > "$w/cases41"
(ulimit -t 900
 time TARGET="$w/cases41" SHORT=1 BANS=1 LIST="$w/r43list" \
    "$w/afocus" "${past[@]}" "$w/r42" < "$w/p6" > "$w/r43.raw" 2> "$w/r43.log")
```

上の変更の局所検査は未変更の箇所を保証しない。制限を確定してから
全件を改めて検査する必要がある。

## 高さ、印、入口

`1aa70148da54e2a45755259753812da6a5c10b85` を基点に、
独立した規則引数を渡せるように 8 規則の `signals.py,separate.py,fork.py`
に既定値付き引数を加えた。8 規則の `fork.py --audit` は
2.26 + 0.03 秒、従来の `prepare` と `separate.audit` は
29.22 + 0.50 秒で印と着地の両記録に一致（上限 76 秒）。
[11 規則の未完記録](../2026-12-28-run/README.md)の照合は
同じ上限で 2.32 + 0.02 秒。

* 高さの二次体、禁止語への変換、両グラフの照合の予備検査。
  上限 8,7,7 秒、1.08 + 0.03、1.04 + 0.03、1.92 + 0.03 秒。
* [`make_plan`](period.py) と `previous.separate.audit` を単独で
  実行し、上限 86 秒、28.76 + 0.32 秒。`p6` とバイト単位で一致、
  1,495,423 回の反対側からの検査で必要な印 920,321 件全てを含む。
* `r40` での順方向検査はコンパイル 3.39 + 0.11 秒、検査
  8.01 + 0.42 秒、上限 32 秒。244,738,081 件一致。
* 入口検査では最初に同名の別モジュールを読み込んで失敗
  （上限 22 秒、6.02 + 0.11 秒）。修正後に 947 組のうち 3 番目から
  `p6` の印に触れるものがあった（上限 22 秒、6.37 + 0.13 秒）。
  [旧探索](../2026-12-28-fork/experiments.md#入口の交換)の
  `rgo.py` に `SIMPLE,p6,r42` を指定した探索で 963 組を得た。
  CPU 上限 35 秒、2.62 + 0.09 秒。前回と同じ最後の 2 組を足し、
  `entries` を実行、上限 22 秒、4.17 + 0.11 秒で通過。

```sh
python3 -BS "$o/rgo.py" 3.64 4.366462 16 close 1670 1e-13
(cat "$o/close"; tail -2 work/marked/r64all) | cut -d' ' -f3- > "$d/chain.txt"
```

## 全件検査

基点 `6ec17df16cbd47f31d03876b57eb8e7120d3ce72` で `r44` の
各行の先頭 7 欄を `holes.txt` として固定。二つの規則は `period.py`
の `EXTRA` に固定した。`$t/cxx` は SDK 指定付きの GCC 14.2 ラッパー。

```sh
set -eo pipefail
awk '{print $1,$2,$3,$4,$5,$6,$7}' "$w/r44" | diff -u "$d/holes.txt" -
(ulimit -t 2940
 time CXX="$t/cxx" python3 -BS "$d/period.py" --cached-ranks "$t" \
    > "$o/v10.json" 2> "$o/v10.log")
cmp "$o/v10.json" "$d/verification.json"
(ulimit -t 20; time python3 -BS "$d/period.py" --audit)
(ulimit -t 52; time python3 -BS "$d/entries.py" --cached-plan "$o/p6" > "$o/entryplan.json")
(ulimit -t 104; time python3 -BS "$d/entries.py" --cached-ranks "$t" > "$o/entryfromranks.json")
cmp "$o/entryfromranks.json" "$o/entryplan.json"
cmp "$o/entryfromranks.json" "$d/entrances.json"
```

* 全件は 1,890.27 + 16.40 CPU 秒、実時間 31 分 55.81 秒、
  終了コード 0。保留数は 9,875 から 6,541、6,010、4,876、
  1,450、962、0 となり、64 分割は不要だった。
  [記録](verification.json)の SHA-256 は
  `3c6e5fcde8185d700af26ed0e9c88bc0d1965da3cbc10b045cf44c2acba82d0c`。
  軽量照合は 2.39 + 0.02 秒。
* 入口の `entries` だけの追跡用実行（上限 22 秒、
  4.13 + 0.11 秒）で例外の行と語を確認。
  入口全体は印から 6.55 + 0.11 秒、ランクから 24.74 + 0.38 秒。
  [記録](entrances.json)の SHA-256 は
  `225b5d9ec45027c3c788bf96935085673756fbe22643aa0073a687196f8411a6`。
  残りの課題は、周期のごく端を調整するよりも大きな幅を得るため、
  短い核で保留になった箇所に別の手を供給することと、
  4.1 付近の別の言語で閉被覆を得ることである。

```sh
python3 scripts/check_upstream.py
python3 -m unittest discover -s tests -v
python3 scripts/render_intervals.py --check
```

3 検査とも成功し、上流は固定されたまま、既存の 64 テストは
7.287 秒で通過。公表用の登録と図には変更を加えていない。

## 制限演算を別の式で照合した再生

`e239700d2ec1c969a2eeb56bb4d05e23f3f6b215` の全件検査を
[8 規則で使ったラッパー](../2026-12-28-fork/experiments.md#別のコンパイラと制限演算の全件照合)
で再実行した。Apple Clang 21.0.0、`-fsanitize=undefined`、
`-fno-sanitize-recover=all`。保存したランクを使用した。

```sh
set -eo pipefail
(ulimit -t 5520
 time CXX="work/escape/clang-ubsan" python3 -BS "$d/period.py" --cross --cached-ranks "$t" \
    > "$o/ubsan.json" 2> "$o/ubsan.log")
cmp "$o/ubsan.json" "$d/verification.json"
shasum -a 256 "$o/ubsan.json"
```

3,969.99 + 24.58 CPU 秒、実時間 1 時間 6 分 48.40 秒、終了コード 0。
未定義動作の報告はなかった。別式との照合は出発時 1,722,851 回、
着地時 417,303,426 回、目標の反転 41,798,879 回、
区画内の補間 365,748,398 回。
各解像度の計算を始める直前の保留数が GCC 版と等しく、32 分割の
終了時に 0。[最終出力](verification.json)はバイト単位で一致した。
閉被覆の判定に使うコードは共通である。
