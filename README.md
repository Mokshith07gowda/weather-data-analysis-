# Weather Data Analysis using MongoDB# Weather Data Analysis using Hadoop Streaming



This project performs comprehensive weather data analysis using MongoDB for data storage and Python for processing and visualization.This project demonstrates MapReduce analysis of weather data using Hadoop Streaming with Python mappers and reducers.



## Project Overview## Project Structure



Analyzes 1,000,000 weather records from 10 major US cities stored in MongoDB, generating statistical reports and visualizations of temperature, humidity, wind speed, and precipitation patterns.```

weather/

## Project Structure├── data/

│   └── weather_sample.csv       # Sample weather data

```├── mappers/

weather/│   ├── mapper_avg_temp.py      # Daily average temperature mapper

├── data/│   ├── mapper_monthly_max.py   # Monthly maximum temperature mapper

│   └── weather_data.csv          # Source weather data (1M records)│   └── mapper_missing_count.py # Missing values counter mapper

├── output/├── reducers/

│   ├── weather_report.txt        # Generated analysis report│   ├── reducer_avg_temp.py     # Daily average temperature reducer

│   └── weather_visualization.png # Temperature and humidity charts│   ├── reducer_monthly_max.py  # Monthly maximum temperature reducer

├── upload_to_mongodb.py          # Upload CSV data to MongoDB│   └── reducer_missing_count.py# Missing values counter reducer

├── generate_report_mongodb.py    # Generate weather analysis report├── output/                     # Output directory for results

├── visualize_results_mongodb.py  # Create visualizations├── run_all.sh                 # Script to run all MapReduce jobs

├── run_mongodb_pipeline.py       # Complete automated pipeline└── visualize_results.py       # Script to plot temperature data

├── MONGODB_INSTALLATION.md       # MongoDB installation guide```

├── requirements.txt              # Python dependencies

└── README.md                     # This file## Data Format

```

The `weather_sample.csv` file contains the following columns:

## Data Format- date: Date of observation (YYYY-MM-DD)

- station: Weather station ID

The `weather_data.csv` file contains:- temperature: Temperature in Celsius

- **Location**: City name (New York, Los Angeles, Chicago, Houston, etc.)- humidity: Relative humidity (%)

- **Date_Time**: Timestamp of observation- pressure: Atmospheric pressure (hPa)

- **Temperature_C**: Temperature in Celsius- wind_speed: Wind speed (m/s)

- **Humidity_pct**: Relative humidity percentage- precipitation: Precipitation (mm)

- **Wind_Speed_kmh**: Wind speed in km/h

- **Precipitation_mm**: Precipitation in millimeters## Prerequisites



## Prerequisites1. Java 8 or higher

2. Python 3.6+ with pandas and matplotlib

### Required Software3. Hadoop 3.x installed in pseudo-distributed mode

1. **MongoDB Community Edition 8.x** or higher

   - See `MONGODB_INSTALLATION.md` for detailed installation instructions## Setting Up Hadoop (Pseudo-distributed Mode)

2. **Python 3.10+** with pip

1. Download and extract Hadoop

### Python Dependencies2. Configure core-site.xml, hdfs-site.xml, mapred-site.xml, and yarn-site.xml

3. Format HDFS: `hdfs namenode -format`

Install required packages:4. Start Hadoop services:

```bash   ```bash

pip install -r requirements.txt   start-dfs.sh

```   start-yarn.sh

   ```

Or manually:

```bash## Python Dependencies

pip install pandas>=2.0.0 matplotlib>=3.0.0 seaborn>=0.12.0 pymongo>=4.0.0

```Install required Python packages:

```bash

## Quick Startpip install pandas matplotlib

```

### 1. Install MongoDB

## Making Scripts Executable

Follow the comprehensive guide in `MONGODB_INSTALLATION.md`, or quick steps:

Make all Python scripts and shell script executable:

**Windows:**```bash

1. Download MongoDB MSI installer from https://www.mongodb.com/try/download/communitychmod +x mappers/*.py reducers/*.py run_all.sh visualize_results.py

2. Run installer and choose "Complete" installation```

3. Install as a Windows Service

4. Verify installation: `mongod --version`## Running the Analysis



**Verify MongoDB is running:**1. Run all MapReduce jobs:

```cmd   ```bash

sc query MongoDB   ./run_all.sh

```   ```



### 2. Install Python Dependencies2. Visualize results:

   ```bash

```bash   python visualize_results.py

pip install -r requirements.txt   ```

```

## Local Testing Without Hadoop

### 3. Run the Complete Pipeline

You can test the MapReduce jobs locally using Unix pipes:

```bash

python run_mongodb_pipeline.py```bash

```# Test daily average temperature

cat data/weather_sample.csv | python mappers/mapper_avg_temp.py | sort | python reducers/reducer_avg_temp.py > output/local_avg_temp.txt

This will:

1. ✓ Upload 1,000,000 weather records to MongoDB# Test monthly maximum temperature

2. ✓ Generate comprehensive analysis reportcat data/weather_sample.csv | python mappers/mapper_monthly_max.py | sort | python reducers/reducer_monthly_max.py > output/local_monthly_max.txt

3. ✓ Create temperature and humidity visualizations

# Test missing values count

## Individual Scriptscat data/weather_sample.csv | python mappers/mapper_missing_count.py | sort | python reducers/reducer_missing_count.py > output/local_missing_count.txt

