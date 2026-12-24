#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
python3 -B full_clock.py x-bans.json "$tmp/x-full-m3-.04.graph" --cap .04 --memory 3 --depth 2
cmp "$tmp/x-full-m3-.04.graph" x-full-m3-.04.graph
cmp "$tmp/x-full-m3-.04.graph.json" x-full-m3-.04.graph.json
python3 -B trie_audit.py x-bans.json x-full-m3-.04.graph | diff -u x-full-audit.json -
python3 -B full_clock_language_audit.py x-bans.json x-full-m3-.04.graph | diff -u x-full-language.json -
