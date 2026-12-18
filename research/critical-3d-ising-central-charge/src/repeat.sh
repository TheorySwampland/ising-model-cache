#!/bin/sh
set -eu
mkdir -p data/repeat
make build/repeat
for seed in 421946519 168331552; do
    name="data/repeat/l80-$seed.csv"
    if [ -e "$name" ]; then continue; fi
    nice -n 12 build/repeat 80 96 32 1024 32 "$seed" > "$name.tmp"
    mv "$name.tmp" "$name"
done
