#!/bin/sh
# Independent check on twice the side length. Keep the same lattice operator.
set -eu
id=${1:?chain index}
for profile in "96 4 64 48 2" "96 6 160 48 2"; do
    set -- $profile
    L=$1
    seed=$(( 61473763 + 16001*L + 200033*id + 3061*$2 ))
    name=large
    if test "$id" -ge 2; then
        # Independent split-chain check of the well-resolved n=4 measurement.
        test "$2" -eq 4 || continue
        name=holdout
    fi
    output=six/data/$name-$L-$2-$3-$id.csv
    if test -s "$output"; then continue; fi
    echo "L=$L seed=$seed width=$2 inner=$3"
    nice -n 16 build/six/layer "$L" "$seed" 1024 "$((L/8))" "$4" "$5" "$2" "$3" 8 >"$output.tmp"
    mv "$output.tmp" "$output"
done
