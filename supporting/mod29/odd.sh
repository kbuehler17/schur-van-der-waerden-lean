#!/bin/bash
# usage: odd.sh m0 m1 tmax timeout  (odd m only)
for m in $(seq $1 2 $2); do python3 search.py $m $m $3 $4; done
