#!/bin/sh
set -eu
id=${1:?chain index}
seed=$(( 61700151 + 930091*id ))
file=six/scale/range-64-16-16384-$id.csv
if test -s "$file"; then exit 0; fi
nice -n 18 build/six/range 64 16 2 16384 8 "$seed" 12 1024 >"$file.tmp"
mv "$file.tmp" "$file"
