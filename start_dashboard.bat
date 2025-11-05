@echo off
echo ================================================================================
echo WEATHER DASHBOARD - STARTUP SCRIPT
echo ================================================================================
echo.
echo Step 1: Checking MongoDB...
sc query MongoDB | findstr "RUNNING"
if %errorlevel% neq 0 (
    echo [ERROR] MongoDB is not running!
    echo Please start MongoDB first: net start MongoDB
    pause
    exit
)
echo [OK] MongoDB is running
echo.

echo Step 2: Starting Flask Server...
echo.
echo Dashboard will be available at: http://localhost:5000
echo.
echo Press Ctrl+C to stop the server
echo ================================================================================
echo.

.venv\Scripts\python.exe app.py
