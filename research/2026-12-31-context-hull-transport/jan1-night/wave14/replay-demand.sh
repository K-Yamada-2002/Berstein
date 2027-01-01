#!/usr/bin/env bash
set -euo pipefail
# Run from the B7 workdir after restoring full bank9 and waves 10--13.
sha256sum -c or13/final.sha256
./root-repair-mmap or13/next.rows 208 or14/roots.targets or14/wanted or14/targets \
  conditional-per-parent conditional-alt or13/final-raw or12/repair or11/final-raw or10/final-raw \
  bank9/9 bank9/8 bank9/7 bank9/6 bank9/5 bank9/4 bank9/3 bank9/2 bank9/1
