# 🌤️ How to Run Your Weather Dashboard

## ⚡ Quick Start (EASIEST METHOD)

### Just double-click this file:
```
start_dashboard.bat
```

Then open Chrome and go to: **http://localhost:5000**

---

## 📋 Manual Method

### Step 1: Check MongoDB is Running
```cmd
sc query MongoDB
```
- Should show: `STATE: 4 RUNNING`
- If not running: `net start MongoDB`

### Step 2: Start the Dashboard
```cmd
python app.py
```
OR
```cmd
.venv\Scripts\python.exe app.py
```

### Step 3: Open in Browser
Go to: **http://localhost:5000**

---

## ❌ Common Mistakes

### WRONG: Using VS Code "Go Live" Button
- ❌ This opens `http://127.0.0.1:5500`
- ❌ This WILL NOT WORK
- ❌ Data will keep loading forever

### CORRECT: Using Flask Server
- ✅ Run `start_dashboard.bat` or `python app.py`
- ✅ Open `http://localhost:5000`
- ✅ Data will load properly

---

## 🔧 Troubleshooting

### Dashboard won't load / Shows "Loading..."

1. **Check if Flask is running:**
   - Look for terminal showing "Running on http://127.0.0.1:5000"
   - Should say "Debugger is active"

2. **Check MongoDB:**
   ```cmd
   sc query MongoDB
   ```

3. **Run diagnostic test:**
   ```cmd
   python test_dashboard.py
   ```

4. **Check browser console (F12):**
   - Open Chrome DevTools
   - Go to Console tab
   - Look for red errors

### "Cannot connect" error

- Make sure you're accessing `http://localhost:5000`
- NOT `http://127.0.0.1:5500` (Live Server)
- Stop VS Code Live Server if it's running

### Data shows "-" or empty

- MongoDB might not have data
- Run: `python run_mongodb_pipeline.py`
- This uploads data to MongoDB

---

## 📊 Dashboard Features

Once loaded, you'll see:

1. **Statistics Cards** (top)
   - Total Records
   - Temperature_C
   - Humidity_pct
   - Precipitation_mm
   - Wind_Speed_kmh

2. **Temperature Trends Chart**
   - Line chart for top 5 cities

3. **City Comparison Chart**
   - Bar chart comparing cities

4. **City Statistics Table**
   - All cities with detailed metrics

5. **Top Records Table**
   - 10 hottest weather records

6. **Search Feature**
   - Search by city
   - View specific city data

7. **Download Options**
   - Download text report
   - Download visualizations

---

## 💡 Tips

- Keep the terminal window open while using the dashboard
- Press `Ctrl+C` in terminal to stop the server
- Refresh browser (F5) if data doesn't update
- Use Chrome or Edge for best compatibility

---

## 🆘 Still Having Issues?

Run this command to diagnose:
```cmd
python test_dashboard.py
```

This will tell you exactly what's wrong:
- ✓ MongoDB connection
- ✓ Flask server status
- ✓ Port availability
- ✓ Data availability

---

**Remember:** Always use `http://localhost:5000`, NOT Live Server!
