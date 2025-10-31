# Weather Data Analysis using Hadoop Streaming

This project demonstrates MapReduce analysis of weather data using Hadoop Streaming with Python mappers and reducers.

## Project Structure

```
weather/
├── data/
│   └── weather_sample.csv       # Sample weather data
├── mappers/
│   ├── mapper_avg_temp.py      # Daily average temperature mapper
│   ├── mapper_monthly_max.py   # Monthly maximum temperature mapper
│   └── mapper_missing_count.py # Missing values counter mapper
├── reducers/
│   ├── reducer_avg_temp.py     # Daily average temperature reducer
│   ├── reducer_monthly_max.py  # Monthly maximum temperature reducer
│   └── reducer_missing_count.py# Missing values counter reducer
├── output/                     # Output directory for results
├── run_all.sh                 # Script to run all MapReduce jobs
└── visualize_results.py       # Script to plot temperature data
```

## Data Format

The `weather_sample.csv` file contains the following columns:
- date: Date of observation (YYYY-MM-DD)
- station: Weather station ID
- temperature: Temperature in Celsius
- humidity: Relative humidity (%)
- pressure: Atmospheric pressure (hPa)
- wind_speed: Wind speed (m/s)
- precipitation: Precipitation (mm)

## Prerequisites

1. Java 8 or higher
2. Python 3.6+ with pandas and matplotlib
3. Hadoop 3.x installed in pseudo-distributed mode

## Setting Up Hadoop (Pseudo-distributed Mode)

1. Download and extract Hadoop
2. Configure core-site.xml, hdfs-site.xml, mapred-site.xml, and yarn-site.xml
3. Format HDFS: `hdfs namenode -format`
4. Start Hadoop services:
   ```bash
   start-dfs.sh
   start-yarn.sh
   ```

## Python Dependencies

Install required Python packages:
```bash
pip install pandas matplotlib
```

## Making Scripts Executable

Make all Python scripts and shell script executable:
```bash
chmod +x mappers/*.py reducers/*.py run_all.sh visualize_results.py
```

## Running the Analysis

1. Run all MapReduce jobs:
   ```bash
   ./run_all.sh
   ```

2. Visualize results:
   ```bash
   python visualize_results.py
   ```

## Local Testing Without Hadoop

You can test the MapReduce jobs locally using Unix pipes:

```bash
# Test daily average temperature
cat data/weather_sample.csv | python mappers/mapper_avg_temp.py | sort | python reducers/reducer_avg_temp.py > output/local_avg_temp.txt

# Test monthly maximum temperature
cat data/weather_sample.csv | python mappers/mapper_monthly_max.py | sort | python reducers/reducer_monthly_max.py > output/local_monthly_max.txt

# Test missing values count
cat data/weather_sample.csv | python mappers/mapper_missing_count.py | sort | python reducers/reducer_missing_count.py > output/local_missing_count.txt
```

## Expected Output Format

1. Daily Average Temperature:
   ```
   2023-01-01,STAT001    23.50
   2023-01-01,STAT002    22.10
   ```

2. Monthly Maximum Temperature:
   ```
   2023-01,STAT001    24.20
   2023-01,STAT002    22.30
   ```

3. Missing Values Count:
   ```
   temperature    2
   humidity       0
   pressure       1
   wind_speed     1
   precipitation  0
   ```

## Environment Variables

Add these to your .bashrc or equivalent:
```bash
export HADOOP_HOME=/usr/local/hadoop
export PATH=$PATH:$HADOOP_HOME/bin:$HADOOP_HOME/sbin
```