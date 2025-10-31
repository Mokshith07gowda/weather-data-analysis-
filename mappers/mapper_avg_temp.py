#!/usr/bin/env python3
"""
Mapper for calculating daily average temperature per station
Input: CSV with columns: date,station,temperature,humidity,pressure,wind_speed,precipitation
Output: Key: (date,station), Value: temperature
"""
import sys
import csv

# Skip header
next(sys.stdin)

# Process each line from stdin
for line in csv.reader(sys.stdin):
    try:
        date, station, temperature, humidity, pressure, wind_speed, precipitation = line
        if temperature and temperature != '':  # Check for non-empty temperature
            # Emit key-value pair with all weather data
            output = f"{temperature}\t{humidity}\t{pressure}\t{wind_speed}\t{precipitation}"
            print(f'{date},{station}\t{output}')
    except ValueError:
        continue  # Skip header or malformed lines