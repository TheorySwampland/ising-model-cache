#!/bin/sh
set -eu
id=${1:?chain index}
for schedule in "32 8 0 4096 32" "40 10 1 4096 24" "48 12 1 4096 24" "64 16 2 4096 16"; do
    set -- $schedule
    seed=$(( 23354031 + 28901*$1 + 754877*id ))
    file=six/scale/range-$1-$2-$4-$id.csv
    test ! -s "$file" || continue
    echo "$file"
    nice -n 14 build/six/range "$1" "$2" "$3" "$4" "$5" "$seed" 10 768 > "$file.tmp"
    mv "$file.tmp" "$file"
done
