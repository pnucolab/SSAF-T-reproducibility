#!/bin/bash
# 27_organ_report.py for every organ of one atlas, N at a time.
set -u
dir=$1; atlas=$2; par=${3:-6}
cd "$dir" || exit 1
root=${CELLMAN_BENCH_ATLAS:?set it to the directory holding TS/ and TM/}
mkdir -p logs tables
organs=$(ls "$root/$atlas" | while read d; do
  [ -d "$root/$atlas/$d" ] && [ -f "$root/$atlas/$d/annotation_out/${atlas}_${d}_annotated.h5ad" ] && echo "$d"; done)
echo "$organs" | xargs -P "$par" -I{} sh -c \
  'python 27_organ_report.py "$1" > logs/report_"$1".log 2>&1 && echo "done $1" || echo "FAIL $1"' _ {}
