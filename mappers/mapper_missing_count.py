#!/usr/bin/env python3
"""
Mapper for counting missing values per column
Input: CSV with columns: date,station,temperature,humidity,pressure,wind_speed,precipitation
Output: Key: column_name, Value: 1 if missing, 0 if present
"""
import sys
import csv

# Column names (0-based index)
columns = ['date', 'station', 'temperature', 'humidity', 'pressure', 'wind_speed', 'precipitation']

# Skip header
next(sys.stdin)

# Process each line from stdin
for line in csv.reader(sys.stdin):
    for i, value in enumerate(line):
        if i < len(columns):  # Ensure we don't go beyond known columns
            # Emit 1 if value is missing, 0 if present
            is_missing = 1 if not value or value.strip() == '' else 0
            print(f'{columns[i]}\t{is_missing}')