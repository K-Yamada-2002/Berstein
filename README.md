# Berstein
Finding intervals in M \cap [4.1, 4.52]

Berstein 予想の区間 **[4.1, 4.52]** の中で、Markov スペクトラム `M` に含まれる区間を少しずつ広げる研究用リポジトリです。

![区間と禁止語集合の記録](docs/intervals.svg)

現在の初期記録は **[4.51104888, 4.52] ⊂ M**、禁止語集合 **{31313, 13131}**。
これは数直線の **右端側** です。日付 2026-10-15 は上流に結果が記録された日です。
上流では `L ∩ M` への包含も示しています。このリポジトリの初期作成時に完全な証明検証を再実行したわけではないため、図は **upstream-reported（橙）** としています。
未着色部分は未分類であり、`M` に入らないという意味ではありません。

## 既存資源をそのまま使う

[`verify-freiman-constant`](https://github.com/K-Yamada-2002/verify-freiman-constant) を、
コミット `3d149dc34f94e67fee0bd2a9a51642a9ba8fd537` に固定した **Git submodule** として `upstream/` に保持します。
証明書の大きなバイナリも含め、元リポジトリの全ファイルを変更せず利用できます。
上流を勝手に追従しないので、修論用リポジトリには影響しません。

```sh
git clone --recurse-submodules https://github.com/K-Yamada-2002/Berstein.git
cd Berstein
# 通常の clone をした場合はこちらだけ追加
git submodule update --init upstream
python3 scripts/check_upstream.py
```

上流の旧 `Berstein/` は現在 **`Markov_interior/old/`** です。

| 資源 | 場所 | 用途 |
|---|---|---|
| 完全な区間検証器・固定証明書 | `upstream/Markov_interior/old/` | 初期記録の根拠、探索の基準 |
| 新形式 V2 generator | `upstream/Markov_interior/prepare.py` | 未接続の新形式。完全な検証器と混同しない |
| Freiman の検証・探索 | `upstream/Freiman/` | 後続被覆・正確算術・独立監査を再利用 |
| 解析的論証 | `upstream/Markov_interior/old/PROOF.md`, `upstream/doc/` | 無限連分数・非中心上界等 |
| 既存 Lean | `upstream/Lean/` | 元の区間の形式化。拡張区間の形式化ではない |

上流 README の古いパスは次のコマンドで読み替えてください。

```sh
mkdir -p work
# SageMath + C++17 が必要。全証明を再検証する。
sage -python -B upstream/Markov_interior/old/verify.py --independent --output work/baseline.json
# Freiman は Python 標準ライブラリ + C++17（Sage 不要）
python3 -B -S upstream/Freiman/verify.py --independent --output work/freiman.json
```

`--tables-only` の成功や削除探索の非空な結果だけでは、区間包含は証明できません。
根の全被覆・全非中心位置の上界・無限過程の論証まで確認します。
新しい禁止語集合には既存の解析的論証が適用できるかも別途確認します。

## 図を更新する

1. `data/intervals.json` に厳密な端点（十進文字列または有理数文字列）、禁止語集合、日付、証拠の出典を追加。
2. 完全な検証を終えた新結果のみ `status: "verified"` とし、`verification` に `report_path`, `command`, `date`, `code_commit` を記録。候補は図には入れず `research/` に保存。
3. `python3 scripts/render_intervals.py` で **SVG を再生成**。画像を手で塗り足す必要はありません。
4. `python3 -m unittest discover -s tests -v` と `python3 scripts/render_intervals.py --check` を実行。

スクリプトは Python 標準ライブラリだけで動きます。SVG は端点から決定的に生成され、重なる区間の長さは二重計上しません。既存結果の書換え・撤回は出典と理由を残してください。

## 探索・変更方針

- 元リポジトリは読み取り専用。作業はこのリポジトリで行う。
- 禁止語の追加などの軽微な変更・検証済み結果・図の更新は `main` にコミット可能。
- 新しい手法、証明器の意味を変える変更などは issue または **draft PR** に分ける。
- 計算条件・上流コミット・実行コマンド・終了状態・未完了の問いを `research/` に保存し、同じ探索を繰り返さない。
- 上流 submodule 内の変更を元リポジトリに push しない。小変更は `patches/` のパッチ、または明示的な派生コピーとしてこのリポジトリで追跡する。
- 有料計算・大規模計算・自動デプロイは行わない。探索の失敗を数学的非存在と解釈しない。

日次等の定期実行は dot のスケジュールで管理します。本リポジトリには自動課金や無制限の GitHub Actions ワークフローを含めていません。

## 出典と初期検証

- [2026-10-15 の結果記録](https://github.com/K-Yamada-2002/verify-freiman-constant/blob/32bb8505435c58c2380c668ad67da9a1c97312eb/Berstein/README.md)
- [固定版の解析的証明](https://github.com/K-Yamada-2002/verify-freiman-constant/blob/3d149dc34f94e67fee0bd2a9a51642a9ba8fd537/Markov_interior/old/PROOF.md)
- [初期作成時の検証範囲](research/bootstrap.md)

上流は MIT License。`LICENSE` は原文を保持しています。
