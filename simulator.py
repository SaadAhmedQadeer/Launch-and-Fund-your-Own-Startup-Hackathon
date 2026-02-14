import time
import random
import pandas as pd
from datetime import datetime

def generate_robot_data():
    """Simulates data from a fleet of 3 autonomous robots."""
    robots = ['Robot-Alpha', 'Robot-Beta', 'Robot-Gamma']
    data = []
    
    for robot in robots:
        # Simulate sensor readings
        battery = max(0, 100 - random.uniform(0, 20)) # Battery draining
        temp = random.uniform(30, 85) # CPU Temp (High is bad)
        status = "IDLE"
        
        # Logic: High temp + Low battery = Danger
        if temp > 75:
            status = "CRITICAL_OVERHEAT"
        elif battery < 10:
            status = "LOW_POWER_RETURN"
        else:
            status = "OPERATIONAL"

        data.append({
            "timestamp": datetime.now().strftime("%H:%M:%S"),
            "robot_id": robot,
            "battery_level": round(battery, 2),
            "cpu_temp": round(temp, 2),
            "status": status,
            "location_x": random.randint(0, 100),
            "location_y": random.randint(0, 100)
        })
    return pd.DataFrame(data)