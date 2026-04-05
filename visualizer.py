import folium
import osmnx as ox

# Colors for severity
SEVERITY_COLORS = {
    "critical": "red",
    "moderate": "orange",
    "low":      "green"
}

def get_path_coordinates(G, path):
    """Convert a list of node IDs to GPS coordinates"""
    coords = []
    for node in path:
        lat = G.nodes[node]["y"]
        lon = G.nodes[node]["x"]
        coords.append((lat, lon))
    return coords

def create_map(G, hospitals, ambulances, assignments, filepath="static/tunis_ems_map.html"):
    """Create an interactive Folium map showing everything"""
    
    # Center map on Tunis
    m = folium.Map(
        location=[36.8190, 10.1658],
        zoom_start=13,
        tiles="OpenStreetMap"
    )
    
    # ── Draw Hospitals ──────────────────────────────
    for hospital in hospitals:
        folium.Marker(
            location=[hospital["lat"], hospital["lon"]],
            popup=folium.Popup(
                f"<b>🏥 {hospital['name']}</b><br>Capacity: {hospital['capacity']}",
                max_width=200
            ),
            tooltip=hospital["name"],
            icon=folium.Icon(color="red", icon="plus", prefix="fa")
        ).add_to(m)
    
    # ── Draw Ambulances ─────────────────────────────
    for amb in ambulances:
        color = "blue" if amb["status"] == "available" else "gray"
        folium.Marker(
            location=[amb["lat"], amb["lon"]],
            popup=folium.Popup(
                f"<b>🚑 {amb['name']}</b><br>Status: {amb['status']}",
                max_width=200
            ),
            tooltip=amb["name"],
            icon=folium.Icon(color=color, icon="ambulance", prefix="fa")
        ).add_to(m)
    
    # ── Draw Emergencies & Routes ───────────────────
    for assignment in assignments:
        emergency = assignment["emergency"]
        ambulance = assignment["ambulance"]
        path      = assignment["path"]
        eta       = assignment["eta"]
        
        sev_color = SEVERITY_COLORS[emergency["severity"]]
        
        # Draw emergency location
        folium.CircleMarker(
            location=[emergency["lat"], emergency["lon"]],
            radius=10,
            color=sev_color,
            fill=True,
            fill_color=sev_color,
            fill_opacity=0.8,
            popup=folium.Popup(
                f"<b>🚨 Emergency #{emergency['id']}</b><br>"
                f"Type: {emergency['type']}<br>"
                f"Severity: {emergency['severity']}<br>"
                f"Time: {emergency['timestamp']}<br>"
                f"Assigned: {ambulance['name'] if ambulance else 'NONE'}<br>"
                f"ETA: {eta:.1f} min" if eta else "ETA: N/A",
                max_width=200
            ),
            tooltip=f"Emergency #{emergency['id']} - {emergency['severity']}"
        ).add_to(m)
        
        # Draw route line if ambulance was assigned
        if ambulance and path:
            coords = get_path_coordinates(G, path)
            if coords:
                folium.PolyLine(
                    locations=coords,
                    color=sev_color,
                    weight=4,
                    opacity=0.8,
                    tooltip=f"{ambulance['name']} → Emergency #{emergency['id']} ({eta:.1f} min)"
                ).add_to(m)
    
    # ── Add Legend ──────────────────────────────────
    legend_html = """
    <div style="position: fixed; bottom: 30px; left: 30px; z-index: 1000;
                background-color: white; padding: 15px; border-radius: 10px;
                border: 2px solid grey; font-size: 14px;">
        <b>🗺️ Legend</b><br>
        <span style="color:red">●</span> Critical Emergency<br>
        <span style="color:orange">●</span> Moderate Emergency<br>
        <span style="color:green">●</span> Low Emergency<br>
        <span style="color:blue">■</span> Available Ambulance<br>
        <span style="color:gray">■</span> Busy Ambulance<br>
        <span style="color:red">+</span> Hospital
    </div>
    """
    m.get_root().html.add_child(folium.Element(legend_html))
    
    # Save map
    output_file = filepath 
    m.save(output_file)
    print(f"\n✅ Map saved as '{output_file}' — open it in your browser!")
    
    return output_file