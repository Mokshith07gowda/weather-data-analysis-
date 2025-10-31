@echo off
set PYTHON_EXE="C:/Users/MOKSHITH KY GOWDA/OneDrive/Desktop/simple project/big data/weather/.venv/Scripts/python.exe"

echo Running daily average temperature analysis...
%PYTHON_EXE% mappers/mapper_avg_temp.py < data/weather_sample.csv > output/avg_temp.txt
sort output/avg_temp.txt > output/avg_temp_sorted.txt
%PYTHON_EXE% reducers/reducer_avg_temp.py < output/avg_temp_sorted.txt > output/final_avg_temp.txt

echo Running monthly maximum temperature analysis...
%PYTHON_EXE% mappers/mapper_monthly_max.py < data/weather_sample.csv > output/monthly_max.txt
sort output/monthly_max.txt > output/monthly_max_sorted.txt
%PYTHON_EXE% reducers/reducer_monthly_max.py < output/monthly_max_sorted.txt > output/final_monthly_max.txt

echo Running missing values analysis...
%PYTHON_EXE% mappers/mapper_missing_count.py < data/weather_sample.csv > output/missing_count.txt
sort output/missing_count.txt > output/missing_count_sorted.txt
%PYTHON_EXE% reducers/reducer_missing_count.py < output/missing_count_sorted.txt > output/final_missing_count.txt

echo Generating visualization...
%PYTHON_EXE% visualize_results.py

echo Done! Check the output directory for results.