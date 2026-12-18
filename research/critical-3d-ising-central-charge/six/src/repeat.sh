#!/bin/sh
# Common box for distances 4 to 8. These independent streams are separate
# from the preliminary schedules and the all-axis local estimator.
set -eu
id=${1:?chain index}
for profile in "48 4 80 96 8" "48 6 256 96 6" "48 8 768 80 3"; do
    set -- $profile
    L=$1
    seed=$(( 41163473 + 16001*L + 901121*id + 2039*$2 ))
    output=six/data/repeat-$L-$2-$3-$id.csv
    if test -s "$output"; then continue; fi
    echo "L=$L seed=$seed width=$2 inner=$3"
    nice -n 15 build/six/layer "$L" "$seed" 1024 "$((L/8))" "$4" "$5" "$2" "$3" 6 >"$output.tmp"
    mv "$output.tmp" "$output"
done
