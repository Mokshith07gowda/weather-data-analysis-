#!/usr/bin/env python3
"""
Create weather visualizations from MongoDB data
"""
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import sys
from pymongo import MongoClient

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

def create_visualizations(mongo_uri='mongodb://localhost:27017/', 
                         db_name='weather_db', collection_name='weather_data',
                         output_file='output/weather_visualization.png'):
    """Create weather visualizations from MongoDB data"""
    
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
    
    # Create subplots
    fig, axes = plt.subplots(2, 1, figsize=(15, 12))
    
    # 1. Temperature Trends by City
    print("\n📊 Creating temperature trends visualization...")
    ax1 = axes[0]
    
    # Get top 5 cities by average temperature
    city_avg_temp = df.groupby('station')['temperature'].mean().sort_values(ascending=False).head(5)
    top_cities = city_avg_temp.index.tolist()
    
    for city in top_cities:
        city_data = df[df['station'] == city].groupby('date')['temperature'].mean()
        ax1.plot(city_data.index, city_data.values, marker='o', label=city, linewidth=2)
    
    ax1.set_xlabel('Date', fontsize=12, fontweight='bold')
    ax1.set_ylabel('Average Temperature (°C)', fontsize=12, fontweight='bold')
    ax1.set_title('Temperature Trends by City (Top 5 Warmest Cities)', 
                  fontsize=14, fontweight='bold', pad=20)
    ax1.legend(loc='best', fontsize=10)
    ax1.grid(True, alpha=0.3)
    ax1.tick_params(axis='x', rotation=45)
    
    # 2. Temperature vs Humidity Scatter Plot
    print("📊 Creating temperature vs humidity visualization...")
    ax2 = axes[1]
    
    # Calculate daily averages per city to reduce clutter
    daily_avg = df.groupby(['station', 'date']).agg({
        'temperature': 'mean',
        'humidity': 'mean'
    }).reset_index()
    
    # Create scatter plot with seaborn for better styling
    sns.scatterplot(data=daily_avg, x='temperature', y='humidity', 
                   hue='station', style='station', s=100, alpha=0.6, ax=ax2)
    
    ax2.set_xlabel('Temperature (°C)', fontsize=12, fontweight='bold')
    ax2.set_ylabel('Humidity (%)', fontsize=12, fontweight='bold')
    ax2.set_title('Temperature vs Humidity Relationship (Daily Averages)', 
                  fontsize=14, fontweight='bold', pad=20)
    ax2.legend(loc='best', fontsize=9, ncol=2)
    ax2.grid(True, alpha=0.3)
    
    # Adjust layout and save
    plt.tight_layout()
    plt.savefig(output_file, dpi=300, bbox_inches='tight')
    
    print(f"\n✓ Visualizations saved: {output_file}")
    plt.close()
    return True

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python visualize_results_mongodb.py <output_file> [mongo_uri] [db_name] [collection_name]")
        print("\nExample:")
        print("  python visualize_results_mongodb.py output/weather_visualization.png")
        sys.exit(1)
    
    output_file = sys.argv[1]
    mongo_uri = sys.argv[2] if len(sys.argv) > 2 else 'mongodb://localhost:27017/'
    db_name = sys.argv[3] if len(sys.argv) > 3 else 'weather_db'
    collection_name = sys.argv[4] if len(sys.argv) > 4 else 'weather_data'
    
    success = create_visualizations(mongo_uri, db_name, collection_name, output_file)
    sys.exit(0 if success else 1)
