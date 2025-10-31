#!/usr/bin/env python3
"""
Reducer for calculating daily weather statistics per station
Input: Key: (date,station), Values: list of weather measurements
Output: Key: (date,station), Value: avg_temp,avg_humidity,avg_pressure,avg_wind,total_precip
"""
import sys
from collections import defaultdict

current_key = None
measurements = []

# Process each line from stdin
for line in sys.stdin:
    # Parse input
    key, values = line.strip().split('\t', 1)
    temp, humid, press, wind, precip = map(float, values.split('\t'))
    
    if current_key == key:
        measurements.append((temp, humid, press, wind, precip))
    else:
        if current_key:
            # Calculate averages for all measurements
            count = len(measurements)
            avg_temp = sum(m[0] for m in measurements) / count
            avg_humid = sum(m[1] for m in measurements) / count
            avg_press = sum(m[2] for m in measurements) / count
            avg_wind = sum(m[3] for m in measurements) / count
            total_precip = sum(m[4] for m in measurements)
            
            # Output formatted statistics
            stats = f"{avg_temp:.2f}\t{avg_humid:.1f}\t{avg_press:.1f}\t{avg_wind:.1f}\t{total_precip:.1f}"
            print(f'{current_key}\t{stats}')
        
        # Reset for new key
        current_key = key
        measurements = [(temp, humid, press, wind, precip)]

# Don't forget the last key
if current_key:
    count = len(measurements)
    avg_temp = sum(m[0] for m in measurements) / count
    avg_humid = sum(m[1] for m in measurements) / count
    avg_press = sum(m[2] for m in measurements) / count
    avg_wind = sum(m[3] for m in measurements) / count
    total_precip = sum(m[4] for m in measurements)
    
    stats = f"{avg_temp:.2f}\t{avg_humid:.1f}\t{avg_press:.1f}\t{avg_wind:.1f}\t{total_precip:.1f}"
    print(f'{current_key}\t{stats}')