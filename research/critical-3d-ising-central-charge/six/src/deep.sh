#!/bin/sh
# Two fresh seeds, with four times as many inner updates in the width-six
# slabs. Test the sign and noise of Y at n=6 after the width comparison.
set -eu
id=${1:?chain index}
seed=$(( 78162441 + 408107*id ))
output=six/data/deep-48-6-1024-$id.csv
if test -s "$output"; then exit 0; fi
nice -n 15 build/six/layer 48 "$seed" 1024 6 64 2 6 1024 12 >"$output.tmp"
mv "$output.tmp" "$output"
