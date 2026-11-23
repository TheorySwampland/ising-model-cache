#!/bin/sh
# Run from anywhere. No project dependencies; generated artifacts go to build/.
set -eu
cd "$(dirname "$0")/.."
mkdir -p build
${CXX:-c++} -std=c++17 -Wall -Wextra -Wpedantic -O3 work/current.cpp -o build/current
while read -r R H N REP SEED BURN THIN; do
    build/current "$R" "$H" "$N" "$REP" "$BURN" "$THIN" "$SEED" wide .221654626 > "build/pilot-$R-$H.csv"
done <<'RUN'
6 5 128 4 621 512 1
6 6 128 4 622 512 1
8 6 112 4 821 512 1
8 8 112 4 822 512 1
12 9 96 4 1221 768 1
12 12 96 4 1222 768 1
16 12 48 4 1621 1024 2
16 16 48 4 1622 1024 2
RUN
{
    head -n 1 build/pilot-6-5.csv
    for case in 6-5 6-6 8-6 8-8 12-9 12-12 16-12 16-16; do
        tail -n +2 "build/pilot-$case.csv"
    done
} > build/pilot.csv
