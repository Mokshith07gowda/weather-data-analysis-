#!/usr/bin/env python3
"""
Script to visualize temperature trends for Indian cities
"""
import pandas as pd
import matplotlib.pyplot as plt

# Read the weather data
df = pd.read_csv('data/weather_sample.csv')
df['date'] = pd.to_datetime(df['date'])

# Create multiple plots
plt.figure(figsize=(15, 10))

# Plot 1: Temperature trends for major cities
plt.subplot(2, 1, 1)
for city in ['Mumbai', 'Delhi', 'Bangalore', 'Chennai']:
    city_data = df[df['station'] == city]
    plt.plot(city_data['date'], city_data['temperature'], marker='o', label=city)

plt.title('Temperature Trends in Major Indian Cities')
plt.xlabel('Date')
plt.ylabel('Temperature (°C)')
plt.grid(True)
plt.legend()
plt.xticks(rotation=45)

# Plot 2: Temperature vs Humidity for all cities
plt.subplot(2, 1, 2)
for city in df['station'].unique():
    city_data = df[df['station'] == city]
    plt.scatter(city_data['humidity'], city_data['temperature'], 
                label=city, alpha=0.6)

plt.title('Temperature vs Humidity by City')
plt.xlabel('Humidity (%)')
plt.ylabel('Temperature (°C)')
plt.grid(True)
plt.legend(bbox_to_anchor=(1.05, 1), loc='upper left')

plt.tight_layout()
plt.savefig('output/temperature_plot.png', bbox_inches='tight')
print("Temperature analysis plots saved as output/temperature_plot.png")