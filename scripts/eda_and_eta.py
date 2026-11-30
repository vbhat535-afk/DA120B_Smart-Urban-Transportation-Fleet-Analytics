import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, r2_score

df = pd.read_csv("data/cleaned_fleet_telemetry.csv")

# 1. Exploratory Data Analysis Summary
print("--- Average Speed by Traffic Density ---")
print(df.groupby("traffic_density")["speed_kmh"].mean())

print("\n--- Average Passengers by Route ---")
print(df.groupby("route_id")["passenger_count"].mean())

# 2. Predictive ETA Model
features = pd.get_dummies(df[["distance_remaining_km", "hour", "passenger_count", "traffic_density", "weather_condition"]], drop_first=True)
target = df["eta_minutes"]

X_train, X_test, y_train, y_test = train_test_split(features, target, test_size=0.2, random_state=42)

model = LinearRegression()
model.fit(X_train, y_train)
predictions = model.predict(X_test)

print(f"\nModel R2 Score: {r2_score(y_test, predictions):.3f}")
print(f"Mean Absolute Error (MAE): {mean_absolute_error(y_test, predictions):.2f} minutes")
