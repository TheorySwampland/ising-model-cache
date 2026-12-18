#!/bin/sh
set -eu
mkdir -p data/distance
make build/distance
for start in 0 1; do
    for meta in "32 8 96 48 4" "48 10 120 24 6" "64 12 120 16 8" "80 12 96 8 10"; do
        set -- $meta
        seed=$((987321+7537*$1+82313*start))
        name="data/distance/l$1-$start.csv"
        if [ -e "$name" ]; then continue; fi
        echo "$meta $start $seed"
        nice -n 12 build/distance "$1" "$2" "$3" "$4" 1000 "$5" "$seed" "$start" 3 > "$name.tmp"
        mv "$name.tmp" "$name"
    done
done
