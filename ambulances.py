# Ambulances spread across different areas of Tunis
AMBULANCES = [
    {
        "id": 1,
        "name": "AMB-01",
        "lat": 36.8500,
        "lon": 10.1700,
        "status": "available",   # available / busy
        "current_emergency": None
    },
    {
        "id": 2,
        "name": "AMB-02",
        "lat": 36.8300,
        "lon": 10.1900,
        "status": "available",
        "current_emergency": None
    },
    {
        "id": 3,
        "name": "AMB-03",
        "lat": 36.8700,
        "lon": 10.1600,
        "status": "available",
        "current_emergency": None
    },
    {
        "id": 4,
        "name": "AMB-04",
        "lat": 36.8100,
        "lon": 10.1800,
        "status": "available",
        "current_emergency": None
    },
    {
        "id": 5,
        "name": "AMB-05",
        "lat": 36.8600,
        "lon": 10.2000,
        "status": "available",
        "current_emergency": None
    },
]

def get_ambulances():
    # Return a fresh copy every time
    return [amb.copy() for amb in AMBULANCES]