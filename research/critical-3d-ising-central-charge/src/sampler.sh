#!/bin/sh
set -eu
mkdir -p data/sampler
make build/sampler
for run in 0 1 2 3; do
    for meta in "sw 160 48 800 771293" "wolff 160 48 800 584779" "hybrid 160 64 1000 873225" "metropolis 128 256 8192 511275" "bath 128 256 8192 448519"; do
        set -- $meta
        seed=$(($5 + run*98981))
        name="data/sampler/$1-$run.csv"
        if [ -e "$name" ]; then continue; fi
        echo "$meta $seed"
        nice -n 16 build/sampler "$1" 24 "$2" "$3" "$4" "$seed" > "$name.tmp"
        mv "$name.tmp" "$name"
    done
done
