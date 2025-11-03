#!/usr/bin/env python
import sys


for line in sys.stdin:
	line = line.strip()
        if line.startswith("state"): #skip header
            continue
	parts = line.split(",")
        if len(parts) != 3:
            continue

	state = parts[0]
	try:
	    total = float(parts[1])
	    literate = float(parts[2])
	    literacy_rate = (literate / total) * 100
            print("%s\t%.2f" % (state,literacy_rate))
	except:
            continue
