#!/usr/bin/env bash
set -euo pipefail
cd -- "$(dirname -- "$0")"
B=(1313 21312 311131213 312131113 3131 131212131)
Y=("${B[@]}" 3121213 21212)
python3 -B exact-thickness-obstruction.py
python3 -B exact-thickness-independent.py
python3 -B middle-guard-exact.py
python3 -B sharp-cap.py "${B[@]}" 131212 212131
python3 -B sharp-cap.py "${B[@]}" 131113 311131
python3 -B sharp-cap.py "${B[@]}" 121213 312121
python3 -B sharp-cap.py 11131 13111 1312 1313 2131 3131
python3 -B sharp-cap.py 1113111 1312 1313 2131 3131
python3 -B outer/exact-general.py 11133/12132 4.373209263804 4.373215333222 "${Y[@]}"
python3 -B outer/exact-general.py 11133/12133 4.373290621739 4.373290942430 "${Y[@]}"
python3 -B outer/find-witness.py 11133/12133 4.373209264 4.373215333 "${Y[@]}"
python3 -B outer/find-witness.py 11133/12132 4.373290621739 4.373290942430 "${Y[@]}"
