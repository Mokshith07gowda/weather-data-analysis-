#!/usr/bin/env python3
"""
Reducer for calculating monthly maximum temperature per station
Input: Key: (YYYY-MM,station), Values: list of temperatures
Output: Key: (YYYY-MM,station), Value: max_temperature
"""
import sys

current_key = None
max_temp = float('-inf')

# Process each line from stdin
for line in sys.stdin:
    # Parse input
    key, value = line.strip().split('\t')
    temperature = float(value)
    
    if current_key == key:
        max_temp = max(max_temp, temperature)
    else:
        if current_key:
            # Emit maximum temperature for the month
            print(f'{current_key}\t{max_temp:.2f}')
        
        # Reset for new key
        current_key = key
        max_temp = temperature

# Don't forget the last key
if current_key:
    print(f'{current_key}\t{max_temp:.2f}')