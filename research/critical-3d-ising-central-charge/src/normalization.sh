#!/bin/sh
set -eu
mkdir -p data/normalization
make build/normalization
for start in 0 1; do
    for meta in "64 160 32 8" "48 128 48 6" "80 96 20 10"; do
        set -- $meta
        name="data/normalization/l$1-$start.csv"
        if [ -e "$name" ]; then continue; fi
        seed=$((5987513 + 284*$1 + 17137*start))
        echo "$meta $seed"
        nice -n 15 build/normalization "$1" "$2" "$3" 1024 "$4" "$seed" > "$name.tmp"
        mv "$name.tmp" "$name"
    done
done
