# 9 桁の核と部分区画の探索

2026-12-28。区間の基点は `8782414cf8349f60907d82435cc53de064c1cead`
に [7 履歴の変更](../2026-12-28-seventh/)
`13aab34242f1c741648c90419e492d545b851c5f` を加えたもの。
記録時の基点 `54606925a9691c0978ba00f60bc0844a90ebbb32`、
上流 `3d149dc34f94e67fee0bd2a9a51642a9ba8fd537` 固定。
ローカルの Python 3.12.2、GCC 14.2、C++17 `-O3` で探索した。
以下の探索プログラムは作業用。生成した制限は[数値のみのファイル](holes.txt)
とし、[本検査](shorter.py)は探索時の成功記録を引き継がない。

## 同点の解消と二つの方針

前回の同点を別々に追跡した。第 5 規則の始点に 30 を加え、
第 7 規則として、通常状態 6 から `132` と $C$ の先頭 9 桁と
`2` を続けて読むことを禁じると、両方を外せた。
`work/shorter` を `hw`、固定表の作業場所を `t` とする。

```sh
python3 -BS "$hw/probe.py"
python3 -BS "$hw/tie.py"
python3 -BS "$hw/judgement.py"
python3 -BS "$hw/limits.py" "$t"
python3 -BS "$hw/marks.py" "$t" 9
python3 -BS "$hw/different.py" "$t" 9
```

`limits` で残り 4 桁の幅の組が 35 件。`marks` 初回は残り 5 桁以上の
条件を満たさず停止し、[旧検査](../2026-12-28-escape/audit_landings.py)の
作業用コピーで `>= 5 for n` を `>= 4 for n` に変更した。
残り 4 桁には `lowres` の 4 段目を使った。

|方式|印と一律禁止の合計|残り 4 桁|ユーザー秒|システム秒|
|:--|--:|--:|--:|--:|
|`plan9`、8 と 27 の全てで $C$ の先頭 9 桁を禁じる|748,157|103,883|20.31|0.18|
|`separate`、7 規則で区別する|876,509|102,557|22.17|0.17|

いずれも CPU 上限 66 秒で完了。前者の SHA-256 は
`05865b21fe4ced4ab0681fcf726e4b0138b1db2358a893c8ed63d9ae53ffc6e8`。
後者は [landings.py](landings.py) の生成する入力と同じ。
第 6 規則の基本の末尾を保ち、実際には全履歴で核だけを避ける。
その際の高さ検査には核だけを用いる。第 7 規則には末尾の `2` を含める。

## 局所の試行

[7 番目の探索](../2026-12-28-seventh/experiments.md)から
`f,xw,yw,pw,sv` と 7 履歴を引き継いだ。`past` は以下の引数列。
`t/cxx` は SDK、リンカーと上のオプションを指定するラッパー。

```sh
past=("$t/chart" "$t/rows" "$t/bres" "$t/lowres" "$f/histories.txt" \
      "$xw/56" "$xw/ext1" "$xw/v18.txt" "$yw/short1" "$pw/via1.txt" "$sv/via27.txt")
"$t/cxx" "$hw/$bin.cpp" -o "$hw/$bin"
(ulimit -t "$cap"
 time TARGET="$hw/$target" "$hw/$bin" "${past[@]}" < "$hw/$plan" \
   > "$hw/$log.raw" 2> "$hw/$log.log")
```

`pm` は前回の局所処理で第 6 規則を持つ 259 件、`pm26` は同じ
`id,z,side,k` の `separate` での全 554 件。`hard9` は `r0` で
分割 32 の最初に残った 8 区画、17 件。`hard6,pm6` はそれぞれ
`hard9,pm26` の第 7 規則（番号 6）だけを使う。

|log|bin|plan|target|上限秒|ユーザー秒|システム秒|結果|
|:--|:--|:--|:--|--:|--:|--:|:--|
|old0|pilot|plan9|pm|140|138.74|1.94|分割 64 に 160 区画、中断|
|r0|side|separate|pm26|215|213.31|2.41|分割 32 に 162 区画、中断|
|q0|quick|separate|hard9|108|107.04|1.60|分割 64 のみ、3 区画目付近で中断|
|b0|fresh|separate|pm26|193|152.90|1.88|分割 32 のみ、30 区画保留|

最初の 3 件は終了コード 152。`b0` では下記の `a1small` を追加引数
として与えた。`side` は 64 ビットの印を使用。`fresh` では第 7 規則の
ために同じ履歴を二重登録する必要がないことを使い、条件を統合した。
以下、非空の保留を残した試行の終了コードは 1。これらは全て証明の未完了を表す。

