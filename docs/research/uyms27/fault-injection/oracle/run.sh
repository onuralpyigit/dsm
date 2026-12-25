#!/bin/sh
# usage: oracle/run.sh <dds_oracle binary>; reads and writes ../out
set -eu
cd "$(dirname "$0")/.."
python3 oracle/pairs.py out
"$1" 71 < out/pairs_cases.tsv > out/pairs_dds.tsv 2> out/pairs.err &
p=$!
"$1" 72 < out/oracle_cases.tsv > out/oracle_dds.tsv 2> out/oracle.err
wait $p
python3 oracle/compare.py out
