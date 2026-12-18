#!/bin/sh
set -eu
mkdir -p data/project
make build/project
for meta in "48 10 120 4 6 384" "64 10 128 3 8 384" "80 10 128 2 10 384" "96 10 128 2 12 384"; do
    set -- $meta
    seed=$((7023951 + 385*$1 + 195*$5 + $3))
    name="data/project/l$1.csv"
    if [ -e "$name" ]; then continue; fi
    echo "$meta $seed"
    nice -n 12 build/project "$1" "$2" "$3" "$4" 1024 "$5" "$seed" "$6" 8 6 3 > "$name.tmp"
    mv "$name.tmp" "$name"
done
