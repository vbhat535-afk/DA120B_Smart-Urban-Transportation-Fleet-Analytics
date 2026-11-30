import pandas as pd
import numpy as np
import random
from datetime import datetime, timedelta

np.random.seed(42)
random.seed(42)

NUM_RECORDS = 10000
VEHICLES = [f"KA01-F-{1000 + i}" for i in range(50)]
ROUTES = ["R101_Majestic_Whitefield", "R202_ElectronicCity_Hebbal", "R303_Indiranagar_Yelahanka", "R404_Koramangala_Yeshwanthpur"]
WEATHER = ["Clear", "Cloudy", "Light Rain", "Heavy Rain"]
BASE_LAT, BASE_LON = 12.9716, 77.5946

start_time = datetime(2026, 11, 1, 6, 0, 0)
data = []

for _ in range(NUM_RECORDS):
    vehicle = random.choice(VEHICLES)
    route = random.choice(ROUTES)
    timestamp = start_time + timedelta(minutes=random.randint(0, 10080))
    hour = timestamp.hour
    
    if (8 <= hour <= 11) or (17 <= hour <= 21):
        traffic = random.choice(["High", "Severe"])
        speed = round(np.random.normal(14, 4), 2)
        passengers = random.randint(35, 65)
    else:
        traffic = random.choice(["Low", "Moderate"])
        speed = round(np.random.normal(32, 6), 2)
        passengers = random.randint(8, 35)
        
    lat = round(BASE_LAT + np.random.uniform(-0.12, 0.12), 6)
    lon = round(BASE_LON + np.random.uniform(-0.12, 0.12), 6)
    weather = random.choices(WEATHER, weights=[0.5, 0.25, 0.15, 0.1])[0]
    distance_remaining_km = round(random.uniform(1.0, 25.0), 2)
    
    if random.random() < 0.02:
        speed = -5.0
    if random.random() < 0.02:
        lat = np.nan
        
    data.append([vehicle, route, timestamp, lat, lon, speed, passengers, traffic, weather, distance_remaining_km])

cols = ["vehicle_id", "route_id", "timestamp", "latitude", "longitude", "speed_kmh", "passenger_count", "traffic_density", "weather_condition", "distance_remaining_km"]
df = pd.DataFrame(data, columns=cols)
df.to_csv("data/raw_fleet_telemetry.csv", index=False)
print("Saved raw_fleet_telemetry.csv")
