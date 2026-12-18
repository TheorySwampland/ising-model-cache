#!/bin/sh
set -eu
mkdir -p data/slab
make build/slab
for seed in 844072 933427; do
    name="data/slab/l32-b8-i128-$seed.csv"
    if [ -e "$name" ]; then continue; fi
    nice -n 14 build/slab 32 8 128 8 800 4 "$seed" 128 8 4 2 > "$name.tmp"
    mv "$name.tmp" "$name"
done
