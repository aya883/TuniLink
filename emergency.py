import random
import time

# Tunis bounding box (stays inside the city)
TUNIS_LAT_MIN = 36.78
TUNIS_LAT_MAX = 36.93
TUNIS_LON_MIN = 10.10
TUNIS_LON_MAX = 10.25

# Emergency types
EMERGENCY_TYPES = [
    "Car Accident",
    "Heart Attack",
    "Stroke",
    "Fire Injury",
    "Motorcycle Accident",
]

def generate_emergency(emergency_id):
    """Generate one random emergency in Tunis"""
    severity = random.choice(["critical", "moderate", "low"])
    
    # Critical emergencies get higher priority number (lower = more urgent)
    priority_map = {
        "critical": 1,
        "moderate": 2,
        "low":      3
    }
    
    emergency = {
        "id": emergency_id,
        "lat": random.uniform(TUNIS_LAT_MIN, TUNIS_LAT_MAX),
        "lon": random.uniform(TUNIS_LON_MIN, TUNIS_LON_MAX),
        "severity": severity,
        "priority": priority_map[severity],
        "type": random.choice(EMERGENCY_TYPES),
        "timestamp": time.strftime("%H:%M:%S"),
        "status": "waiting"   # waiting / assigned / resolved
    }
    
    return emergency

def generate_multiple_emergencies(count=10):
    """Generate multiple emergencies at once"""
    emergencies = []
    for i in range(1, count + 1):
        emergencies.append(generate_emergency(i))
    
    # Sort by priority (critical first)
    emergencies.sort(key=lambda e: e["priority"])
    
    return emergencies