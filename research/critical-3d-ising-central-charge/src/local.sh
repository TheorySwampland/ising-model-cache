#!/bin/sh
set -eu
mkdir -p data/local
make build/benchmark
for seed in 5670981 7619880; do
    name="data/local/l32-$seed.csv"
    if [ -e "$name" ]; then continue; fi
    nice -n 12 build/benchmark 32 8 160 64 1000 4 "$seed" star > "$name.tmp"
    mv "$name.tmp" "$name"
done
