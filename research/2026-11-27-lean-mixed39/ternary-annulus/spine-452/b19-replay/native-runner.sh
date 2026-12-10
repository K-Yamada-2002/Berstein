#!/usr/bin/env bash
set -euo pipefail
[[ $# == 4 && $1 == --run && $2 == */MemoStream.lean ]]
shift 2
exec "${MEMO_NATIVE:?Set MEMO_NATIVE to the compiled Lean MemoStream executable}" "$@"
