#!/bin/sh
set -eu
id=${1:?chain index}
for schedule in "48 8 0 4096 20" "64 8 0 4096 12" "48 12 1 16384 12"; do
    set -- $schedule
    seed=$(( 44877913 + 15877*$1 + 754877*id + 4871*$2 ))
    file=six/scale/range-$1-$2-$4-$id.csv
    test ! -s "$file" || continue
    echo "$file"
    nice -n 15 build/six/range "$1" "$2" "$3" "$4" "$5" "$seed" 10 1024 >"$file.tmp"
    mv "$file.tmp" "$file"
done
