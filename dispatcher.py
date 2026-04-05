import osmnx as ox
import networkx as nx
import math
import requests
import datetime
import os
TOMTOM_API_KEY = os.environ.get("TOMTOM_API_KEY", "")

# ─────────────────────────────────────────────
#  CONFIG
# ─────────────────────────────────────────────
TOMTOM_API_KEY = ""  # set in .env file    #  replace with real key


# ─────────────────────────────────────────────
#  HAVERSINE
# ─────────────────────────────────────────────
def get_straight_distance(lat1, lon1, lat2, lon2):
    R = 6371
    lat1, lon1, lat2, lon2 = map(math.radians, [lat1, lon1, lat2, lon2])
    dlat = lat2 - lat1
    dlon = lon2 - lon1
    a = math.sin(dlat/2)**2 + math.cos(lat1) * math.cos(lat2) * math.sin(dlon/2)**2
    return R * 2 * math.asin(math.sqrt(a))


# ─────────────────────────────────────────────
#  INCIDENT STORE  (shared with App.py via import)
# ─────────────────────────────────────────────
# App.py writes to this list via /api/incident
# routing.py reads from it when building paths
_incidents = []

def get_active_incidents():
    return [i for i in _incidents if i.get("active", True)]

def add_incident(incident: dict):
    _incidents.append(incident)

def resolve_incident(incident_id: int):
    for inc in _incidents:
        if inc["id"] == incident_id:
            inc["active"] = False
            return True
    return False

def all_incidents():
    return list(_incidents)


# ─────────────────────────────────────────────
#  APPLY INCIDENTS TO GRAPH
# ─────────────────────────────────────────────
PENALTY = {
    "road_closed":  999,
    "construction": 4,
    "flooded":      999,
    "damaged":      3,
}

def apply_incidents_to_graph(G, incidents):
    if not incidents:
        return G
    G_mod = G.copy()
    for incident in incidents:
        try:
            inc_node   = ox.distance.nearest_nodes(G_mod, incident["lon"], incident["lat"])
            multiplier = PENALTY.get(incident["type"], 3)
            for neighbor in list(G_mod.neighbors(inc_node)):
                if G_mod.has_edge(inc_node, neighbor):
                    for key in G_mod[inc_node][neighbor]:
                        edge = G_mod[inc_node][neighbor][key]
                        edge["travel_time"] = edge.get("travel_time", 60) * multiplier
            print(f"   🚧 Incident penalised: '{incident['description']}' (×{multiplier})")
        except Exception as e:
            print(f"   ⚠️  Could not apply incident: {e}")
    return G_mod


# ─────────────────────────────────────────────
#  TOMTOM
# ─────────────────────────────────────────────
def get_tomtom_travel_time(lat1, lon1, lat2, lon2):
    url = (
        f"https://api.tomtom.com/routing/1/calculateRoute/"
        f"{lat1},{lon1}:{lat2},{lon2}/json"
        f"?traffic=true&travelMode=car&key={TOMTOM_API_KEY}"
    )
    r = requests.get(url, timeout=5)
    r.raise_for_status()
    summary     = r.json()["routes"][0]["summary"]
    distance_km = summary["lengthInMeters"] / 1000
    time_min    = summary["travelTimeInSeconds"] / 60
    return distance_km, time_min


# ─────────────────────────────────────────────
#  OSMNX FALLBACK
# ─────────────────────────────────────────────
def _tunis_speed_factor():
    hour = datetime.datetime.now().hour
    if 7 <= hour <= 9 or 17 <= hour <= 19:
        return 0.50
    elif 12 <= hour <= 14:
        return 0.75
    elif hour >= 22 or hour <= 5:
        return 1.30
    return 1.00

