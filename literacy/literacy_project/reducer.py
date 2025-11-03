#!/usr/bin/env python
import sys


current_state = None
total_rate = 0.0
count = 0

for line in sys.stdin:
    line = line.strip()
    if not line:
        continue

    parts = line.split('\t')
    if len(parts) != 2:
        continue
    state, rate = parts
    
    try:
         rate = float(rate)
    except ValueError:
         continue
    if current_state ==state:
         total_rate += rate
         count +=1
    else:
         if current_state is not None:
             avg_rate = total_rate / count
             print("%s\t%.2f" % (current_state, avg_rate))
         current_state = state
         total_rate = rate
         count = 1
#print the last state result
if current_state is not None:
    avg_rate = total_rate / count
    print("%s\t%.2f" % (current_state, avg_rate))