## 着地制限の追加

初めは 8 番目のヘッダー `6 13` の下に新たな部分区画を追加した（`test`）。
`a0` は 36 件、`a1` は 86 件。最初の履歴と同じキーのものを除いて
`a1small` が 24 件。`start` は既存の 951 件とこの 24 件を合わせたもの。
以後は各行に履歴番号と追跡フラグを含め、全履歴の部分区画を同時に編集した
（`unified`）。さらに、着地制限自体の逆像で行き詰まった箇所を
出発点として追加の制限を求められるようにした（`late`）。

```sh
"$t/cxx" -I "$yw" -I "$xw" "$hw/$bin.cpp" -o "$hw/$bin"
(ulimit -t "$cap"
 time TARGET="$hw/$target" SCALE=1 RES=32 MAX=0 PART=1 CANDIDATE="$hw/$log" \
   HISTORY=0 WIDER=0 LEAVES="$leaves" META=0 UPTO="$upto" CALLS="$calls" CLIP=1024 \
   "$hw/$bin" "${past[@]}" "$hw/$start" < "$hw/separate" \
   > "$hw/$log.raw" 2> "$hw/$log.log")
```

|log|bin|start|target|leaves|upto|calls|上限秒|ユーザー秒|システム秒|対象中の該当数|編集|追跡|保留|
|:--|:--|:--|:--|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|
|a0|test|eight|hard6|7200|260|280|125|43.23|0.77|7|54|36|0|
|a1|test|a0|pm6|8800|350|420|230|153.99|1.92|32|82|86|0|
|b1|unified|start|b0t|9400|260|280|165|20.61|0.64|11|25|42|0|
|b3|late|b1|b2t|12700|420|490|310|154.54|1.74|62|412|239|3|
|b4|late|b3|b2t|32000|425|600|240|13.24|0.53|0|7|244|0|
|b6|late|b4|b5all|27600|475|590|255|90.03|1.21|170|301|476|0|
|c1|late|b6|c0all|26500|620|700|260|66.87|1.04|58|174|620|1|
|c2|late|c1|c0all|36000|885|940|240|36.44|0.66|0|98|710|0|

`b4,c2` では `BACK=1` を付けて追跡中の条件の逆像だけを再検査した。
`b0t` は `b0` の保留に対応する 30 件。`batch.py` は分割 32 での保留に
該当する行に、その際に用いた履歴の検査番号を付ける。`all` では
第 6 規則の各行に対し、続く番号についても 7 番までを挿入した。
`b2t` は 148 件、`b5t` は 60 件から 286 件へ、`c0t` は 74 件から
89 件へ展開した。`c2` の SHA-256 は
`c5bb59123e777273571e5f7b55334639e57a2e4c18600381d85e71765b778d18`。


## 候補の絞り込み

```sh
(ulimit -t "$cap"
 time SHORT=1 LIST="$hw/$log"list "$hw/run" "${past[@]}" "$hw/$start" \
   < "$hw/separate" > "$hw/$log.raw" 2> "$hw/$log.log")
python3 -BS "$hw/batch.py" "$log" "${log}t"
awk '{print; if($5==5)for(j=$6+1;j<=7;j++)print $1,$2,$3,$4,$5,j}' \
    "$hw/${log}t" > "$hw/${log}all"
```

`run` の候補段階では第 6,7 履歴と追跡中の条件は整数区画全体でも
部分区画と同じ経路で処理した。`SHORT=1` で分割 32 終了後に
11 区画以上の保留があれば終了。`focus` では分割 32 に到達した
印のうち制限を除いたものを `TARGET` とし、`BANS=1` で全ての
着地制限を再検査する。`force` では分割 64 だけを使い、指定した
制限と印だけを調べる。いずれも分割 32 より粗い段階を省略する。
`clean` は全区画の条件を分離して扱い、`SHORT` も `TARGET` も指定しない。

|log|bin|start|抽出|上限秒|ユーザー秒|システム秒|保留区画の推移|
|:--|:--|:--|:--|--:|--:|--:|:--|
|b2|run|b1|全件|1450|945.71|7.09|6,560 から分割 32 終了時に 121|
|b5|focus|b4|b2|345|228.74|2.94|1,061 から 59|
|c0|run|b6|全件|1550|1005.69|14.21|6,767, 3,918, 2,980, 1,836, 617, 449, 22|
|f0|force|b6|c0 の残り 80 件|360|37.40|1.16|22 から 15|
|c3|focus|c2|c0|555|222.37|3.17|1,101 から 0|
|c4|clean|c2|全件|1620|1051.90|9.78|6,833, 3,984, 3,037, 1,893, 637, 469, 0|

