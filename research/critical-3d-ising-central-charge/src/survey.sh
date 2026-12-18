#!/bin/sh
set -eu
mkdir -p data/survey
make build/pilot
for meta in "16 4 256 192 2" "24 5 192 128 3" "32 5 128 96 4" "48 5 96 64 6" "64 5 80 48 8"; do
    set -- $meta
    for start in 0 1; do
        seed=$((377523 + 1123 * $1 + 90261 * start))
        name="data/survey/l$1-$start.csv"
        if [ -e "$name" ]; then continue; fi
        echo "$meta $start $seed"
        nice -n 12 build/pilot "$1" "$2" "$3" "$4" 1000 "$5" "$seed" "$start" both > "$name.tmp"
        mv "$name.tmp" "$name"
    done
done
