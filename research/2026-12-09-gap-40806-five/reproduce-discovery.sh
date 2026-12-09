#!/usr/bin/env bash
set -euo pipefail
g++ -std=c++17 -O3 -Wall -Wextra rival-mesh.cpp -o mesh
./mesh 4.08048 4.08054 4096 2000000 26 > discovery-4.08048.json
./mesh 4.08054 4.08070 12000 8000000 27 > discovery-4.08054.json
node independent.mjs gaps.tsv
# For original narrow brackets and extremal candidates (these are finder outputs):
# python3 search-ends.py g491 g501 g538 g623a g623b
# python3 wide-ends.py g491 g501 g538 g623a g623b
# python3 make-certificate.py
