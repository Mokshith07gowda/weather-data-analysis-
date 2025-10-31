#!/bin/bash
# Script to run all MapReduce jobs for weather data analysis

# Set Hadoop-related environment variables (adjust these paths as needed)
export HADOOP_HOME=/usr/local/hadoop
export PATH=$PATH:$HADOOP_HOME/bin:$HADOOP_HOME/sbin

# HDFS paths
INPUT_PATH=/weather/input
OUTPUT_BASE=/weather/output

# Create HDFS directories
echo "Creating HDFS directories..."
hadoop fs -mkdir -p $INPUT_PATH
hadoop fs -mkdir -p $OUTPUT_BASE

# Upload data to HDFS
echo "Uploading data to HDFS..."
hadoop fs -put -f data/weather_sample.csv $INPUT_PATH/

# Run daily average temperature job
echo "Running daily average temperature analysis..."
hadoop jar $HADOOP_HOME/share/hadoop/tools/lib/hadoop-streaming-*.jar \
    -files mappers/mapper_avg_temp.py,reducers/reducer_avg_temp.py \
    -mapper "python3 mapper_avg_temp.py" \
    -reducer "python3 reducer_avg_temp.py" \
    -input $INPUT_PATH/weather_sample.csv \
    -output $OUTPUT_BASE/avg_temp

# Run monthly maximum temperature job
echo "Running monthly maximum temperature analysis..."
hadoop jar $HADOOP_HOME/share/hadoop/tools/lib/hadoop-streaming-*.jar \
    -files mappers/mapper_monthly_max.py,reducers/reducer_monthly_max.py \
    -mapper "python3 mapper_monthly_max.py" \
    -reducer "python3 reducer_monthly_max.py" \
    -input $INPUT_PATH/weather_sample.csv \
    -output $OUTPUT_BASE/monthly_max

# Run missing values count job
echo "Running missing values analysis..."
hadoop jar $HADOOP_HOME/share/hadoop/tools/lib/hadoop-streaming-*.jar \
    -files mappers/mapper_missing_count.py,reducers/reducer_missing_count.py \
    -mapper "python3 mapper_missing_count.py" \
    -reducer "python3 reducer_missing_count.py" \
    -input $INPUT_PATH/weather_sample.csv \
    -output $OUTPUT_BASE/missing_count

# Create output directory locally
mkdir -p output

# Get results from HDFS
echo "Retrieving results from HDFS..."
hadoop fs -get $OUTPUT_BASE/avg_temp/part-00000 output/avg_temp
hadoop fs -get $OUTPUT_BASE/monthly_max/part-00000 output/monthly_max
hadoop fs -get $OUTPUT_BASE/missing_count/part-00000 output/missing_count

echo "All jobs completed. Results are in the output directory."