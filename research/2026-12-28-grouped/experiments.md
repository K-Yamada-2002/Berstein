# 状態 5 と 6 をまとめるまでの記録

2026-12-28 JST。予備探索の基点 `dafa73c582528675f968a0e4647aa375523d80ce`、
本検査の基点 `1c682d82749c0498c274cea23d71f9a8bb4a432a`。
上流 `3d149dc34f94e67fee0bd2a9a51642a9ba8fd537` 固定。
各検査はローカル、単一プロセス。以下の試行での未解決は候補の排除を意味しない。

## 予備探索

[履歴の追加試行](../2026-12-28-two-pasts/experiments.md)の
`work/shift` の一時検査器で、履歴条件を一つずつ変えた。
第 6 行で末尾を全て外した `0` と `set85` を共通に使った。
`INPUT` に 4 入力を置き、GCC 14.2 で C++17 `-O3` を使用。

```sh
j=work/shift
"$j/expand" "$INPUT/chart" "$INPUT/rows" "$INPUT/bres" "$INPUT/lowres" \
  "$j/set85" "$j/$seed" "$max" 0 16 12 "$j/$out" < "$j/0"
```

始点と語をヘッダーに置き、従来の 76 件の履歴長を語長の差だけずらした。
最後の試行だけ短い方の 70 件を用いた。形 16 分割、合計 12 桁、
引継ぎ打切り 4。下表は全件の検査に進む前の探索であり、
禁止の追加後も成功記録を保持した。

|入力|ヘッダー|上限件数|追加|未解決|CPU 秒|
|---|---|---:|---:|---:|---:|
|d4five|`5 1213`|310|0|0|7.22|
|v7|`7 213`|220|10|7|7.87|
|v4|`4 1213`|220|23|10|8.20|
|v4s1|`1 21213`|220|41|1|8.46|
|v4s2|`2 21213`|220|33|0|8.50|
|v4s3|`3 21213`|220|30|0|8.01|
|v5|`5 13`|220|6|9|8.22|

第 5 行の始点に 22 を加える試行では、前の短い履歴だけの検査で
第 4 段以降に解消した、第 5 行を含む 31 区画を選んだ。
`work/two-pasts/pilot.py` は二つの履歴を課す版の検査箇所を
この区画に絞り、計 91 印を調べた。長い履歴はまだ 6 だけから始めた。
CPU 上限 60 秒、約 34.3 CPU 秒で終了。

```sh
f=research/2026-12-28-shift
d=research/2026-12-28-two-pasts
w=work/two-pasts
"$w/pilot" "$INPUT/chart" "$INPUT/rows" "$INPUT/bres" "$INPUT/lowres" \
  "$f/histories.txt" "$d/long.txt" "$w/few5" < "$w/s22"
```

保留印 80 件。着地全域で `16,8,6`、`16,12,5`、`16,12,4`、
局所で `16,12,4`、`32,14,4` の順に残り 31, 31, 12, 4, 1。
前回も最後の段で初めて解消した `1370777:164` が残った。
両変更を同時に課す全件検査に進んだ。

## 本検査

`grouped.py` の `sources()` が返す `main.cpp` と `forward.cpp`、
[ヘッダー](grouped.hpp)を使う。`old.prepare` に
`low=4.31177286`、`rules=RULES`、`deleted=three.DELETE` を渡して
生成した `alarms` は、上記の `s22` とバイト単位で一致した。
SHA-256 は `2ca0bbc0a391d8ce16e681bed65897dfe2d1e9be815d5c16d04518411d6d9de4`。
`shift.landing_audit` で、末尾を外して必要になる印も再計算した。
本検査の開始時に予備探索での成功記録は一切用いない。

```sh
set -eo pipefail
e=research/2026-12-28-grouped
for file in forward main; do
  "$CXX" -std=c++17 -O3 -I "$e" -I "$d" "$INPUT/$file.cpp" -o "$INPUT/check"
  "$INPUT/check" "$INPUT/chart" "$INPUT/rows" "$INPUT/bres" "$INPUT/lowres" \
    "$f/histories.txt" "$d/long.txt" < "$INPUT/alarms"
done
```

GCC 14.2、主検査の CPU 上限 1,120 秒。約 560 CPU 秒で最終区画に到達し、
未解決 0、終了コード 0。高さの最大候補を従来の $\mathbb Q(\sqrt{10})$
だけで計算する試みは一方の周期の判別式が 165 なので中止した。
[各腕を対応する二次体で評価する版](grouped.py)で両方を照合し、
`receipt` と `check` で[記録](verification.json)を得た。

Apple Clang 21.0.0 の `-fsanitize=undefined -fno-sanitize-recover=all`
つきラッパーを `CXX` に指定し、CPU 上限 2,020 秒で
[全件再現手順](README.md#再現)の `--cached-ranks` を実行した。
主検査の最終区画は約 1,063 CPU 秒、全体の実時間は約 1,128 秒。
終了コード 0、GCC の出力とバイト単位で一致した。
SHA-256 は `7c35b1874fa986b8ada4f93390c9f9d89671db1886ac6b21471d404e03926793`。
両コンパイラで閉被覆の検査コードは共通である。
