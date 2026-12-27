#!/bin/sh
# usage: runall.sh kmin kmax iters seeds
for k in $(seq $1 $2); do for s in $(seq 1 $4); do echo "$k $3 $s"; done; done | xargs -P 16 -n 3 sh -c '.venv/bin/python search.py $0 $1 $2 >> runs/k$0.jsonl'
