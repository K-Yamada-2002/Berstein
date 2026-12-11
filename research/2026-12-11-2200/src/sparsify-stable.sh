#!/bin/bash
set -euo pipefail
for f in "$@";do
 [[ -f "$f" && ! -L "$f" ]]||continue
 old=$(du -B1 "$f" | cut -f1)
 if [[ "$old" -lt 20000000 ]];then continue;fi
 cp --reflink=never --sparse=always --preserve=timestamps "$f" "$f.sparsify"
 cmp "$f" "$f.sparsify"
 mv -f "$f.sparsify" "$f"
 echo "$f $old $(du -B1 "$f" | cut -f1)"
done
