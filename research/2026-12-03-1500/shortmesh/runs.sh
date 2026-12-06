#!/bin/bash
export TIMEFORMAT=$'wall %3R\nuser %3U\nsys %3S'
S=131 T=1312,2131,313 F=1312,1313,2131,3131
run(){
 local tag=$1 a=$2 b=$3 lo=$4 hi=$5
 for d in 26 29 32 34;do
  printf 'depth %s\n' "$d"
  time nice -n 8 ./screen "$a" "$b" 111321 121331 "$lo" "$hi" 1000000000000 "$d" 2700000 || return $?
 done
}
run A-S "$S" "$S" 4373648142000 4373648169000 > A-S.log 2>&1 &
run A-F "$F" "$F" 4373648142000 4373648169000 > A-F.log 2>&1 &
run A-mixed "$S" "$F" 4373648142000 4373648169000 > A-mixed.log 2>&1 &
run B-T "$T" "$T" 4373644765000 4373644883000 > B-T.log 2>&1 &
run B-F "$F" "$F" 4373644765000 4373644883000 > B-F.log 2>&1 &
wait
