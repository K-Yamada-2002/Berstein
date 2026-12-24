#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
python3 -B trie_audit.py x-bans.json x-full-m3-.04.graph | diff -u x-full-audit.json -
python3 -B symmetry_exact.py toy.graph toy-sym.sym.closed toy-sym.proof toy-sym.inverse --affine-toy --mirror-ordinary | diff -u toy-sym.mirror-audit.json -
if python3 -B symmetry_exact.py toy.graph toy-sym.bad.closed toy-sym.proof toy-sym.inverse --affine-toy >/dev/null 2>&1; then
 echo 'ERROR: missing canonical row accepted' >&2;exit 1
fi
python3 -B symmetry_sample.py x-full-m3-.04.graph sym-local-sample.json
