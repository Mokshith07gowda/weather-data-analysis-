#!/usr/bin/env python3
"""
Script to format weather data output into a nicely formatted table
"""
import pandas as pd
import sys
from datetime import datetime

# Read the raw data
df = pd.read_csv('data/weather_sample.csv')

# Process the data
df['date'] = pd.to_datetime(df['date'])

# Sort by temperature in descending order
df_sorted = df.sort_values('temperature', ascending=False)

# Create the output file
with open('output/weather_report.txt', 'w') as f:
    # Write title
    f.write("Weather Data Analysis Report\n")
    f.write("=" * 100 + "\n\n")
    
    # 1. Temperature Analysis
    f.write("1. Top Weather Records (Sorted by Temperature)\n")
    f.write("-" * 100 + "\n\n")
    
    # Create table header
    header = ("+{:-^12}+{:-^12}+{:-^10}+{:-^10}+{:-^12}+{:-^12}+{:-^12}+\n".format(
        "Date", "City", "Temp(°C)", "Humid(%)", "Press(hPa)", "Wind(m/s)", "Rain(mm)"))
    
    f.write(header)
    f.write("|{:^12}|{:^12}|{:^10}|{:^10}|{:^12}|{:^12}|{:^12}|\n".format(
        "Date", "City", "Temp", "Humidity", "Pressure", "Wind", "Rain"))
    f.write(header)
    
    # Write top 10 records
    for _, row in df_sorted.head(10).iterrows():
        f.write("|{:^12}|{:^12}|{:^10.1f}|{:^10.1f}|{:^12.1f}|{:^12.1f}|{:^12.1f}|\n".format(
            row['date'].strftime('%Y-%m-%d'),
            row['station'],
            row['temperature'],
            row['humidity'],
            row['pressure'],
            row['wind_speed'],
            row['precipitation']
        ))
    f.write(header)
    
    # 2. City-wise Analysis
    f.write("\n2. City-wise Weather Summary\n")
    f.write("-" * 100 + "\n\n")
    
    city_stats = df.groupby('station').agg({
        'temperature': ['mean', 'min', 'max'],
        'humidity': 'mean',
        'pressure': 'mean',
        'wind_speed': 'mean',
        'precipitation': 'sum'
    }).round(1)
    
    # Format city-wise stats
    stats_header = ("+{:-^15}+{:-^10}+{:-^10}+{:-^10}+{:-^10}+{:-^10}+{:-^10}+{:-^10}+\n".format(
        "City", "Avg Temp", "Min Temp", "Max Temp", "Avg Hum", "Avg Press", "Avg Wind", "Total Rain"))
    
    f.write(stats_header)
    f.write("|{:^15}|{:^10}|{:^10}|{:^10}|{:^10}|{:^10}|{:^10}|{:^10}|\n".format(
        "City", "Avg °C", "Min °C", "Max °C", "Humid %", "Press hPa", "Wind m/s", "Rain mm"))
    f.write(stats_header)
    
    for city in city_stats.index:
        stats = city_stats.loc[city]
        f.write("|{:^15}|{:^10.1f}|{:^10.1f}|{:^10.1f}|{:^10.1f}|{:^10.1f}|{:^10.1f}|{:^10.1f}|\n".format(
            city,
            stats[('temperature', 'mean')],
            stats[('temperature', 'min')],
            stats[('temperature', 'max')],
            stats[('humidity', 'mean')],
            stats[('pressure', 'mean')],
            stats[('wind_speed', 'mean')],
            stats[('precipitation', 'sum')]
        ))
    f.write(stats_header)
    
    # 3. Overall Statistics
    f.write("\n3. Overall Weather Statistics\n")
    f.write("-" * 100 + "\n\n")
    
    overall_stats = df.agg({
        'temperature': ['mean', 'min', 'max', 'std'],
        'humidity': ['mean', 'min', 'max', 'std'],
        'pressure': ['mean', 'min', 'max', 'std'],
        'wind_speed': ['mean', 'min', 'max', 'std'],
        'precipitation': ['mean', 'min', 'max', 'std']
    }).round(2)
    
    metrics = ['Temperature (°C)', 'Humidity (%)', 'Pressure (hPa)', 'Wind Speed (m/s)', 'Precipitation (mm)']
    cols = ['temperature', 'humidity', 'pressure', 'wind_speed', 'precipitation']
    
    stats_header = "+{:-^20}+{:-^12}+{:-^12}+{:-^12}+{:-^12}+\n".format(
        "Metric", "Average", "Min", "Max", "Std Dev")
    
    f.write(stats_header)
    f.write("|{:^20}|{:^12}|{:^12}|{:^12}|{:^12}|\n".format(
        "Metric", "Average", "Min", "Max", "Std Dev"))
    f.write(stats_header)
    
    for metric, col in zip(metrics, cols):
        f.write("|{:^20}|{:^12.2f}|{:^12.2f}|{:^12.2f}|{:^12.2f}|\n".format(
            metric,
            overall_stats.loc['mean', col],
            overall_stats.loc['min', col],
            overall_stats.loc['max', col],
            overall_stats.loc['std', col]
        ))
    f.write(stats_header)

print("Weather analysis report has been generated in 'output/weather_report.txt'")