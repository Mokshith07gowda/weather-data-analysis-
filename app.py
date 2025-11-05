from flask import Flask, render_template, jsonify, request, send_file
from pymongo import MongoClient
import pandas as pd
import matplotlib
matplotlib.use('Agg')  # Use non-interactive backend
import matplotlib.pyplot as plt
import seaborn as sns
from io import BytesIO
import base64
from datetime import datetime
import os

app = Flask(__name__)

# MongoDB connection
MONGO_URI = 'mongodb://localhost:27017/'
DB_NAME = 'weather_db'
COLLECTION_NAME = 'weather_data'

def get_db():
    """Get MongoDB database connection"""
    client = MongoClient(MONGO_URI)
    return client[DB_NAME]

@app.route('/')
def index():
    """Home page - Dashboard"""
    return render_template('index.html')

@app.route('/api/stats')
def get_stats():
    """Get overall statistics"""
    try:
        db = get_db()
        collection = db[COLLECTION_NAME]
        
        # Total records
        total_records = collection.count_documents({})
        
        # Overall statistics
        pipeline = [
            {
                "$group": {
                    "_id": None,
                    "avg_temp": {"$avg": "$Temperature_C"},
                    "min_temp": {"$min": "$Temperature_C"},
                    "max_temp": {"$max": "$Temperature_C"},
                    "avg_humidity": {"$avg": "$Humidity_pct"},
                    "avg_wind": {"$avg": "$Wind_Speed_kmh"},
                    "avg_precip": {"$avg": "$Precipitation_mm"},
                    "total_precip": {"$sum": "$Precipitation_mm"}
                }
            }
        ]
        
        stats = list(collection.aggregate(pipeline))
        
        if stats:
            return jsonify({
                "success": True,
                "total_records": total_records,
                "statistics": {
                    "avg_temp": round(stats[0]["avg_temp"], 2),
                    "min_temp": round(stats[0]["min_temp"], 2),
                    "max_temp": round(stats[0]["max_temp"], 2),
                    "avg_humidity": round(stats[0]["avg_humidity"], 2),
                    "avg_wind": round(stats[0]["avg_wind"], 2),
                    "avg_precip": round(stats[0]["avg_precip"], 2),
                    "total_precip": round(stats[0]["total_precip"], 2)
                }
            })
        else:
            return jsonify({"success": False, "message": "No data found"})
            
    except Exception as e:
        return jsonify({"success": False, "error": str(e)})

@app.route('/api/cities')
def get_cities():
    """Get city-wise statistics"""
    try:
        db = get_db()
        collection = db[COLLECTION_NAME]
        
        pipeline = [
            {
                "$group": {
                    "_id": "$Location",
                    "count": {"$sum": 1},
                    "avg_temp": {"$avg": "$Temperature_C"},
                    "min_temp": {"$min": "$Temperature_C"},
                    "max_temp": {"$max": "$Temperature_C"},
                    "avg_humidity": {"$avg": "$Humidity_pct"},
                    "avg_wind": {"$avg": "$Wind_Speed_kmh"},
                    "total_precip": {"$sum": "$Precipitation_mm"}
                }
            },
            {"$sort": {"avg_temp": -1}}
        ]
        
        cities = list(collection.aggregate(pipeline))
        
        result = []
        for city in cities:
            result.append({
                "city": city["_id"],
                "count": city["count"],
                "avg_temp": round(city["avg_temp"], 2),
                "min_temp": round(city["min_temp"], 2),
                "max_temp": round(city["max_temp"], 2),
                "avg_humidity": round(city["avg_humidity"], 2),
                "avg_wind": round(city["avg_wind"], 2),
                "total_precip": round(city["total_precip"], 2)
            })
        
        return jsonify({"success": True, "cities": result})
        
    except Exception as e:
        return jsonify({"success": False, "error": str(e)})

@app.route('/api/top_records')
def get_top_records():
    """Get top weather records"""
    try:
        limit = int(request.args.get('limit', 10))
        db = get_db()
        collection = db[COLLECTION_NAME]
        
        records = collection.find(
            {},
            {"_id": 0, "Location": 1, "Date_Time": 1, "Temperature_C": 1, 
             "Humidity_pct": 1, "Wind_Speed_kmh": 1, "Precipitation_mm": 1}
        ).sort("Temperature_C", -1).limit(limit)
        
        result = []
        for record in records:
            result.append({
                "location": record["Location"],
                "date_time": str(record["Date_Time"]),
                "temperature": round(record["Temperature_C"], 2),
                "humidity": round(record["Humidity_pct"], 2),
                "wind_speed": round(record["Wind_Speed_kmh"], 2),
                "precipitation": round(record["Precipitation_mm"], 2)
            })
        
        return jsonify({"success": True, "records": result})
        
    except Exception as e:
        return jsonify({"success": False, "error": str(e)})

