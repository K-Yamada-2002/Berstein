#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")/.."
sha256sum -c or14/final.sha256
./root-repair-mmap or14/next.rows 208 or15/roots.targets or15/wanted or15/targets \
 conditional-per-parent conditional-alt or14/final-raw or13/final-raw or12/repair or11/final-raw or10/final-raw \
 bank9/9 bank9/8 bank9/7 bank9/6 bank9/5 bank9/4 bank9/3 bank9/2 bank9/1
