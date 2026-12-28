# 二つの履歴の実行記録

2026-12-28 JST。基点 `dafa73c582528675f968a0e4647aa375523d80ce`。
上流 `3d149dc34f94e67fee0bd2a9a51642a9ba8fd537` 変更なし。
全てローカルの単一プロセス。予備計算は包含にも排除にも用いない。

## 出発点

[前回の予備探索](../2026-12-28-shift/experiments.md)の一時領域
`work/shift` の `expand`、`set85`、第 6 行の末尾を外した `0`、
および `plus`（`histories.txt` の並べ替え前）を利用した。
`d4` は `plus` の始点 6 を保ち、語を `1213` として各履歴長に 2 を加えたもの。
GCC 14.2、C++17、`-O3`、CPU 上限 95 秒。

```sh
j=work/shift
"$j/expand" "$INPUT/chart" "$INPUT/rows" "$INPUT/bres" "$INPUT/lowres" \
  "$j/set85" "$j/d4" 310 0 16 12 "$j/d4plus" < "$j/0"
```

第 6 行の着地 85 と既存の制限をずらした 70 を出発点に、
形 16 分割、桁数 12、引継ぎ打切り 4 で 6 件を追加して標本を通過。
うち 2 件は `195290:195` と `195878:174` で履歴長 2。
残りは履歴長 3。約 7.2 CPU 秒。候補を数値順に並べたものが
[長い方の 76 件](long.txt)。この試行は短い方を併用せず、
制限を追加しても既存の成功記録を保持する。

## 全件検査

本検査では成功記録を一度空にして、短い方と長い方を最初から同時に課した。
[前回と同じ 4 つの入力](../2026-12-28-shift/README.md#再現)で
`old.prepare` の `low=4.31177430`、`rules=three.RULES`、
`deleted=three.DELETE` により生成した `alarms` の SHA-256 は
前回と同じ
`309ea30d0a992413b766fa15bec3d4830fefd0c17631b3fa9c38cc5f3afaa4ce`。第 6 行の末尾を空にした別検算にも
`shift.landing_audit` を用いた。GCC 14.2、C++17、`-O3`、主検査の
CPU 上限 1,180 秒。`INPUT` に 4 入力と `alarms` を置く。

```sh
set -eo pipefail
d=research/2026-12-28-two-pasts
f=research/2026-12-28-shift
python3 -BS "$d/generate.py" > "$INPUT/main.cpp"
for file in "$d/forward.cpp" "$INPUT/main.cpp"; do
  "$CXX" -std=c++17 -O3 -I "$d" -I "$INPUT" "$file" -o "$INPUT/check"
  "$INPUT/check" "$INPUT/chart" "$INPUT/rows" "$INPUT/bres" "$INPUT/lowres" \
    "$f/histories.txt" "$d/long.txt" < "$INPUT/alarms"
done
```

順方向は全て一致。主検査は約 543 CPU 秒、3,284 区画から
994,809,491,220,126,13,0。`two.py` の `receipt` と `check` で
[記録](verification.json)を作成し、`--audit` も一致した。

Apple Clang 21.0.0 に `-fsanitize=undefined -fno-sanitize-recover=all`
を加えたラッパーを `CXX` として、CPU 上限 2,160 秒で
[全件再現手順](README.md#再現)の `--cached-ranks` を実行した。
主検査の最終区画は約 1,006 CPU 秒、全体の実時間は約 1,050 秒。
終了コード 0、GCC の記録とバイト単位で一致した。SHA-256 は
`851469039690cc240d487be2f5cbbe1eb9fc9ae75536960a58fb441e32a0fb17`。
同じ被覆ロジックでの再計算である。