@app.route('/api/top_wind_speed')
def get_top_wind_speed():
    """Get top 10 cities with highest average wind speed"""
    try:
        db = get_db()
        collection = db[COLLECTION_NAME]
        
        pipeline = [
            {
                "$group": {
                    "_id": "$Location",
                    "avg_wind_speed": {"$avg": "$Wind_Speed_kmh"},
                    "max_wind_speed": {"$max": "$Wind_Speed_kmh"},
                    "min_wind_speed": {"$min": "$Wind_Speed_kmh"},
                    "count": {"$sum": 1}
                }
            },
            {"$sort": {"avg_wind_speed": -1}},
            {"$limit": 10}
        ]
        
        cities = list(collection.aggregate(pipeline))
        
        result = []
        for idx, city in enumerate(cities, 1):
            result.append({
                "rank": idx,
                "city": city["_id"],
                "avg_wind_speed": round(city["avg_wind_speed"], 2),
                "max_wind_speed": round(city["max_wind_speed"], 2),
                "min_wind_speed": round(city["min_wind_speed"], 2),
                "records_count": city["count"]
            })
        
        return jsonify({"success": True, "cities": result})
        
    except Exception as e:
        return jsonify({"success": False, "error": str(e)})

@app.route('/api/top_precipitation')
def get_top_precipitation():
    """Get top 10 cities with highest total precipitation"""
    try:
        db = get_db()
        collection = db[COLLECTION_NAME]
        
        pipeline = [
            {
                "$group": {
                    "_id": "$Location",
                    "total_precipitation": {"$sum": "$Precipitation_mm"},
                    "avg_precipitation": {"$avg": "$Precipitation_mm"},
                    "max_precipitation": {"$max": "$Precipitation_mm"},
                    "count": {"$sum": 1}
                }
            },
            {"$sort": {"total_precipitation": -1}},
            {"$limit": 10}
        ]
        
        cities = list(collection.aggregate(pipeline))
        
        result = []
        for idx, city in enumerate(cities, 1):
            result.append({
                "rank": idx,
                "city": city["_id"],
                "total_precipitation": round(city["total_precipitation"], 2),
                "avg_precipitation": round(city["avg_precipitation"], 2),
                "max_precipitation": round(city["max_precipitation"], 2),
                "records_count": city["count"]
            })
        
        return jsonify({"success": True, "cities": result})
        
    except Exception as e:
        return jsonify({"success": False, "error": str(e)})

@app.route('/api/search')
def search_records():
    """Search weather records by city"""
    try:
        city = request.args.get('city', '')
        limit = int(request.args.get('limit', 20))
        
        if not city:
            return jsonify({"success": False, "message": "City parameter required"})
        
        db = get_db()
        collection = db[COLLECTION_NAME]
        
        records = collection.find(
            {"Location": city},
            {"_id": 0}
        ).limit(limit)
        
        result = []
        for record in records:
            result.append({
                "location": record["Location"],
                "date_time": str(record["Date_Time"]),
                "temperature": round(record["Temperature_C"], 2),
                "humidity": round(record["Humidity_pct"], 2),
                "wind_speed": round(record["Wind_Speed_kmh"], 2),
                "precipitation": round(record["Precipitation_mm"], 2)
            })
        
        return jsonify({"success": True, "records": result, "count": len(result)})
        
    except Exception as e:
        return jsonify({"success": False, "error": str(e)})

