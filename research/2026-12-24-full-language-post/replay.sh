#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
for item in 3-.04 4-.02; do
 m=${item%-*}; c=${item#*-};f=x-post-$item
 python3 -B full_clock_post.py x-bans.json "$tmp/$f.graph" --memory "$m" --cap "$c" --partial-cap .04
 cmp "$tmp/$f.graph" "$f.graph"
 cmp "$tmp/$f.graph.json" "$f.graph.json"
 python3 -B trie_audit.py x-bans.json "$f.graph" | diff -u "$f.raw.json" -
 python3 -B full_clock_language_audit.py x-bans.json "$f.graph" | diff -u "$f.language.json" -
done
