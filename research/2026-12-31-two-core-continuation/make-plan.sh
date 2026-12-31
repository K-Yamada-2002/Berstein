#!/bin/bash
set -eo pipefail
sha256sum new-flags.txt
{ head -1 ../e11/alarms; echo 2; echo '8 8 11 13 22 27 30 31 33 2 11312112 -'; echo '4 7 18 19 20 1 21311231 -'; wc -l <new-flags.txt; LC_ALL=C sort -n -k1,1 -k2,2 -k3,3 -k4,4 -k5,5 new-flags.txt; } > pair.plan
sha256sum pair.plan
