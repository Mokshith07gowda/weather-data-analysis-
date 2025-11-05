# Weather Data Analysis - Web Dashboard Guide

## 🌐 Accessing the Web UI

### Quick Start

1. **Make sure MongoDB is running:**
   ```cmd
   sc query MongoDB
   ```

2. **Start the web server:**
   ```cmd
   python app.py
   ```

3. **Open your browser and go to:**
   ```
   http://localhost:5000
   ```

## 📊 Dashboard Features

### 1. **Statistics Overview**
- Total records count
- Average temperature across all cities
- Average humidity
- Average wind speed

### 2. **Interactive Charts**
- **Temperature Trends**: Line chart showing temperature trends for the top 5 warmest cities
- **City Comparison**: Bar chart comparing average temperatures across all cities

### 3. **Data Tables**
- **City-wise Statistics**: Complete breakdown of weather metrics for each city
  - Record count
  - Average, min, and max temperatures
  - Average humidity
  
- **Top Records**: The 10 hottest weather records with all details

### 4. **Search Functionality**
- Search weather data by city
- View up to 20 recent records for any selected city
- Real-time data from MongoDB

### 5. **Download Options**
- Download the full weather report (TXT format)
- Download visualizations (PNG format)

## 🎨 UI Features

- **Responsive Design**: Works on desktop, tablet, and mobile
- **Real-time Data**: All data is fetched live from MongoDB
- **Beautiful Gradient Theme**: Modern purple gradient design
- **Smooth Animations**: Hover effects and transitions
- **Loading Indicators**: Shows progress while fetching data

## 🔧 API Endpoints

The web app provides several REST API endpoints:

### Statistics
- `GET /api/stats` - Overall statistics
- `GET /api/cities` - City-wise statistics
- `GET /api/top_records?limit=10` - Top weather records

### Search
- `GET /api/search?city=CityName&limit=20` - Search by city

### Charts
- `GET /api/chart/temperature_trends` - Temperature trends chart
- `GET /api/chart/city_comparison` - City comparison chart

### Downloads
- `GET /download/report` - Download text report
- `GET /download/visualization` - Download visualization image

## 🛠️ Customization

### Change Port
Edit `app.py` and modify the port number:
```python
app.run(debug=True, host='0.0.0.0', port=5000)  # Change 5000 to your port
```

### Modify Theme Colors
Edit `templates/index.html` and change the CSS variables:
```css
background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
```

### Add More Charts
Add new API endpoints in `app.py` and corresponding frontend code in `index.html`

## 📱 Screenshots

### Dashboard Home
- Statistics cards with key metrics
- Interactive charts
- Responsive layout

### Data Tables
- Sortable columns
- Hover effects
- Clean design

### Search Feature
- Dropdown city selection
- Instant results
- Detailed weather information

## 🚀 Performance

- **Fast Loading**: Charts and data load asynchronously
- **Efficient Queries**: MongoDB indexes ensure quick data retrieval
- **Caching**: Static assets are cached for better performance

## 🔒 Security Notes

- This is a development server - not suitable for production
- For production, use a WSGI server like Gunicorn or uWSGI
- Add authentication if deploying publicly
- Configure CORS if accessing from different domains

## 💡 Tips

1. **Keep MongoDB running** while using the dashboard
2. **Refresh the page** to see updated data
3. **Use Chrome/Edge** for best compatibility
4. **Check browser console** for any errors

## 🐛 Troubleshooting

### Dashboard doesn't load
- Check if MongoDB is running: `sc query MongoDB`
- Verify Flask is running on port 5000
- Check firewall settings

### No data displayed
- Run the pipeline first: `python run_mongodb_pipeline.py`
- Ensure MongoDB has data: `python check_mongodb_data.py`

### Charts not showing
- Check browser console for errors
- Ensure matplotlib is installed
- Verify MongoDB connection

## 📞 Support

For issues or questions:
1. Check the console output for errors
2. Verify all dependencies are installed
3. Ensure MongoDB is running and accessible

---

**Enjoy your Weather Data Analysis Dashboard! 🌤️**
