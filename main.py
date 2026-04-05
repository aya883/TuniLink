from graph_loader  import load_graph
from hospitals     import get_hospitals
from ambulances    import get_ambulances
from emergency     import generate_multiple_emergencies
from dispatcher    import dispatch_all
from visualizer    import create_map
from dashboard       import print_dashboard

def main():
    print("=" * 50)
    print("🚑 TUNIS EMS - DYNAMIC VEHICLE ROUTING SYSTEM")
    print("=" * 50)
    
    # STEP 1: Load Tunis road network
    print("\n📍 STEP 1: Loading Tunis map...")
    G = load_graph()
    print(f"✅ Map loaded: {len(G.nodes)} intersections, {len(G.edges)} roads")
    
    # STEP 2: Load hospitals and ambulances
    print("\n🏥 STEP 2: Loading hospitals and ambulances...")
    hospitals  = get_hospitals()
    ambulances = get_ambulances()
    print(f"✅ {len(hospitals)} hospitals, {len(ambulances)} ambulances ready")
    
    # STEP 3: Generate emergencies
    print("\n🚨 STEP 3: Generating emergencies...")
    emergencies = generate_multiple_emergencies(count=5)
    for e in emergencies:
        print(f"   #{e['id']} {e['type']} ({e['severity']}) at {e['lat']:.4f}, {e['lon']:.4f}")
    
    # STEP 4: Dispatch ambulances (THE ALGORITHM)
    print("\n🧠 STEP 4: Running dispatch algorithm...")
    assignments = dispatch_all(G, ambulances, emergencies)
    
    # STEP 5: Print summary
    print("\n📊 STEP 5: Assignment Summary")
    print("-" * 50)
    for a in assignments:
        e   = a["emergency"]
        amb = a["ambulance"]
        eta = a["eta"]
        if amb:
            print(f"Emergency #{e['id']} ({e['severity']:8}) → {amb['name']} — ETA: {eta:.1f} min")
        else:
            print(f"Emergency #{e['id']} ({e['severity']:8}) → ❌ No ambulance available!")
    print("\n📈 DASHBOARD:")
    print_dashboard(assignments)
    # STEP 6: Create map
    print("\n🗺️ STEP 6: Creating map visualization...")
    create_map(G, hospitals, ambulances, assignments)
    
    print("\n" + "=" * 50)
    print("✅ DONE! Open 'tunis_ems_map.html' in your browser")
    print("=" * 50)

if __name__ == "__main__":
    main()