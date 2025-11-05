#!/usr/bin/env python3
"""
Upload weather data from CSV to MongoDB
"""
import pandas as pd
import sys
from pymongo import MongoClient
from datetime import datetime

def upload_to_mongodb(csv_file, mongo_uri='mongodb://localhost:27017/', 
                     db_name='weather_db', collection_name='weather_data'):
    """
    Upload CSV data to MongoDB
    
    Args:
        csv_file: Path to local CSV file
        mongo_uri: MongoDB connection URI
        db_name: Database name
        collection_name: Collection name
    """
    try:
        # Read CSV file
        print(f"Reading CSV file: {csv_file}")
        df = pd.read_csv(csv_file)
        print(f"Loaded {len(df)} records")
        
        # Connect to MongoDB
        print(f"\nConnecting to MongoDB at {mongo_uri}")
        client = MongoClient(mongo_uri)
        db = client[db_name]
        collection = db[collection_name]
        
        # Clear existing data
        print(f"Clearing existing data from collection '{collection_name}'...")
        collection.delete_many({})
        
        # Convert DataFrame to dictionary records
        records = df.to_dict('records')
        
        # Parse datetime if present
        for record in records:
            if 'Date_Time' in record:
                try:
                    record['Date_Time'] = pd.to_datetime(record['Date_Time'])
                except:
                    pass
        
        # Insert into MongoDB
        print(f"Inserting {len(records)} records into MongoDB...")
        result = collection.insert_many(records)
        
        print(f"\n✓ Successfully uploaded {len(result.inserted_ids)} records to MongoDB")
        print(f"  Database: {db_name}")
        print(f"  Collection: {collection_name}")
        
        # Create indexes for better query performance
        print("\nCreating indexes...")
        collection.create_index("Location")
        collection.create_index("Date_Time")
        collection.create_index("Temperature_C")
        print("✓ Indexes created")
        
        # Show sample data
        print("\nSample record:")
        sample = collection.find_one()
        if sample:
            for key, value in sample.items():
                if key != '_id':
                    print(f"  {key}: {value}")
        
        client.close()
        return True
        
    except Exception as e:
        print(f"Error: {e}")
        return False

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python upload_to_mongodb.py <csv_file> [mongo_uri] [db_name] [collection_name]")
        print("\nExample:")
        print("  python upload_to_mongodb.py data/weather_data.csv")
        print("  python upload_to_mongodb.py data/weather_data.csv mongodb://localhost:27017/")
        sys.exit(1)
    
    csv_file = sys.argv[1]
    mongo_uri = sys.argv[2] if len(sys.argv) > 2 else 'mongodb://localhost:27017/'
    db_name = sys.argv[3] if len(sys.argv) > 3 else 'weather_db'
    collection_name = sys.argv[4] if len(sys.argv) > 4 else 'weather_data'
    
    success = upload_to_mongodb(csv_file, mongo_uri, db_name, collection_name)
    sys.exit(0 if success else 1)
