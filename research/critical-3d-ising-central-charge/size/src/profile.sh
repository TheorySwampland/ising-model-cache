#!/bin/sh
set -eu
id=$1
case "$id" in
    a) seed=416971; coarse=160; burn=192; moves=44 ;;
    b) seed=519863; coarse=0; burn=464; moves=52 ;;
    *) exit 2 ;;
esac
if [ -s "data/full-$id.csv" ] && [ -s "data/quick-$id.csv" ] && [ -s "data/warm-$id.csv" ]; then exit 0; fi
mkdir -p build data report
make build/warm build/measure
if ! test -s "build/warm-$id.bin"; then
    /usr/bin/time -l nice -n 14 build/warm 348 "$seed" "$coarse" "$burn" "$moves" "build/warm-$id.bin" >"data/warm-$id.csv.tmp" 2>"build/warm-$id.log"
    mv "data/warm-$id.csv.tmp" "data/warm-$id.csv"
fi
run_profile(){
    mode=$1
    start=$2
    reps=$3
    inner=$4
    if ! test -f "data/$mode-$id.csv" || ! test -s "build/$mode-$id.bin"; then
        /usr/bin/time -l nice -n 14 build/measure 348 "build/$start-$id.bin" "$seed" "$reps" "$inner" 6 44 32 "build/$mode-$id.bin" >"data/$mode-$id.csv.tmp" 2>"build/$mode-$id.log"
        mv "data/$mode-$id.csv.tmp" "data/$mode-$id.csv"
    fi
}
run_profile quick warm 8 32
run_profile full quick 4 384
