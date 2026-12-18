#!/bin/sh
set -eu
mkdir -p data/probe
make build/probe
for start in 0 1; do
    for meta in "32 8 128 80 4" "48 8 128 40 6" "64 8 128 24 8" "80 8 96 16 10"; do
        set -- $meta
        seed=$((730331 + 24*$1 + 8297*start))
        name="data/probe/l$1-$start.csv"
        if [ -e "$name" ]; then continue; fi
        echo "$meta $seed"
        nice -n 12 build/probe "$1" "$2" "$3" "$4" 1000 "$5" "$seed" > "$name.tmp"
        mv "$name.tmp" "$name"
    done
done
