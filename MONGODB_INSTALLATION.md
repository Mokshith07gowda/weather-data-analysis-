# MongoDB Installation Guide for Windows

This guide will help you install and set up MongoDB Community Edition on Windows for the weather data analysis project.

## Prerequisites

- Windows 10 or later
- Administrator access
- At least 500 MB free disk space

## Installation Steps

### 1. Download MongoDB

1. Visit the official MongoDB download page:
   - https://www.mongodb.com/try/download/community

2. Select the following options:
   - **Version**: Latest stable release (e.g., 7.0.x or 6.0.x)
   - **Platform**: Windows
   - **Package**: MSI installer

3. Click **Download** and save the `.msi` file

### 2. Install MongoDB

1. Run the downloaded `.msi` installer file

2. Follow the installation wizard:
   - Click **Next** on the welcome screen
   - Accept the license agreement
   - Choose **Complete** installation type
   - **Service Configuration**:
     - ✓ Check "Install MongoDB as a Service"
     - Service Name: `MongoDB`
     - Data Directory: `C:\Program Files\MongoDB\Server\7.0\data\`
     - Log Directory: `C:\Program Files\MongoDB\Server\7.0\log\`
     - ✓ Check "Run service as Network Service user"
   - **MongoDB Compass** (optional):
     - ✓ You can install MongoDB Compass (GUI tool) or uncheck to skip

3. Click **Install** and wait for the installation to complete

4. Click **Finish** when installation is done

### 3. Verify MongoDB Installation

#### Option A: Using Command Prompt

1. Open Command Prompt as Administrator

2. Check if MongoDB service is running:
   ```cmd
   sc query MongoDB
   ```
   You should see `STATE: 4 RUNNING`

3. Verify MongoDB installation:
   ```cmd
   mongo --version
   ```
   or
   ```cmd
   mongod --version
   ```

#### Option B: Using Services

1. Press `Win + R`, type `services.msc`, and press Enter

2. Look for **MongoDB** in the services list

3. Make sure:
   - Status: **Running**
   - Startup Type: **Automatic**

### 4. Configure MongoDB (Optional)

#### Add MongoDB to PATH

To use MongoDB commands from any location:

1. Right-click **This PC** → **Properties**

2. Click **Advanced system settings** → **Environment Variables**

3. Under **System variables**, find and select **Path**, then click **Edit**

4. Click **New** and add:
   ```
   C:\Program Files\MongoDB\Server\7.0\bin
   ```
   (Adjust version number if different)

5. Click **OK** on all windows

6. Restart Command Prompt and verify:
   ```cmd
   mongo --version
   ```

### 5. Connect to MongoDB

#### Using mongo shell (Legacy)

```cmd
mongo
```

#### Using mongosh (New Shell)

If you have MongoDB 6.0+, use `mongosh`:

```cmd
mongosh
```

Once connected, you should see:
```
test>
```

Type `exit` to quit the shell.

### 6. Test MongoDB Connection

Create a test Python script to verify connection:

```python
from pymongo import MongoClient

try:
    client = MongoClient('mongodb://localhost:27017/')
    db = client.test_database
    print("✓ Successfully connected to MongoDB!")
    print(f"  Server version: {client.server_info()['version']}")
    client.close()
except Exception as e:
    print(f"✗ Connection failed: {e}")
```

Run it:
```cmd
python test_mongodb.py
```

## Troubleshooting

### MongoDB Service Not Starting

1. **Check if port 27017 is already in use**:
   ```cmd
   netstat -ano | findstr :27017
   ```

2. **Manually start the service**:
   ```cmd
   net start MongoDB
   ```

3. **Check MongoDB logs**:
   - Location: `C:\Program Files\MongoDB\Server\7.0\log\mongod.log`
   - Look for error messages

### Connection Refused Error

1. Verify MongoDB service is running:
   ```cmd
   sc query MongoDB
   ```

2. Check firewall settings - MongoDB uses port 27017

3. Try connecting with explicit host:
   ```python
   MongoClient('mongodb://localhost:27017/')
   ```

### Permission Errors

1. Make sure data directory exists and has proper permissions:
   ```cmd
   mkdir "C:\data\db"
   ```

2. Run Command Prompt as Administrator

### pymongo Not Found

Install the Python MongoDB driver:
```cmd
pip install pymongo
```

## Using MongoDB with Weather Project

### 1. Start MongoDB (if not running)

```cmd
net start MongoDB
```

### 2. Upload Weather Data

```cmd
python upload_to_mongodb.py data\weather_data.csv
```

### 3. Run Complete Pipeline

```cmd
python run_mongodb_pipeline.py
```

### 4. View Results

- Report: `output\weather_report.txt`
- Visualization: `output\weather_visualization.png`

### 5. Query MongoDB Directly (Optional)

Using mongosh:
```javascript
use weather_db
db.weather_data.countDocuments()
db.weather_data.find({Location: "New York"}).limit(5)
db.weather_data.aggregate([
  {$group: {_id: "$Location", avgTemp: {$avg: "$Temperature_C"}}}
])
```

## Uninstallation (if needed)

1. Stop MongoDB service:
   ```cmd
   net stop MongoDB
   ```

2. Uninstall via Windows Settings:
   - Settings → Apps → MongoDB → Uninstall

3. Manually delete data directories (optional):
   - `C:\Program Files\MongoDB\`
   - `C:\data\db\`

## Additional Resources

- **Official Documentation**: https://docs.mongodb.com/manual/
- **MongoDB University** (Free courses): https://university.mongodb.com/
- **Python Driver Documentation**: https://pymongo.readthedocs.io/

## Next Steps

After installation:
1. ✓ Verify MongoDB service is running
2. ✓ Test Python connection with pymongo
3. ✓ Run `upload_to_mongodb.py` to load weather data
4. ✓ Run `run_mongodb_pipeline.py` to generate analysis

---

**Note**: This guide is for MongoDB Community Edition (free and open-source). For production use, consider MongoDB Atlas (cloud-hosted) or MongoDB Enterprise.
