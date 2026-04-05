# 🚑 TuniLink

> **Humanovators 2.0 Hackathon** · Challenge Area 1: Dynamic Vehicle Routing for Emergency Medical Services (EMS)


---

## 📌 Problem Statement

In Tunisia, emergency response suffers from three critical failures:

- **No intelligent dispatch** ambulances are assigned manually, often not the closest unit
- **No real-time routing** routes ignore live traffic, road closures, or infrastructure damage
- **No hospital coordination** ambulances arrive at hospitals that lack the required equipment for the patient's condition

Every minute lost in an emergency costs lives. This system is designed to eliminate that loss.

---

## 💡 Our Solution

**TUniLink** is a real-time, constraint-aware emergency dispatch platform that:

1. **Automatically assigns the fastest ambulance** to each emergency using Dijkstra's shortest-path algorithm on the real Tunis road network
2. **Routes ambulances to capable hospitals**  avoiding hospitals that have reported missing critical resources (e.g. ICU, Surgery, Blood Bank)
3. **Adapts in real time** to road incidents (closures, floods, construction) reported by dispatchers
4. **Provides live tracking** to family members via GPS
5. **Supports three user roles**  Dispatcher, Hospital Staff, and Family  each with a dedicated interface

---

## 🏗️ System Architecture

```
┌─────────────────────────────────────────────────────────┐
│                      Flask Web Server                    │
│                        (App.py)                          │
├──────────────┬──────────────┬──────────────┬────────────┤
│  Dispatcher  │   Hospital   │    Family    │   Admin    │
│   Dashboard  │  Dashboard   │   Tracking   │   Panel    │
├──────────────┴──────────────┴──────────────┴────────────┤
│                    Core Engine                           │
│  dispatcher.py  │  graph_loader.py  │  emergency.py     │
│  ambulances.py  │  hospitals.py     │  visualizer.py    │
├─────────────────────────────────────────────────────────┤
│                  Routing Layer                           │
│  1. TomTom API (live traffic)                           │
│  2. OSMnx + NetworkX (Dijkstra on real road graph)      │
│  3. Haversine fallback (straight-line estimate)          │
├─────────────────────────────────────────────────────────┤
│              Road Data: OpenStreetMap                    │
│              (downloaded once, saved as tunis_graph.graphml) │
└─────────────────────────────────────────────────────────┘
```

---

## ⚙️ Core Algorithm — How Dispatch Works

### Step 1: Priority Sorting
Emergencies are sorted by severity before dispatch begins:
```
Critical → Moderate → Low
```

### Step 2: Ambulance Selection (per emergency)
For each emergency, the system iterates all available ambulances and computes travel time using a 3-layer routing engine:

```
Layer 1: TomTom Routing API
  → Real-time traffic data
  → Accounts for current congestion on Tunis roads
  → Returns road distance (km) + travel time (min)

Layer 2: OSMnx + NetworkX (fallback)
  → Loads real Tunis road graph from OpenStreetMap
  → Applies Dijkstra's algorithm (weight = travel_time)
  → Adjusts speed by time of day (rush hour: ×0.5, night: ×1.3)
  → Applies incident penalties to blocked/damaged edges

Layer 3: Haversine (last resort)
  → Straight-line GPS distance
  → Used only if both API and graph fail
```

The ambulance with the **minimum travel time** is selected.

### Step 3: Hospital Selection (resource-aware)
Once an ambulance is assigned, the system finds the best hospital:

```python
EMERGENCY_REQUIREMENTS = {
    "Heart Attack":          ["ICU", "Cardiology"],
    "Stroke":                ["ICU", "Neurology"],
    "Car Accident":          ["Surgery", "Blood Bank"],
    "Fire Injury":           ["ICU", "Surgery"],
    "Respiratory Emergency": ["ICU", "Ventilators"],
    ...
}
```

- Hospitals are sorted by distance from the emergency
- The nearest hospital is checked for required resources
- If it's missing a required resource (e.g. ICU is down), the system **automatically selects the next capable hospital**
- Hospital staff report missing resources daily through their dashboard

### Step 4: Road Incident Routing
Dispatchers can report real-time road problems:

| Incident Type | Graph Penalty |
|---|---|
| Road Closed | ×999 (effectively blocked) |
| Flooded | ×999 (impassable) |
| Construction | ×4 (very slow) |
| Damaged | ×3 (slow) |

The graph is modified before routing — Dijkstra automatically avoids penalized edges.

---

## 👥 User Roles & Features

### 🚨 Dispatcher (admin / dispatch1)
- Real-time command dashboard with live map
- Full dispatch log with ETA for all emergencies
- Road incident reporting hub (pin on map → instant routing update)
- Admin: manage dispatcher accounts (add / remove)

### 🏥 Hospital Staff (hospital1)
- View incoming patients with ETA and emergency type
- Report daily missing resources (ICU, MRI, Surgery, etc.)
- Monitor bed capacity across all hospitals
- See ambulance fleet status

### 👨‍👩‍👧 Family Member (self-registered)
- GPS-based signup — pin your location or use browser GPS
- System automatically matches you to the nearest emergency
- Live ambulance tracking with animated map
- Real-time ETA countdown
- Status timeline (Received → Assigned → En Route → On Scene → Hospital)

### 👑 Admin
- Add new dispatcher accounts with name/username/password
- Remove dispatcher accounts
- Only admin account can access this panel

---

## 🌍 Multilingual Support

The system supports **3 languages** with instant switching (no page reload):

| Language | Coverage |
|---|---|
| 🇬🇧 English | Full |
| 🇫🇷 French | Full |
| 🇸🇦 Arabic | Full (with automatic RTL layout) |

Language preference is saved in `localStorage` and persists across all pages.

---

## 🗂️ Project Structure

```
tunis-ems/
│
├── App.py                  # Flask application — all routes & API endpoints
├── dispatcher.py           # Core routing engine + dispatch algorithm
├── graph_loader.py         # OSMnx road graph loader/saver
├── ambulances.py           # Ambulance fleet data
├── hospitals.py            # Hospital data with GPS coordinates
├── emergency.py            # Emergency generator (random simulation)
├── dashboard.py            # Terminal dashboard utility
│
├── templates/
│   ├── login.html          # Login page (Officer / Hospital / Family)
│   ├── dispatcher.html     # Dispatcher command center
│   ├── hospital.html       # Hospital resource dashboard
│   ├── family.html         # Live ambulance tracking for families
│   ├── incidents.html      # Road incident reporting hub
│   └── admin_staff.html    # Admin: manage dispatcher accounts
│
├── static/
│   ├── translations.js     # Full EN/FR/AR translation system
│   └── tunis_ems_map.html  # Generated interactive map (auto-created)
│
├── tunis_graph.graphml     # Cached Tunis road network (auto-downloaded)
├── requirements.txt        # Python dependencies
├── .gitignore
└── README.md
```

