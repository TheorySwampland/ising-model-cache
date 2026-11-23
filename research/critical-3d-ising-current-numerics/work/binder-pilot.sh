#!/bin/sh
# Discard build/ to remove regenerated artifacts. No project dependencies.
set -eu
cd "$(dirname "$0")/.."
mkdir -p build
${CXX:-c++} -std=c++17 -Wall -Wextra -Wpedantic -O3 work/binder.cpp -o build/binder
build/binder 4 4 2 2 10 16 2026 0 > build/binder-independent.csv
for pair in '6 6' '6 9' '8 8' '8 12' '12 12' '12 18' '16 16' '16 24'; do
    set -- $pair
    r=$1 h=$2
    /usr/bin/time -p build/binder "$r" "$h" 6 8 96 512 "$((100000+r*100+h))" .221654626 \
        > "build/binder-$r-$h.csv" 2> "build/binder-$r-$h.time"
done
{
    head -n 1 build/binder-6-6.csv
    for pair in 6-6 6-9 8-8 8-12 12-12 12-18 16-16 16-24; do
        tail -n +2 "build/binder-$pair.csv"
    done
} > build/binder-block.csv
