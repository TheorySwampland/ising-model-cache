#!/bin/sh
# Run from the root of the numerical unit. A separate seed per size and chain.
set -eu
id=${1:?supply a numeric chain identifier}
for profile in "24 96 96 6" "32 96 64 8" "48 96 48 12" "64 80 32 12" "96 64 24 12" "128 64 16 16"; do
    set -- $profile
    L=$1
    seed=$(( 15913451 + 13207*L + 499979*id ))
    output=tetrahedron/data/l$L-$id.csv
    if test -s "$output"; then continue; fi
    echo "L=$L seed=$seed"
    nice -n 14 build/tetrahedron/measure "$L" "$seed" 640 "$((L/8))" "$2" "$3" "$4" >"$output.tmp"
    mv "$output.tmp" "$output"
done
