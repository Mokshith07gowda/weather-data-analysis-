#!/usr/bin/env python3
"""
Reducer for counting missing values per column
Input: Key: column_name, Values: list of 1s (missing) and 0s (present)
Output: Key: column_name, Value: count of missing values
"""
import sys
from collections import defaultdict

current_column = None
missing_count = 0

# Process each line from stdin
for line in sys.stdin:
    # Parse input
    column, value = line.strip().split('\t')
    count = int(value)
    
    if current_column == column:
        missing_count += count
    else:
        if current_column:
            # Emit missing count for the column
            print(f'{current_column}\t{missing_count}')
        
        # Reset for new column
        current_column = column
        missing_count = count

# Don't forget the last column
if current_column:
    print(f'{current_column}\t{missing_count}')