#!/usr/bin/env python3
"""
NUMA Project - Basic Sensor Fusion Test
Combining environmental and motion data for ambient intelligence
"""

import time
import board
import adafruit_dht
import RPi.GPIO as GPIO
from datetime import datetime
import json

# Sensor configuration
DHT_PIN = board.D4      # GPIO4 for DHT22
PIR_PIN = 17            # GPIO17 for PIR

# Initialize sensors
dht22 = adafruit_dht.DHT22(DHT_PIN)
GPIO.setmode(GPIO.BCM)
GPIO.setup(PIR_PIN, GPIO.IN)

class NUMASensorFusion:
    """Basic sensor fusion for NUMA ambient intelligence"""
    
    def __init__(self):
        self.last_motion_time = None
        self.temperature_history = []
        self.humidity_history = []
        self.motion_events = []
        
    def read_environmental_data(self):
        """Read temperature and humidity"""
        try:
            temperature = dht22.temperature
            humidity = dht22.humidity
            
            if temperature is not None and humidity is not None:
                # Store in history (keep last 10 readings)
                self.temperature_history.append(temperature)
                self.humidity_history.append(humidity)
                
                if len(self.temperature_history) > 10:
                    self.temperature_history.pop(0)
                    self.humidity_history.pop(0)
                    
                return temperature, humidity
        except RuntimeError:
            pass
        return None, None
    
    def check_motion(self):
        """Check for motion and update activity state"""
        motion_detected = GPIO.input(PIR_PIN)
        current_time = datetime.now()
        
        if motion_detected and self.last_motion_time is None:
            # Motion started
            self.last_motion_time = current_time
            self.motion_events.append(current_time)
            return "motion_started"
        elif not motion_detected and self.last_motion_time is not None:
            # Motion ended
            duration = (current_time - self.last_motion_time).seconds
            self.last_motion_time = None
            return f"motion_ended_duration_{duration}s"
        elif motion_detected:
            return "motion_ongoing"
        else:
            return "no_motion"
    
    def analyze_comfort_level(self, temperature, humidity):
        """Analyze environmental comfort for elderly care"""
        comfort_score = 100
        alerts = []
        
        # Temperature analysis
        if temperature < 18:
            comfort_score -= 30
            alerts.append("Temperature too cold for elderly comfort")
        elif temperature > 26:
            comfort_score -= 25  
            alerts.append("Temperature may be uncomfortable")
            
        # Humidity analysis  
        if humidity < 40:
            comfort_score -= 20
            alerts.append("Air is too dry - may cause respiratory discomfort")
        elif humidity > 70:
            comfort_score -= 15
            alerts.append("High humidity - may feel stuffy")
            
        return max(0, comfort_score), alerts
    
    def get_activity_pattern(self):
        """Basic activity pattern analysis"""
        if len(self.motion_events) < 2:
            return "insufficient_data"
            
        # Analyze motion frequency in last hour
        recent_motions = [
            event for event in self.motion_events 
            if (datetime.now() - event).seconds < 3600
        ]
        
        motion_frequency = len(recent_motions)
        
        if motion_frequency > 20:
            return "high_activity"
        elif motion_frequency > 5:
            return "normal_activity"  
        elif motion_frequency > 0:
            return "low_activity"
        else:
            return "no_recent_activity"

def main():
    print("=== NUMA Sensor Fusion Test ===")
    print("Initializing ambient intelligence system...")
    
    fusion = NUMASensorFusion()
    
    # Sensor warm-up
    time.sleep(60)
    print("✅ System ready - Beginning ambient monitoring")
    print("Press Ctrl+C to exit\n")
    
    try:
        while True:
            timestamp = datetime.now().strftime('%H:%M:%S')
            
            # Read environmental sensors
            temp, humidity = fusion.read_environmental_data()
            
            # Check motion status
            motion_status = fusion.check_motion()
            
            # Analyze data
            if temp and humidity:
                comfort_score, alerts = fusion.analyze_comfort_level(temp, humidity)
                activity_pattern = fusion.get_activity_pattern()
                
                # Display ambient intelligence summary
                print(f"[{timestamp}] 🏠 NUMA Ambient Status:")
                print(f"  🌡️  Temperature: {temp:.1f}°C")
                print(f"  💧 Humidity: {humidity:.1f}%")
                print(f"  🚶 Motion: {motion_status}")
                print(f"  😊 Comfort Score: {comfort_score}/100")
                print(f"  📊 Activity Pattern: {activity_pattern}")
                
                if alerts:
                    print(f"  ⚠️  Alerts: {', '.join(alerts)}")
                    
                # Create data structure for future API/dashboard
                sensor_data = {
                    "timestamp": timestamp,
                    "temperature": temp,
                    "humidity": humidity,
                    "motion_status": motion_status,
                    "comfort_score": comfort_score,
                    "activity_pattern": activity_pattern,
                    "alerts": alerts
                }
                
                # Log to file (for future data analysis)
                with open("numa_sensor_log.json", "a") as f:
                    f.write(json.dumps(sensor_data) + "\n")
                    
            else:
                print(f"[{timestamp}] ⚠️ Environmental sensor read error")
            
            print("-" * 60)
            time.sleep(10)  # Update every 10 seconds
            
    except KeyboardInterrupt:
        print("\n🛑 NUMA sensor fusion stopped by user")
    finally:
        dht22.exit()
        GPIO.cleanup()
        print("✅ System shutdown complete")

if __name__ == "__main__":
    main()
