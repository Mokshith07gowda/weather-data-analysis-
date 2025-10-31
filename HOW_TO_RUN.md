# How to Run the Weather Data Analysis Project

## Step-by-Step Guide for Students

### 1. Setup (One-time only)

1. Install Required Software:
   - Install Python from [python.org](https://python.org)
   - Install Visual Studio Code from [code.visualstudio.com](https://code.visualstudio.com)

2. Open the Project:
   - Open Visual Studio Code
   - Go to File → Open Folder
   - Navigate to the 'weather' folder
   - Click 'Select Folder'

3. Install Required Python Packages:
   - Open a new terminal in VS Code (Terminal → New Terminal)
   - Run this command:
     ```
     pip install -r requirements.txt
     ```

### 2. Running the Analysis

1. In VS Code's terminal, run this command:
   ```
   .\run_local.bat
   ```

2. The program will:
   - Process the weather data
   - Create several output files
   - Generate a temperature visualization

### 3. View the Results

After running the analysis, you can find the results in the `output` folder:

1. Open these files to see the results:
   - `final_avg_temp.txt` - Daily average temperatures
   - `final_monthly_max.txt` - Monthly maximum temperatures
   - `final_missing_count.txt` - Count of missing values
   - `temperature_plot.png` - Graph of temperature data

### 4. Understanding the Output

1. Daily Average Temperatures (`final_avg_temp.txt`):
   - Shows average temperature for each station by date
   - Format: `date,station    average_temperature`

2. Monthly Maximum Temperatures (`final_monthly_max.txt`):
   - Shows highest temperature for each station by month
   - Format: `YYYY-MM,station    max_temperature`

3. Missing Values Count (`final_missing_count.txt`):
   - Shows how many missing values are in each column
   - Format: `column_name    count`

### Common Issues and Solutions

1. If you see "python not recognized":
   - Make sure Python is installed
   - Restart VS Code

2. If packages fail to install:
   - Try running: `python -m pip install -r requirements.txt`

3. If the plot doesn't appear:
   - Check the `output` folder for `temperature_plot.png`
   - Make sure matplotlib is installed correctly

### Need Help?

If you encounter any issues:
1. Make sure all required software is installed
2. Check that all files are in the correct folders
3. Try closing and reopening VS Code
4. Ask your teacher for assistance with any error messages