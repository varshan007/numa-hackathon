#!/usr/bin/env python3
"""
NUMA Project - PIR Motion Sensor Test  
Activity detection for elderly monitoring
"""

import RPi.GPIO as GPIO
import time
from datetime import datetime

# Configure GPIO settings
GPIO.setmode(GPIO.BCM)  # Use BCM pin numbering
PIR_PIN = 17  # GPIO17 (Physical Pin 11)

# Setup PIR sensor pin as input
GPIO.setup(PIR_PIN, GPIO.IN)

def motion_detected():
    """Callback function when motion is detected"""
    timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    print(f"[{timestamp}] 🚶 MOTION DETECTED - Person present in room")

def motion_ended():
    """Callback function when motion ends"""
    timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S') 
    print(f"[{timestamp}] 🏠 Motion ended - Room appears empty")

def main():
    print("=== NUMA PIR Motion Sensor Test ===")
    print("Initializing sensor... (wait 60 seconds)")
    
    # PIR sensor needs warm-up time
    time.sleep(60)
    print("✅ PIR sensor ready - monitoring for motion")
    print("Press Ctrl+C to exit\n")
    
    previous_state = False
    
    try:
        while True:
            current_state = GPIO.input(PIR_PIN)
            
            # Detect state changes
            if current_state and not previous_state:
                motion_detected()
            elif not current_state and previous_state:
                motion_ended()
                
            previous_state = current_state
            time.sleep(0.1)  # Check 10 times per second
            
    except KeyboardInterrupt:
        print("\nMotion sensor test stopped by user")
    finally:
        GPIO.cleanup()
        print("GPIO cleanup complete")

if __name__ == "__main__":
    main()