def _osmnx_road_path(G, lat1, lon1, lat2, lon2):
    try:
        edges = [d for _, _, d in G.edges(data=True)]
        if not edges or "speed_kph" not in edges[0]:
            ox.add_edge_speeds(G)
            ox.add_edge_travel_times(G)
    except Exception:
        ox.add_edge_speeds(G)
        ox.add_edge_travel_times(G)

    origin_node   = ox.distance.nearest_nodes(G, lon1, lat1)
    dest_node     = ox.distance.nearest_nodes(G, lon2, lat2)
    path          = nx.shortest_path(G, origin_node, dest_node, weight="travel_time")
    distance_km   = nx.shortest_path_length(G, origin_node, dest_node, weight="length") / 1000
    base_time_min = nx.shortest_path_length(G, origin_node, dest_node, weight="travel_time") / 60
    return path, distance_km, base_time_min / _tunis_speed_factor()


# ─────────────────────────────────────────────
#  MAIN PUBLIC FUNCTION
# ─────────────────────────────────────────────
def get_road_path(G, lat1, lon1, lat2, lon2):
    # ── 1. TomTom ──────────────────────────────────────────
    if TOMTOM_API_KEY :
        try:
            distance_km, time_min = get_tomtom_travel_time(lat1, lon1, lat2, lon2)
            print(f"      📡 TomTom → {distance_km:.2f} km, {time_min:.1f} min")
            return None, distance_km, time_min
        except Exception as e:
            print(f"      ⚠️  TomTom failed ({e}) — switching to OSMnx")
    else:
        print(f"      ℹ️  TomTom key not set — using OSMnx")

    # ── 2. OSMnx + incidents ───────────────────────────────
    if G is not None:
        try:
            incidents = get_active_incidents()
            G_work    = apply_incidents_to_graph(G, incidents) if incidents else G
            print(f"      🗺️  OSMnx "
                  f"({'with ' + str(len(incidents)) + ' incident(s)' if incidents else 'no incidents'})...")
            path, distance_km, time_min = _osmnx_road_path(G_work, lat1, lon1, lat2, lon2)
            print(f"      🗺️  OSMnx → {distance_km:.2f} km, {time_min:.1f} min")
            return path, distance_km, time_min
        except Exception as e:
            print(f"      ⚠️  OSMnx failed ({e}) — using Haversine")
    else:
        print(f"      ⚠️  Graph not loaded — using Haversine")

    # ── 3. Haversine ───────────────────────────────────────
    distance_km = get_straight_distance(lat1, lon1, lat2, lon2)
    time_min    = (distance_km / 40) * 60
    print(f"      📐 Haversine → {distance_km:.2f} km, {time_min:.1f} min")
    return None, distance_km, time_min


# ─────────────────────────────────────────────
#  HOSPITAL RESOURCE REQUIREMENTS
#  What each emergency type needs at hospital
# ─────────────────────────────────────────────
EMERGENCY_REQUIREMENTS = {
    "Heart Attack":          ["ICU", "Cardiology"],
    "Stroke":                ["ICU", "Neurology"],
    "Car Accident":          ["Surgery", "Blood Bank"],
    "Motorcycle Accident":   ["Surgery", "Blood Bank"],
    "Fire Injury":           ["ICU", "Surgery"],
    "Respiratory Emergency": ["ICU", "Ventilators"],
    "Trauma / Fall":         ["Surgery", "X-Ray"],
    "Poisoning":             ["ICU", "Lab Tests"],
    "Drowning":              ["ICU", "Ventilators"],
    "Other":                 [],
}

