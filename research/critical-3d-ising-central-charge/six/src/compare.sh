#!/bin/sh
set -eu
for seed in 9610817 10110826; do
    file=six/scale/compare-$seed.csv
    test ! -s "$file" || continue
    nice -n 14 build/six/compare "$seed" >"$file.tmp"
    mv "$file.tmp" "$file"
done
