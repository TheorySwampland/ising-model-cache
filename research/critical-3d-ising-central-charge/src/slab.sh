#!/bin/sh
set -eu
mkdir -p data/slab
make build/slab
for meta in "32 8 128 24 4 32 8 3 2" "32 8 128 8 4 128 8 4 2" "32 8 128 4 4 512 8 6 2" "48 10 96 4 6 256 8 6 2" "64 10 96 3 8 256 8 6 2"; do
    set -- $meta
    seed=$((927361 + 1735*$1 + 239*$6 + $4 / 4))
    name="data/slab/l$1-b$7-i$6.csv"
    if [ -e "$name" ]; then continue; fi
    echo "$meta $seed"
    nice -n 12 build/slab "$1" "$2" "$3" "$4" 800 "$5" "$seed" "$6" "$7" "$8" "$9" > "$name.tmp"
    mv "$name.tmp" "$name"
done
