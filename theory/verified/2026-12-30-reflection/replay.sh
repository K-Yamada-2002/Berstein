#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
python3 -BS cycles_parity.py
python3 -BS checks.py | cmp - ends.txt
python3 -BS radicals.py
python3 -BS examples_check.py
