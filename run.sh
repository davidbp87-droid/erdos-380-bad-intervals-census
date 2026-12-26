#!/bin/sh
set -e
cd "$(dirname "$0")"
gcc -O2 -o census380 census380.c
nice -n 10 ./census380 100000000
python3 verify.py
