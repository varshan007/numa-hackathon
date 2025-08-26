#!/usr/bin/env python3
"""
NUMA Project - DHT22 Temperature/Humidity Sensor Test
First hardware validation step
"""

import time
import board
import adafruit_dht
from datetime import datetime

# Initialize DHT22 sensor on GPIO4 (Pin 7)
dht22 = adafruit_dht.DHT22(board.D4)

def read_sensor_data():
    """Read temperature and humidity from DHT22"""
    try:
        # DHT22 requires 2-second intervals between readings
        temperature = dht22.temperature
        humidity = dht22.humidity
        
        if humidity is not None and temperature is not None:
            print(f"[{datetime.now().strftime('%H:%M:%S')}] "
                  f"Temp: {temperature:.1f}°C | Humidity: {humidity:.1f}%")
            return temperature, humidity
        else:
            print("Failed to get valid sensor reading")
            return None, None
            
    except RuntimeError as error:
        # DHT sensors occasionally give read errors, this is normal
        print(f"Reading error: {error.args[0]}")
        return None, None
        
    except Exception as error:
        print(f"Unexpected error: {error}")
        return None, None

def main():
    print("=== NUMA DHT22 Sensor Test ===")
    print("Press Ctrl+C to exit\n")
    
    try:
        while True:
            temp, humidity = read_sensor_data()
            
            # Basic comfort analysis for elderly care context
            if temp and humidity:
                if temp < 18:
                    comfort = "Too Cold ❄️"
                elif temp > 26:
                    comfort = "Too Warm 🔥"
                elif humidity < 40:
                    comfort = "Too Dry 🌵"
                elif humidity > 70:
                    comfort = "Too Humid 💧"
                else:
                    comfort = "Comfortable 😊"
                    
                print(f"Comfort Status: {comfort}")
                
            print("-" * 40)
            time.sleep(5)  # Read every 5 seconds
            
    except KeyboardInterrupt:
        print("\nSensor test stopped by user")
    finally:
        dht22.exit()
        print("DHT22 sensor cleanup complete")

if __name__ == "__main__":
    main()