def find_best_hospital(hospitals, emergency, get_missing_fn):
    """
    Choose the best hospital for an emergency.
    Avoids hospitals missing required resources.
    Returns (hospital, transfer_needed, reason)
    """
    required = EMERGENCY_REQUIREMENTS.get(emergency.get("type", "Other"), [])
    print(f"   🏥 Finding hospital for '{emergency['type']}' — needs: {required}")

    # Sort hospitals by distance from emergency
    import math
    def dist(h):
        dlat = math.radians(h["lat"] - emergency["lat"])
        dlon = math.radians(h["lon"] - emergency["lon"])
        a = math.sin(dlat/2)**2 + math.cos(math.radians(emergency["lat"])) \
            * math.cos(math.radians(h["lat"])) * math.sin(dlon/2)**2
        return 6371 * 2 * math.asin(math.sqrt(a))

    sorted_hospitals = sorted(hospitals, key=dist)
    nearest = sorted_hospitals[0]

    # Check if nearest hospital can handle this emergency
    nearest_missing = get_missing_fn(nearest["id"])
    nearest_lacking = [r for r in required if r in nearest_missing]

    if not nearest_lacking:
        print(f"   ✅ Nearest hospital OK: {nearest['name']}")
        return nearest, False, None

    # Nearest can't handle it — find the closest that can
    print(f"   ⚠️  {nearest['name']} lacks: {nearest_lacking} — searching for capable hospital...")
    for h in sorted_hospitals[1:]:
        missing = get_missing_fn(h["id"])
        lacking = [r for r in required if r in missing]
        if not lacking:
            reason = f"{nearest['name']} lacks {', '.join(nearest_lacking)}"
            print(f"   🔄 Transfer to: {h['name']}")
            return h, True, reason

    # All hospitals lack something — use nearest anyway
    print(f"   ⚠️  No perfect hospital found — using nearest: {nearest['name']}")
    return nearest, False, f"All hospitals lack some resources — using nearest"


# ─────────────────────────────────────────────
#  FIND BEST AMBULANCE
# ─────────────────────────────────────────────
def find_best_ambulance(G, ambulances, emergency):
    best_ambulance = None
    best_path      = None
    best_time      = float("inf")
    best_distance  = float("inf")

    print(f"\n🚨 Emergency #{emergency['id']} — {emergency['type']} ({emergency['severity']})")
    print(f"   Location: {emergency['lat']:.4f}, {emergency['lon']:.4f}")
    print(f"   Checking available ambulances...")

    for amb in ambulances:
        if amb["status"] != "available":
            print(f"   ❌ {amb['name']} is busy")
            continue
        path, distance, time_min = get_road_path(
            G, amb["lat"], amb["lon"],
            emergency["lat"], emergency["lon"]
        )
        print(f"   🚑 {amb['name']}: {distance:.2f} km, ~{time_min:.1f} min")
        if time_min < best_time:
            best_time      = time_min
            best_distance  = distance
            best_ambulance = amb
            best_path      = path

    if best_ambulance:
        print(f"   ✅ Best: {best_ambulance['name']} ({best_distance:.2f} km, ~{best_time:.1f} min)")
    else:
        print(f"   ❌ No available ambulances!")

    return best_ambulance, best_path, best_time


# ─────────────────────────────────────────────
#  DISPATCH ALL
# ─────────────────────────────────────────────
def dispatch_all(G, ambulances, emergencies, hospitals=None, get_missing_fn=None):
    """
    Dispatch ambulances to all emergencies.
    If hospitals + get_missing_fn are provided, routing avoids
    hospitals that are missing required resources for the emergency type.
    """
    assignments        = []
    working_ambulances = [amb.copy() for amb in ambulances]

    for emergency in emergencies:
        best_amb, path, eta = find_best_ambulance(G, working_ambulances, emergency)

        # Hospital routing with resource awareness
        hospital       = None
        transfer       = False
        transfer_reason = None
        if hospitals and get_missing_fn:
            hospital, transfer, transfer_reason = find_best_hospital(
                hospitals, emergency, get_missing_fn
            )

        if best_amb:
            for amb in working_ambulances:
                if amb["id"] == best_amb["id"]:
                    amb["status"]            = "busy"
                    amb["current_emergency"] = emergency["id"]
            assignments.append({
                "emergency":       emergency,
                "ambulance":       best_amb,
                "path":            path,
                "eta":             eta,
                "hospital":        hospital,
                "transfer":        transfer,
                "transfer_reason": transfer_reason,
            })
        else:
            assignments.append({
                "emergency":       emergency,
                "ambulance":       None,
                "path":            None,
                "eta":             None,
                "hospital":        hospital,
                "transfer":        transfer,
                "transfer_reason": transfer_reason,
            })

    return assignments