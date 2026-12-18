#!/bin/sh
set -eu
id=${1:?chain index}
for profile in "24 96 64 6" "32 128 64 8" "48 96 48 8"; do
    set -- $profile
    L=$1
    seed=$(( 9194593 + 13007*L + 500009*id ))
    output=six/data/local-$L-$id.csv
    if test -s "$output"; then continue; fi
    echo "L=$L seed=$seed"
    nice -n 14 build/six/measure "$L" "$seed" 768 "$((L/8))" "$2" "$3" "$4" >"$output.tmp"
    mv "$output.tmp" "$output"
done
