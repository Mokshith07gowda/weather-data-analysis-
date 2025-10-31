#!/usr/bin/env python3
"""
Mapper for calculating monthly maximum temperature per station
Input: CSV with columns: date,station,temperature,humidity,pressure,wind_speed,precipitation
Output: Key: (YYYY-MM,station), Value: temperature
"""
import sys
import csv

# Skip header
next(sys.stdin)

# Process each line from stdin
for line in csv.reader(sys.stdin):
    date, station, temperature = line[0], line[1], line[2]
    if temperature and temperature != '':  # Check for non-empty temperature
        # Extract year-month from date
        year_month = date[:7]  # Gets YYYY-MM part
        # Emit key-value pair: (year_month,station), temperature
        print(f'{year_month},{station}\t{temperature}')