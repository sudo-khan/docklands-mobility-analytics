import pandas as pd
import numpy as np
from datetime import datetime, timedelta

# Set seed for reproducible results
np.random.seed(101)

# Generate 6 months of 15-minute interval commuter data across 4 transit modes
start_date = datetime(2025, 1, 1, 6, 0)
intervals = 180 * 16 * 4  # 6 months, 16 hours/day (06:00 to 22:00), 15-min intervals (~11,520 timestamps)
timestamps = [start_date + timedelta(minutes=15*i) for i in range(intervals)]

transit_modes = ["Luas Red Line", "Dublin Bus 15b", "Dublinbikes Grand Canal", "DART Grand Canal Dock"]

data = []

for ts in timestamps:
    day_of_week = ts.weekday()
    hour = ts.hour
    minute = ts.minute
    is_weekday = 1 if day_of_week < 5 else 0
    
    for mode in transit_modes:
        base_passenger_flow = np.random.randint(10, 40)
        
        # Morning Commute Peak (08:00 - 09:30)
        if is_weekday and (hour == 8 or (hour == 9 and minute <= 30)):
            base_passenger_flow += np.random.randint(150, 350)
        # Evening Commute Peak (17:00 - 18:30)
        elif is_weekday and (hour == 17 or (hour == 18 and minute <= 30)):
            base_passenger_flow += np.random.randint(180, 400)
            
        # Mode-specific adjustments
        if "DART" in mode or "Luas" in mode:
            base_passenger_flow = int(base_passenger_flow * 1.4)
            
        occupancy_rate = min(100.0, round((base_passenger_flow / 450.0) * 100, 2))
        bottleneck_flag = 1 if occupancy_rate >= 85.0 else 0
        
        data.append({
            "timestamp": ts.strftime("%Y-%m-%d %H:%M:%S"),
            "transit_mode": mode,
            "passenger_count": base_passenger_flow,
            "occupancy_rate_pct": occupancy_rate,
            "is_weekday": is_weekday,
            "bottleneck_flag": bottleneck_flag
        })

df = pd.DataFrame(data)
df.to_csv("docklands_mobility.csv", index=False)
print(f"Dataset generated successfully with {len(df):,} records: docklands_mobility.csv")