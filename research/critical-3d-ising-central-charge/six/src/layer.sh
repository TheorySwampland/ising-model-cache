#!/bin/sh
set -eu
id=${1:?chain index}
for profile in "32 4 48 64 8" "36 6 128 64 4" "48 8 256 64 2" "40 5 96 64 4"; do
    set -- $profile
    L=$1
    seed=$(( 11639353 + 16001*L + 401221*id + 2047*$2 ))
    output=six/data/layer-$L-$2-$3-$id.csv
    if test -s "$output"; then continue; fi
    echo "L=$L seed=$seed width=$2 inner=$3"
    nice -n 14 build/six/layer "$L" "$seed" 768 "$((L/8))" "$4" "$5" "$2" "$3" 4 >"$output.tmp"
    mv "$output.tmp" "$output"
done