```

### Upload Data to MongoDB

## Expected Output Format

```bash

python upload_to_mongodb.py data/weather_data.csv1. Daily Average Temperature:

```   ```

   2023-01-01,STAT001    23.50

**Features:**   2023-01-01,STAT002    22.10

- Clears existing data before inserting   ```

- Creates indexes on Location, Date_Time, and Temperature_C

- Displays sample record after upload2. Monthly Maximum Temperature:

   ```

### Generate Analysis Report   2023-01,STAT001    24.20

   2023-01,STAT002    22.30

```bash   ```

python generate_report_mongodb.py output/weather_report.txt

```3. Missing Values Count:

   ```

**Report includes:**   temperature    2

- Top 10 weather records sorted by temperature   humidity       0

- City-wise statistics (avg, min, max temp, humidity, wind, precipitation)   pressure       1

- Overall weather statistics with standard deviation   wind_speed     1

   precipitation  0

### Create Visualizations   ```



```bash## Environment Variables

python visualize_results_mongodb.py output/weather_visualization.png

```Add these to your .bashrc or equivalent:

```bash

**Generates:**export HADOOP_HOME=/usr/local/hadoop

- Temperature trends for top 5 warmest citiesexport PATH=$PATH:$HADOOP_HOME/bin:$HADOOP_HOME/sbin

- Temperature vs Humidity scatter plot (daily averages)```

## MongoDB Configuration

**Default settings:**
- URI: `mongodb://localhost:27017/`
- Database: `weather_db`
- Collection: `weather_data`

**Custom configuration:**
```bash
python run_mongodb_pipeline.py data/weather_data.csv mongodb://localhost:27017/ custom_db custom_collection output
```

## Output Files

After running the pipeline:

### 1. Weather Report (`output/weather_report.txt`)
```
Weather Data Analysis Report (from MongoDB)
====================================================================================================

1. Top Weather Records (Sorted by Temperature)
----------------------------------------------------------------------------------------------------
    Date    |      City      |  Temp(°C)  |  Humid(%)  | Wind(km/h)  |  Rain(mm)  
----------------------------------------------------------------------------------------------------
 2024-11-28 |    Phoenix     |    39.9    |    23.4    |     8.5     |    0.0     
 ...

2. City-wise Weather Summary
3. Overall Weather Statistics
```

### 2. Visualizations (`output/weather_visualization.png`)
- **Top Chart**: Temperature trends by city over time
- **Bottom Chart**: Temperature vs Humidity relationship

## Querying MongoDB Directly

### Using mongosh (MongoDB Shell)

```javascript
// Connect to database
use weather_db

// Count total records
db.weather_data.countDocuments()

// Find records for a specific city
db.weather_data.find({Location: "New York"}).limit(5)

// Average temperature by city
db.weather_data.aggregate([
  {$group: {
    _id: "$Location", 
    avgTemp: {$avg: "$Temperature_C"},
    maxTemp: {$max: "$Temperature_C"}
  }}
])

// Hottest day
db.weather_data.find().sort({Temperature_C: -1}).limit(1)
```

### Using Python

```python
from pymongo import MongoClient

client = MongoClient('mongodb://localhost:27017/')
db = client.weather_db
collection = db.weather_data

# Query examples
records = collection.find({"Location": "Chicago"}).limit(10)
avg_temp = collection.aggregate([
    {"$group": {"_id": "$Location", "avg": {"$avg": "$Temperature_C"}}}
])
```

## Troubleshooting

### MongoDB Connection Error

**Problem:** `ServerSelectionTimeoutError: localhost:27017`

**Solutions:**
1. Check if MongoDB service is running:
   ```cmd
   sc query MongoDB
   ```
2. Start MongoDB service:
   ```cmd
   net start MongoDB
   ```

### Python Module Not Found

**Problem:** `ModuleNotFoundError: No module named 'pandas'`

**Solution:**
```bash
pip install -r requirements.txt
```

### Port Already in Use

**Problem:** MongoDB won't start, port 27017 busy

**Solution:**
```cmd
netstat -ano | findstr :27017
```
Kill the process or configure MongoDB to use a different port.

## Performance Notes

- **Data Volume**: 1,000,000 records
- **Upload Time**: ~10-30 seconds (depends on system)
- **Query Time**: <1 second (with indexes)
- **Indexes**: Created on Location, Date_Time, Temperature_C for optimal performance

## Project Architecture

```
┌─────────────────┐
│  CSV Data File  │
└────────┬────────┘
         │
         ↓
┌─────────────────┐     ┌──────────────┐
│  upload_to_     │────→│   MongoDB    │
│  mongodb.py     │     │  weather_db  │
└─────────────────┘     └──────┬───────┘
                               │
                    ┌──────────┴──────────┐
                    ↓                     ↓
         ┌──────────────────┐  ┌─────────────────┐
         │ generate_report_ │  │  visualize_     │
         │   mongodb.py     │  │  results.py     │
         └─────────┬────────┘  └────────┬────────┘
                   ↓                     ↓
         ┌─────────────────┐  ┌─────────────────┐
         │ weather_report  │  │ weather_visual- │
         │     .txt        │  │  ization.png    │
         └─────────────────┘  └─────────────────┘
```

## License

This project is for educational purposes.

## Author

Weather Data Analysis - MongoDB Edition
