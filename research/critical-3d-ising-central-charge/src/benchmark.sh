#!/bin/sh
set -eu
mkdir -p data/benchmark
make build/benchmark
for seed in 807711 809842; do
    name="data/benchmark/l32-$seed.csv"
    if [ -e "$name" ]; then continue; fi
    nice -n 12 build/benchmark 32 6 160 64 1000 4 "$seed" > "$name.tmp"
    mv "$name.tmp" "$name"
done
