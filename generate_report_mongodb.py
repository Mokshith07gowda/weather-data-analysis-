#!/usr/bin/env python3
"""
Generate weather analysis report from MongoDB data
"""
import pandas as pd
import sys
from pymongo import MongoClient
from datetime import datetime

def read_from_mongodb(mongo_uri='mongodb://localhost:27017/', 
                     db_name='weather_db', collection_name='weather_data'):
    """Read data from MongoDB and convert to DataFrame"""
    try:
        client = MongoClient(mongo_uri)
        db = client[db_name]
        collection = db[collection_name]
        
        # Read all documents
        documents = list(collection.find({}, {'_id': 0}))
        print(f"Retrieved {len(documents)} records from MongoDB")
        
        # Convert to DataFrame
        df = pd.DataFrame(documents)
        client.close()
        
        return df
        
    except Exception as e:
        print(f"Error reading from MongoDB: {e}")
        sys.exit(1)

def generate_report(mongo_uri='mongodb://localhost:27017/', 
                   db_name='weather_db', collection_name='weather_data',
                   output_file='output/weather_report.txt'):
    """Generate weather analysis report from MongoDB data"""
    
    # Read data from MongoDB
    df = read_from_mongodb(mongo_uri, db_name, collection_name)
    
    # Rename columns for consistency
    column_mapping = {
        'Location': 'station',
        'Date_Time': 'datetime',
        'Temperature_C': 'temperature',
        'Humidity_pct': 'humidity',
        'Wind_Speed_kmh': 'wind_speed',
        'Precipitation_mm': 'precipitation'
    }
    df = df.rename(columns=column_mapping)
    
    # Process the data
    df['datetime'] = pd.to_datetime(df['datetime'])
    df['date'] = df['datetime'].dt.date
    
    # Sort by temperature
    df_sorted = df.sort_values('temperature', ascending=False)
    
    # Create the output content
    output_lines = []
    output_lines.append("Weather Data Analysis Report (from MongoDB)\n")
    output_lines.append("=" * 100 + "\n\n")
    
    # 1. Temperature Analysis
    output_lines.append("1. Top Weather Records (Sorted by Temperature)\n")
    output_lines.append("-" * 100 + "\n\n")
    
    header = ("+{:-^12}+{:-^15}+{:-^10}+{:-^10}+{:-^12}+{:-^12}+\n".format(
        "Date", "City", "Temp(°C)", "Humid(%)", "Wind(km/h)", "Rain(mm)"))
    
    output_lines.append(header)
    output_lines.append("|{:^12}|{:^15}|{:^10}|{:^10}|{:^12}|{:^12}|\n".format(
        "Date", "City", "Temp", "Humidity", "Wind", "Rain"))
    output_lines.append(header)
    
    for _, row in df_sorted.head(10).iterrows():
        output_lines.append("|{:^12}|{:^15}|{:^10.1f}|{:^10.1f}|{:^12.1f}|{:^12.1f}|\n".format(
            str(row['date']),
            row['station'][:15],
            row['temperature'],
            row['humidity'],
            row['wind_speed'],
            row['precipitation']
        ))
    output_lines.append(header)
    
    # 2. City-wise Analysis
    output_lines.append("\n2. City-wise Weather Summary\n")
    output_lines.append("-" * 100 + "\n\n")
    
    city_stats = df.groupby('station').agg({
        'temperature': ['mean', 'min', 'max'],
        'humidity': 'mean',
        'wind_speed': 'mean',
        'precipitation': 'sum'
    }).round(1)
    
    stats_header = ("+{:-^15}+{:-^10}+{:-^10}+{:-^10}+{:-^10}+{:-^10}+{:-^10}+\n".format(
        "City", "Avg Temp", "Min Temp", "Max Temp", "Avg Hum", "Avg Wind", "Total Rain"))
    
    output_lines.append(stats_header)
    output_lines.append("|{:^15}|{:^10}|{:^10}|{:^10}|{:^10}|{:^10}|{:^10}|\n".format(
        "City", "Avg °C", "Min °C", "Max °C", "Humid %", "Wind km/h", "Rain mm"))
    output_lines.append(stats_header)
    
    for city in city_stats.index:
        stats = city_stats.loc[city]
        city_name = city[:15] if len(city) > 15 else city
        output_lines.append("|{:^15}|{:^10.1f}|{:^10.1f}|{:^10.1f}|{:^10.1f}|{:^10.1f}|{:^10.1f}|\n".format(
            city_name,
            stats[('temperature', 'mean')],
            stats[('temperature', 'min')],
            stats[('temperature', 'max')],
            stats[('humidity', 'mean')],
            stats[('wind_speed', 'mean')],
            stats[('precipitation', 'sum')]
        ))
    output_lines.append(stats_header)
    
    # 3. Overall Statistics
    output_lines.append("\n3. Overall Weather Statistics\n")
    output_lines.append("-" * 100 + "\n\n")
    
    overall_stats = df.agg({
        'temperature': ['mean', 'min', 'max', 'std'],
        'humidity': ['mean', 'min', 'max', 'std'],
        'wind_speed': ['mean', 'min', 'max', 'std'],
        'precipitation': ['mean', 'min', 'max', 'std']
    }).round(2)
    
    metrics = ['Temperature (°C)', 'Humidity (%)', 'Wind Speed (km/h)', 'Precipitation (mm)']
    cols = ['temperature', 'humidity', 'wind_speed', 'precipitation']
    
    stats_header = "+{:-^20}+{:-^12}+{:-^12}+{:-^12}+{:-^12}+\n".format(
        "Metric", "Average", "Min", "Max", "Std Dev")
    
    output_lines.append(stats_header)
    output_lines.append("|{:^20}|{:^12}|{:^12}|{:^12}|{:^12}|\n".format(
        "Metric", "Average", "Min", "Max", "Std Dev"))
    output_lines.append(stats_header)
    
    for metric, col in zip(metrics, cols):
        output_lines.append("|{:^20}|{:^12.2f}|{:^12.2f}|{:^12.2f}|{:^12.2f}|\n".format(
            metric,
            overall_stats.loc['mean', col],
            overall_stats.loc['min', col],
            overall_stats.loc['max', col],
            overall_stats.loc['std', col]
        ))
    output_lines.append(stats_header)
    
    # Write to file
    with open(output_file, 'w') as f:
        f.writelines(output_lines)
    
    print(f"\n✓ Weather analysis report generated: {output_file}")
    return True

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python generate_report_mongodb.py <output_file> [mongo_uri] [db_name] [collection_name]")
        print("\nExample:")
        print("  python generate_report_mongodb.py output/weather_report.txt")
        sys.exit(1)
    
    output_file = sys.argv[1]
    mongo_uri = sys.argv[2] if len(sys.argv) > 2 else 'mongodb://localhost:27017/'
    db_name = sys.argv[3] if len(sys.argv) > 3 else 'weather_db'
    collection_name = sys.argv[4] if len(sys.argv) > 4 else 'weather_data'
    
    success = generate_report(mongo_uri, db_name, collection_name, output_file)
    sys.exit(0 if success else 1)