`c4` は実時間 17 分 59.69 秒、終了コード 0。生出力の SHA-256 は
`2742dfb4aa1f6bf344ffce97886e505b25e5167c048397c258ed24714f57d05b`。
各履歴のファイルからは最初の行だけを使い、`c2` の追跡フラグを
無視した。次のように [holes.txt](holes.txt) と照合できる。

```sh
sc=research/2026-12-28-shorter
awk '{print $1,$2,$3,$4,$5,$6,$7}' "$hw/c2" | diff -u "$sc/holes.txt" -
```

## 検査器での再計算

[ソース構成](sources.py)は探索用の選別、打ち切り、追跡フラグを含まない。
旧版から作成する両ソースと照合つきのソースに対し SHA-256 を確認する。
ヘッダーは [seventh.py](../2026-12-28-seventh/seventh.py) の `files()` の
各先頭行である。

```sh
python3 -BS "$sc/sources.py" "$hw"
python3 -BS "$sc/landings.py" "$t" "$hw/alarms" > "$hw/plan.json"
cmp "$hw/alarms" "$hw/separate"
python3 -BS "$sc/independent.py" "$t" "$hw/alarms" > "$hw/landing.json"
```

生成器は CPU 上限 80 秒、ユーザー 18.33 秒、システム 0.23 秒。
別計算は CPU 上限 100 秒、ユーザー 12.94 秒、システム 0.20 秒。
いずれも終了コード 0。順方向の比較だけの試行も、上の `separate` で
CPU 上限 55 秒、ユーザー 8.60 秒、システム 0.98 秒、終了コード 0。
高さは途中の簡約で以前の末尾条件を削除したため、簡約後の状態数の
期待値を 100 から 98 に訂正して再計算した。最大を与える辺は変わらなかった。

```sh
(ulimit -t 1720
 time CXX="$t/cxx" python3 -BS "$sc/shorter.py" --cached-ranks "$t" \
    > "$hw/gcc.json" 2> "$hw/gcc.log")
(ulimit -t 3180
 time CXX="$w/clang-ubsan" python3 -BS "$sc/shorter.py" --cross --cached-ranks "$t" \
    > "$hw/ubsan.json" 2> "$hw/ubsan.log")
diff -u "$hw/gcc.json" "$hw/ubsan.json"
```


両方とも終了コード 0。`w/clang-ubsan` は
`exec clang++ -fsanitize=undefined -fno-sanitize-recover=all "$@"`
（Apple Clang 21）を実行する。

|本検査|ユーザー秒|システム秒|実時間|
|:--|--:|--:|:--|
|GCC 14.2|1,188.36|10.99|20 分 13.44 秒|
|Clang 21 と `--cross`|2,383.04|28.17|41 分 28.26 秒|

Clang 版は入力した 7 履歴の全てについて、別に区画を符号化し、
整列した端点から残りを再構成した。[別計算](sources.py)の照合数は
出発時 505,435 回、着地時 92,581,821 回、目標の反転 4,818,008 回、
区画内の補間 61,453,800 回。未定義動作の報告なし。
[計算記録](verification.json)は両者でバイト単位で一致した。SHA-256 は
`02543da779d846cb68d2082536210f9dc4a72295059586b6a39ee98e8ba7e7e2`。
保留 6,833 区画から 0 までの推移も試行 `c4` から再計算した値と一致。

```sh
cmp "$sc/verification.json" "$hw/ubsan.json"
python3 -BS - "$sc" "$hw" <<'PY'
import sys,json
from pathlib import Path
sys.path.insert(0,sys.argv[1])
import shorter as sh
raw=json.loads((Path(sys.argv[2])/'c4.raw').read_text())
assert sh.d.plan.four.compact(dict(strategy=raw))['strategy']==json.loads(sh.RECEIPT.read_text())['proof']['strategy']
PY
time python3 -BS "$sc/shorter.py" --audit
```

最後の照合はユーザー 2.42 秒、システム 0.04 秒、終了コード 0。
次の課題は 8 と 27 で第 6 規則そのものを 9 桁に縮め、
同時に第 5 規則で核の直後の `2` だけを使えるかどうかである。
残り 4 桁での判定は既に使えるが、新しい禁止の下での逆像の
被覆はここでは検査していない。
