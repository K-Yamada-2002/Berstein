#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")/.."
sha256sum -c or14/final.sha256
./audit-demand-independent or14/next.rows or15-primary/wanted or15-primary/targets or15-primary/roots.targets \
 conditional-per-parent conditional-alt or14/final-raw or13/final-raw or12/repair or11/final-raw or10/final-raw \
 bank9/9 bank9/8 bank9/7 bank9/6 bank9/5 bank9/4 bank9/3 bank9/2 bank9/1
