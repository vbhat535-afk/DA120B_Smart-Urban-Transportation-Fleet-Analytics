import pandas as pd

df = pd.read_csv("data/raw_fleet_telemetry.csv")

# 1. Drop missing GPS coordinates
df = df.dropna(subset=["latitude", "longitude"])

# 2. Remove invalid negative or zero speeds
df = df[df["speed_kmh"] > 1.0].copy()

# 3. Feature Engineering: Extract hour and compute ETA in minutes
df["timestamp"] = pd.to_datetime(df["timestamp"])
df["hour"] = df["timestamp"].dt.hour
df["eta_minutes"] = round((df["distance_remaining_km"] / df["speed_kmh"]) * 60, 2)

df.to_csv("data/cleaned_fleet_telemetry.csv", index=False)
print(f"Cleaned dataset saved with {len(df)} valid records.")
