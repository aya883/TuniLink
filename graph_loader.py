import osmnx as ox
import os

def load_graph():
    filepath = "tunis_graph.graphml"
    
    # If already downloaded, load from file (fast)
    if os.path.exists(filepath):
        print("✅ Loading map from saved file...")
        G = ox.load_graphml(filepath)
    else:
        # First time: download from internet (slow, ~5 min)
        print("⬇️ Downloading Tunis map... please wait...")
        G = ox.graph_from_place("Tunis, Tunisia", network_type="drive")
        ox.save_graphml(G, filepath)
        print("✅ Map saved!")
    
    return G
# ── ADD THIS PART ──────────────────────
if __name__ == "__main__":
    G = load_graph()
    print(f"✅ Map loaded!")
    print(f"   Roads: {len(G.edges)}")
    print(f"   Intersections: {len(G.nodes)}")