@app.route('/api/chart/temperature_trends')
def chart_temperature_trends():
    """Generate temperature trends chart"""
    try:
        db = get_db()
        collection = db[COLLECTION_NAME]
        
        # Get data for top 5 cities
        pipeline = [
            {"$group": {"_id": "$Location", "avg_temp": {"$avg": "$Temperature_C"}}},
            {"$sort": {"avg_temp": -1}},
            {"$limit": 5}
        ]
        
        top_cities = [city["_id"] for city in collection.aggregate(pipeline)]
        
        # Get temperature data
        records = collection.find(
            {"Location": {"$in": top_cities}},
            {"_id": 0, "Location": 1, "Date_Time": 1, "Temperature_C": 1}
        )
        
        df = pd.DataFrame(list(records))
        df['Date_Time'] = pd.to_datetime(df['Date_Time'])
        df['date'] = df['Date_Time'].dt.date
        
        # Create plot
        plt.figure(figsize=(12, 6))
        
        for city in top_cities:
            city_data = df[df['Location'] == city].groupby('date')['Temperature_C'].mean()
            plt.plot(city_data.index, city_data.values, marker='o', label=city, linewidth=2)
        
        plt.xlabel('Date', fontsize=12, fontweight='bold')
        plt.ylabel('Average Temperature (°C)', fontsize=12, fontweight='bold')
        plt.title('Temperature Trends by City (Top 5 Warmest)', fontsize=14, fontweight='bold')
        plt.legend(loc='best')
        plt.grid(True, alpha=0.3)
        plt.xticks(rotation=45)
        plt.tight_layout()
        
        # Convert to base64
        buffer = BytesIO()
        plt.savefig(buffer, format='png', dpi=100, bbox_inches='tight')
        buffer.seek(0)
        image_base64 = base64.b64encode(buffer.getvalue()).decode()
        plt.close()
        
        return jsonify({"success": True, "image": f"data:image/png;base64,{image_base64}"})
        
    except Exception as e:
        return jsonify({"success": False, "error": str(e)})

@app.route('/api/chart/city_comparison')
def chart_city_comparison():
    """Generate city comparison bar chart"""
    try:
        db = get_db()
        collection = db[COLLECTION_NAME]
        
        pipeline = [
            {
                "$group": {
                    "_id": "$Location",
                    "avg_temp": {"$avg": "$Temperature_C"},
                    "avg_humidity": {"$avg": "$Humidity_pct"}
                }
            },
            {"$sort": {"avg_temp": -1}}
        ]
        
        cities = list(collection.aggregate(pipeline))
        
        city_names = [c["_id"] for c in cities]
        temps = [c["avg_temp"] for c in cities]
        
        # Create plot
        plt.figure(figsize=(12, 6))
        bars = plt.bar(city_names, temps, color='steelblue', edgecolor='black')
        
        # Add value labels on bars
        for bar in bars:
            height = bar.get_height()
            plt.text(bar.get_x() + bar.get_width()/2., height,
                    f'{height:.1f}°C', ha='center', va='bottom', fontweight='bold')
        
        plt.xlabel('City', fontsize=12, fontweight='bold')
        plt.ylabel('Average Temperature (°C)', fontsize=12, fontweight='bold')
        plt.title('Average Temperature by City', fontsize=14, fontweight='bold')
        plt.xticks(rotation=45, ha='right')
        plt.grid(True, alpha=0.3, axis='y')
        plt.tight_layout()
        
        # Convert to base64
        buffer = BytesIO()
        plt.savefig(buffer, format='png', dpi=100, bbox_inches='tight')
        buffer.seek(0)
        image_base64 = base64.b64encode(buffer.getvalue()).decode()
        plt.close()
        
        return jsonify({"success": True, "image": f"data:image/png;base64,{image_base64}"})
        
    except Exception as e:
        return jsonify({"success": False, "error": str(e)})

@app.route('/download/report')
def download_report():
    """Download the weather report"""
    report_path = os.path.join('output', 'weather_report.txt')
    if os.path.exists(report_path):
        return send_file(report_path, as_attachment=True, download_name='weather_report.txt')
    else:
        return jsonify({"success": False, "message": "Report not found. Run the pipeline first."})

@app.route('/download/visualization')
def download_visualization():
    """Download the visualization image"""
    viz_path = os.path.join('output', 'weather_visualization.png')
    if os.path.exists(viz_path):
        return send_file(viz_path, as_attachment=True, download_name='weather_visualization.png')
    else:
        return jsonify({"success": False, "message": "Visualization not found. Run the pipeline first."})

if __name__ == '__main__':
    print("=" * 80)
    print("🌤️  WEATHER DATA ANALYSIS - WEB DASHBOARD")
    print("=" * 80)
    print("\n✓ Starting Flask server...")
    print("✓ MongoDB connection: mongodb://localhost:27017/")
    print("✓ Database: weather_db")
    print("\n🌐 Dashboard URL: http://localhost:5000")
    print("\nPress CTRL+C to stop the server\n")
    print("=" * 80)
    
    app.run(debug=True, host='0.0.0.0', port=5000)
