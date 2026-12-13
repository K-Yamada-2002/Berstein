# Codex の区間構成の統合（2026-12-13）

#81 で #66・#67 を取り込んだ後、#68–#78 の区間の証明と再現に必要な差分だけを選んだ。元の PR とコミットは変更していない。それぞれの検算器と入力の出典、具体的な禁止語、入口および非中心上界は区間台帳と `docs/method-changes.md` にある。4.52 を含む区間は両スペクトルで 4.343892032320643313 まで確認した。真の左端は決定しておらず、ここでの延長は Lean 形式化ではない。

## 再現

固定表の出力は元の JSON と比較する。メモリ競合を避けるため、特に大きな表は逐次に実行する。次のループは Bash で実行できる。

```bash
set -euo pipefail
python3 scripts/check_upstream.py
python3 -B research/2026-12-12-period12/selective.py | diff -u research/2026-12-12-period12/selective.json -
for d in 2026-12-12-keep3 2026-12-13-{eight-letter,palindrome13,palindrome11,ten-letter,nine-letter,two-periods,selective-pair,successor-ranges,reachable-covers}; do
  here=research/$d
  python3 -B "$here/verify.py" | diff -u "$here/verification.json" -
done
python3 -B research/2026-12-13-codex-integration/audit-registry.py
python3 -m unittest discover -s tests -v
python3 scripts/render_intervals.py --check
```

`audit-registry.py` は平方根を有理数で挟み、台帳の内向き丸めと 11 区間の重なりを別に検査する。証明書の検査を置き換えるものではない。

## 統合していないもの

#64・#65、およびこの区間に不要な密度・ギャップ幅・非有限型の議論は元の PR に残した。#77 と #78 の補助検算 `access.py`, `atlas.py`, `blocks.py`, `fiber.py` は元の出力との一致を確認した。これらが読み込む `moving-bands/verify.py`, `period12/near/verify.py`, `fiber-density/pressure.py` は依存ファイルとして収録した。独立した探索全体の再現は [元の作業ツリー](https://github.com/K-Yamada-2002/Berstein/tree/efb51a929c03c71fae419a16aa1c85601997d61c/research) を参照。これらの補助結果は 4.2 の内点性もギャップの存在も結論しない。
