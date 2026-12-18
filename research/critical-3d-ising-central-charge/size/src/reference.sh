#!/bin/sh
set -eu
if [ -s data/full-small.csv ] && [ -s data/quick-small.csv ] && [ -s data/warm-small.csv ]; then exit 0; fi
mkdir -p build data report
make build/warm build/measure
nice -n 15 build/warm 96 836349 0 512 12 build/warm-small.bin >data/warm-small.csv
nice -n 15 build/measure 96 build/warm-small.bin 836349 48 32 6 12 24 build/quick-small.bin >data/quick-small.csv.tmp
mv data/quick-small.csv.tmp data/quick-small.csv
nice -n 15 build/measure 96 build/quick-small.bin 836349 48 384 6 12 24 - >data/full-small.csv.tmp
mv data/full-small.csv.tmp data/full-small.csv
