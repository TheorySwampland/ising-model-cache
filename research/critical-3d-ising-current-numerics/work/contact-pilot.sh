#!/bin/sh
# Reproduce the FK and rooted-worm contact pilot; all generated output goes in build/.
set -eu
cd "$(dirname "$0")/.."
mkdir -p build
${CXX:-c++} -std=c++17 -Wall -Wextra -Wpedantic -O3 work/contact.cpp -o build/contact
: > build/contact-block.csv
while read -r method geometry R H chains pool burn thin seed; do
    file="build/contact-$method-$geometry-$R-$H"
    /usr/bin/time -p build/contact "$R" "$H" "$chains" "$pool" "$burn" "$thin" "$seed" "$geometry" .221654626 "$method" \
        > "$file.csv" 2> "$file.time"
    if [ ! -s build/contact-block.csv ]; then head -n 1 "$file.csv" > build/contact-block.csv; fi
    tail -n +2 "$file.csv" >> build/contact-block.csv
done <<'RUN'
fk wide 6 5 5 40 768 1 6065
fk wide 6 6 5 40 768 1 6066
fk wide 8 6 5 40 768 1 6086
fk wide 8 8 5 40 768 1 6088
fk wide 12 9 5 32 768 1 6129
fk wide 12 12 5 32 768 1 61212
fk narrow 22 17 5 24 768 1 62217
fk narrow 22 22 5 24 768 1 62222
worm narrow 22 17 5 40 60 2000 64221701
worm narrow 22 22 5 40 60 2000 64222201
worm narrow 44 34 5 32 80 4800 64443401
worm narrow 44 44 5 32 80 4800 64444401
RUN
