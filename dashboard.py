def print_dashboard(assignments):
    total = len(assignments)
    assigned = sum(1 for a in assignments if a["ambulance"])
    avg_eta = sum(a["eta"] for a in assignments if a["eta"]) / assigned
    
    critical = [a for a in assignments if a["emergency"]["severity"] == "critical"]
    avg_critical_eta = sum(a["eta"] for a in critical if a["eta"]) / len(critical)
    
    print("""
    ╔══════════════════════════════════╗
    ║     🚑 EMS DASHBOARD - TUNIS    ║
    ╠══════════════════════════════════╣
    ║  Total Emergencies  : {:3d}        ║
    ║  Successfully Assigned: {:3d}      ║
    ║  Average ETA        : {:.1f} min   ║
    ║  Critical Avg ETA   : {:.1f} min   ║
    ╚══════════════════════════════════╝
    """.format(total, assigned, avg_eta, avg_critical_eta))