# 状態 27 に入る 3 本の辺

2026-12-28。探索開始時は `c3187ef868057f8d2bb41b63c343b5534b7efede` と
[6 履歴の変更](../2026-12-28-parts/README.md)を合わせて使用した。
後者を含む基点は `8782414cf8349f60907d82435cc53de064c1cead`、
上流は `3d149dc34f94e67fee0bd2a9a51642a9ba8fd537`。
ローカルの Python 3.12.2、GCC 14.2、C++17 `-O3` を使用した。

## 候補の作成

[前回の部分区画探索](../2026-12-28-parts/experiments.md#狭い禁止区間を保つ)
に次の変更を施した作業用プログラムを使用した。
6 履歴の末尾状態は 8 で、新たに加えた 7 番目の末尾は 27。
6,7 番目は部分区画を読む。編集は 7 番目だけとし、初期ファイル
`empty` の中身は `18,19,20 3` のみ。
[前回の全件検査](../2026-12-28-parts/experiments.md#327-条件での全件検査)
の生出力 `add2.raw` の 3 回の局所検査で解消したうち、核 $C$ の
起動を監視する第 6 行（0 始まりで 5）の印だけを用いた。
順に 144, 103, 12 件の `id z side k 5` を連結した `all` と、
212 番目からの末尾 48 件を使う `tail` を作った。
`all` の SHA-256 は `7b52b5715c76ee25c16e4eb8ae3a796b105a4e7a96cf8314ad7ed0653962ddcb`。

`t` は固定表の作業ディレクトリ、`f=research/2026-12-28-shift`、
`xw=work/detours`、`yw=work/prefixes`、`pw=work/parts`、`sv=work/seventh`。
`t/cxx` は上の設定で SDK とリンカーを指定するコンパイラのラッパー。
初回のコンパイルで `finer.hpp` の場所が不足し、インクルード先を追加した。
試行は次の形式で行った。

```sh
"$t/cxx" -I "$yw" -I "$xw" "$sv/try.cpp" -o "$sv/try"
(
  ulimit -t "$limit"
  time TARGET="$sv/$target" SCALE=1 RES=32 MAX=0 PART=1 CANDIDATE="$sv/$log" \
    HISTORY=0 WIDER=0 LEAVES="$leaves" META=0 UPTO="$upto" CALLS="$calls" CLIP=1024 \
    "$sv/try" "$t/chart" "$t/rows" "$t/bres" "$t/lowres" "$f/histories.txt" \
    "$xw/56" "$xw/ext1" "$xw/v18.txt" "$yw/short1" "$pw/via1.txt" "$sv/$start" \
    < "$xw/both" > "$sv/$log.b" 2> "$sv/$log.log"
)
```

|log|start|target|upto|calls|leaves|CPU 上限（秒）|結果|
|:--|:--|:--|--:|--:|--:|--:|:--|
|s0|empty|all|140|150|5400|88|212 件目付近で中断、34 条件|
|s1|s0|tail|200|205|7000|116|6 件に対応、64 回編集、77 回検査、74 条件|
|s2|s1|all|205|325|12800|175|2 件に対応、5 回編集、77 回検査、77 条件|

`s0` は終了コード 152、ユーザー 86.86 秒、システム 1.71 秒。
個別にも葉数で中断したものがある。`s1,s2` は終了コード 0、
それぞれユーザー 31.03 秒、84.70 秒、システム 0.94 秒、1.60 秒、
探索内の未解消はいずれも 0。部分集合だけの試行であり、途中の判断も
再利用する。ここまでの試行からは包含も不可能性も結論しない。
`s2` をそのまま [via27.txt](via27.txt) とした。

## 全件検査

[ソースの構成](source.py)に渡す 6 履歴の被覆検査器と順方向検査器は
SHA-256 の照合を行う。生成された 7 履歴の 2 ファイルも
[再生器](seventh.py)でハッシュを照合した。作業用の `source.py`
にあった作業ディレクトリ用の探索箇所は記録に際して取り除いた。
生成する両ソースは同一。探索での成功記録は引き継がない。

```sh
python3 -BS "$sv/source.py"
"$t/cxx" "$sv/forward.cpp" -o "$sv/forward"
"$t/cxx" "$sv/main.cpp" -o "$sv/main"
check_paths() {
  time "$sv/$program" "$t/chart" "$t/rows" "$t/bres" "$t/lowres" "$f/histories.txt" \
    "$xw/56" "$xw/ext1" "$xw/v18.txt" "$yw/short1" "$pw/via1.txt" "$sv/$candidate" \
    < "$xw/both"
}
program=forward candidate=empty
check_paths > "$sv/forward.json"
program=main candidate=s2
(ulimit -t 1150; check_paths > "$sv/s2all.raw" 2> "$sv/s2all.log")
```

前者は履歴の定義だけを使うため、着地条件の追加前に検査した。
終了コード 0、ユーザー 9.49 秒、システム 0.48 秒。
後者は終了コード 0、ユーザー 867.19 秒、システム 7.10 秒、
実時間 14 分 42.95 秒、最終保留 0。生出力の SHA-256 は
`29c51f76b50ca9bafa986dbf38fc705896e23b089e070a71e33e6c969db232f6`。

入力と印は `seventh.py` を `p` として
`p.d.old.prepare(root,t,low=p.LOW,rules=p.d.RULES,deleted=p.d.three.DELETE)`、
`p.d.landing_audit(root)` で再生。印を `xw/both` とバイト単位で比較し、
`p.files()` の 7 入力と C++ ソースも照合してから
`p.receipt` と `p.check` で全てをまとめた。
[再現手順](README.md#再現)は前処理から後処理までを一度に行う。

## 2 ファイルの部分区画の検算

Apple Clang 21 で未定義動作検出を有効にした。
`w/clang-ubsan` は `exec clang++ -fsanitize=undefined -fno-sanitize-recover=all "$@"`
を実行する。

```sh
ulimit -t 2560
time CXX="$w/clang-ubsan" python3 -BS "$sv/seventh.py" --cross --cached-ranks "$t" > "$sv/ubsan.json" 2> "$sv/ubsan.log"
diff -u "$sv/verification.json" "$sv/ubsan.json"
```

終了コード 0、ユーザー 1675.30 秒、システム 12.25 秒、
実時間 28 分 23.22 秒。2 ファイルを別々の履歴番号から読み、
全ての部分区画と照合した。[別計算](source.py)で出発時の残り
172,073 回、着地時の残り 54,895,621 回、目標の反転 3,015,802 回、
元の区画内部の補間 32,921,366 回を照合して一致した。
検出報告はなく、通常の [GCC の記録](verification.json) と
バイト単位で一致。SHA-256 は
`ca847217823e9795b57d7cd2089e8dae176d787ac8efd618fd1d4d18e3e92dfe`。
閉被覆自体の実装は共有している。

次の課題は最大値を与える 2 本の経路を同時に抑えること。
一方は `113121123` の直後が `2` の場合を扱う必要があり、
その 9 桁を核にすると残り 4 桁での着地にも注意が要る。
