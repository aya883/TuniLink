# Real hospitals in Tunis with real GPS coordinates
HOSPITALS = [
    {
        "id": 1,
        "name": "Hôpital Charles Nicolle",
        "lat": 36.8434,
        "lon": 10.1731,
        "capacity": 10  # how many patients it can receive
    },
    {
        "id": 2,
        "name": "Hôpital La Rabta",
        "lat": 36.8219,
        "lon": 10.1706,
        "capacity": 8
    },
    {
        "id": 3,
        "name": "Hôpital Mongi Slim",
        "lat": 36.8978,
        "lon": 10.1761,
        "capacity": 6
    },
    {
        "id": 4,
        "name": "Hôpital Habib Thameur",
        "lat": 36.8320,
        "lon": 10.1580,
        "capacity": 7
    },
]

def get_hospitals():
    return HOSPITALS