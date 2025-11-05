#!/usr/bin/env python3
"""
Complete MongoDB pipeline: Upload data, generate report, and create visualizations
"""
import os
import sys
from upload_to_mongodb import upload_to_mongodb
from generate_report_mongodb import generate_report
from visualize_results_mongodb import create_visualizations

def run_mongodb_pipeline(csv_file='data/weather_data.csv',
                         mongo_uri='mongodb://localhost:27017/',
                         db_name='weather_db',
                         collection_name='weather_data',
                         output_dir='output'):
    """
    Run the complete MongoDB weather analysis pipeline:
    1. Upload CSV data to MongoDB
    2. Generate weather analysis report
    3. Create visualizations
    """
    
    print("=" * 80)
    print("WEATHER DATA ANALYSIS PIPELINE - MongoDB Edition")
    print("=" * 80)
    print()
    
    # Create output directory if it doesn't exist
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
        print(f"✓ Created output directory: {output_dir}\n")
    
    # Step 1: Upload CSV to MongoDB
    print("STEP 1: Uploading CSV data to MongoDB")
    print("-" * 80)
    try:
        upload_to_mongodb(csv_file, mongo_uri, db_name, collection_name)
        print("✓ Data upload completed successfully\n")
    except Exception as e:
        print(f"✗ Error uploading data: {e}")
        print("\nMake sure MongoDB is running on your system.")
        print("You can start MongoDB with: mongod --dbpath <path_to_data_directory>")
        return False
    
    # Step 2: Generate Report
    print("\nSTEP 2: Generating weather analysis report")
    print("-" * 80)
    try:
        report_file = os.path.join(output_dir, 'weather_report.txt')
        generate_report(mongo_uri, db_name, collection_name, report_file)
        print("✓ Report generation completed\n")
    except Exception as e:
        print(f"✗ Error generating report: {e}")
        return False
    
    # Step 3: Create Visualizations
    print("\nSTEP 3: Creating weather visualizations")
    print("-" * 80)
    try:
        viz_file = os.path.join(output_dir, 'weather_visualization.png')
        create_visualizations(mongo_uri, db_name, collection_name, viz_file)
        print("✓ Visualization creation completed\n")
    except Exception as e:
        print(f"✗ Error creating visualizations: {e}")
        return False
    
    # Summary
    print("\n" + "=" * 80)
    print("PIPELINE COMPLETED SUCCESSFULLY! 🎉")
    print("=" * 80)
    print("\nGenerated files:")
    print(f"  • Report: {os.path.join(output_dir, 'weather_report.txt')}")
    print(f"  • Visualization: {os.path.join(output_dir, 'weather_visualization.png')}")
    print(f"\nMongoDB Database: {db_name}")
    print(f"Collection: {collection_name}")
    print(f"Connection: {mongo_uri}")
    print()
    
    return True

if __name__ == "__main__":
    # Parse command line arguments
    csv_file = sys.argv[1] if len(sys.argv) > 1 else 'data/weather_data.csv'
    mongo_uri = sys.argv[2] if len(sys.argv) > 2 else 'mongodb://localhost:27017/'
    db_name = sys.argv[3] if len(sys.argv) > 3 else 'weather_db'
    collection_name = sys.argv[4] if len(sys.argv) > 4 else 'weather_data'
    output_dir = sys.argv[5] if len(sys.argv) > 5 else 'output'
    
    if not os.path.exists(csv_file):
        print(f"Error: CSV file not found: {csv_file}")
        print("\nUsage: python run_mongodb_pipeline.py [csv_file] [mongo_uri] [db_name] [collection_name] [output_dir]")
        print("\nDefaults:")
        print("  csv_file: data/weather_data.csv")
        print("  mongo_uri: mongodb://localhost:27017/")
        print("  db_name: weather_db")
        print("  collection_name: weather_data")
        print("  output_dir: output")
        sys.exit(1)
    
    success = run_mongodb_pipeline(csv_file, mongo_uri, db_name, collection_name, output_dir)
    sys.exit(0 if success else 1)
