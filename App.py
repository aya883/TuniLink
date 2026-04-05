from flask import Flask, render_template, redirect, url_for, session, request, jsonify, send_file
import os, threading, datetime, math

app = Flask(__name__)
app.secret_key = "tunis_ems_secret_2024"
app.config["SESSION_COOKIE_SAMESITE"] = "Lax"
app.config["SESSION_COOKIE_SECURE"]   = False
app.config["SESSION_COOKIE_HTTPONLY"] = True
app.config["SESSION_COOKIE_PATH"]     = "/"

# ── All possible hospital resources ────────────────────────────────────────
ALL_RESOURCES = [
    "MRI", "ICU", "Surgery", "Blood Bank",
    "Cardiology", "Neurology", "Ventilators", "X-Ray", "Lab Tests"
]

# ── Hospital missing resources store ───────────────────────────────────────
_hospital_resources = {}

def get_missing_resources(hospital_id):
    entry = _hospital_resources.get(hospital_id)
    if not entry:
        return []
    today = datetime.date.today().isoformat()
    if entry.get("date") != today:
        return []
    return entry.get("missing", [])

def set_missing_resources(hospital_id, missing_list):
    _hospital_resources[hospital_id] = {
        "date":    datetime.date.today().isoformat(),
        "missing": missing_list,
    }

# ── User store ─────────────────────────────────────────────────────────────
USERS = {
    "admin":     {"password": "ems2024",  "role": "dispatcher",  "name": "Admin"},
    "dispatch1": {"password": "tunis123", "role": "dispatcher",  "name": "Dispatcher"},
    "hospital1": {"password": "hosp2024", "role": "hospital",    "name": "Charles Nicolle Hospital", "hospital_id": 1},
}
FAMILY_MEMBERS = {}

# ── EMS data cache ─────────────────────────────────────────────────────────
_cache = {}
_lock  = threading.Lock()
_G     = None


def get_ems_data():
    global _G
    # Hold the lock for the ENTIRE build so two concurrent requests
    # never generate two different sets of emergency IDs.
    with _lock:
        if _cache:
            return dict(_cache)

        from graph_loader import load_graph
        from hospitals    import get_hospitals
        from ambulances   import get_ambulances
        from emergency    import generate_multiple_emergencies
        from dispatcher   import dispatch_all

        print("🗺️  Loading Tunis road network...")
        _G = load_graph()
        print(f"✅  Graph loaded — {len(_G.nodes)} nodes, {len(_G.edges)} edges")

        hospitals   = get_hospitals()
        ambulances  = get_ambulances()
        emergencies = generate_multiple_emergencies(count=5)

        try:
            assignments = dispatch_all(_G, ambulances, emergencies)
        except TypeError:
            assignments = dispatch_all(_G, ambulances, emergencies,
                                       hospitals=hospitals,
                                       get_missing_fn=get_missing_resources)

        os.makedirs("static", exist_ok=True)
        map_path = "static/tunis_ems_map.html"
        if not os.path.exists(map_path):
            try:
                from visualizer import create_map
                create_map(_G, hospitals, ambulances, assignments, filepath=map_path)
            except Exception as e:
                print(f"⚠️  Map generation skipped: {e}")

        assigned   = sum(1 for a in assignments if a["ambulance"])
        unassigned = len(assignments) - assigned
        avg_eta    = (sum(a["eta"] for a in assignments if a["ambulance"]) / assigned if assigned else 0)

        result = dict(
            nodes=len(_G.nodes), edges=len(_G.edges),
            hospitals=hospitals, ambulances=ambulances,
            emergencies=emergencies, assignments=assignments,
            stats=dict(
                total=len(emergencies), assigned=assigned,
                unassigned=unassigned, avg_eta=round(avg_eta, 1),
                hospitals=len(hospitals), ambulances=len(ambulances),
            ),
        )
        _cache.update(result)
        return dict(_cache)


# ── GPS distance helper ─────────────────────────────────────────────────────
def haversine(lat1, lon1, lat2, lon2):
    R = 6371
    lat1, lon1, lat2, lon2 = map(math.radians, [lat1, lon1, lat2, lon2])
    dlat, dlon = lat2 - lat1, lon2 - lon1
    a = math.sin(dlat/2)**2 + math.cos(lat1) * math.cos(lat2) * math.sin(dlon/2)**2
    return R * 2 * math.asin(math.sqrt(a))


# ── Auth helpers ────────────────────────────────────────────────────────────
def is_dispatcher():
    return session.get("role") == "dispatcher"

def is_admin():
    return session.get("user") == "admin"


# ══════════════════════════════════════════════════════════════
#  ROUTES
# ══════════════════════════════════════════════════════════════

@app.route("/")
def index():
    return redirect(url_for("login"))


# ── Login ───────────────────────────────────────────────────────────────────

@app.route("/login", methods=["GET", "POST"])
def login():
    error = None
    tab   = request.args.get("tab", "officer")
    if request.method == "POST":
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "")
        tab      = request.form.get("tab", "officer")

        user = USERS.get(username)
        if user and user["password"] == password:
            session.update(user=username, role=user["role"], name=user["name"])
            if user["role"] == "hospital":
                session["hospital_id"] = user.get("hospital_id", 1)
            return redirect(url_for("dispatcher" if user["role"] == "dispatcher" else "hospital"))

        fam = FAMILY_MEMBERS.get(username)
        if fam and fam["password"] == password:
            session.update(user=username, role="family",
                           name=fam["name"], emergency_id=fam["emergency_id"])
            return redirect(url_for("family_track"))

        error = "Invalid credentials — please try again."

    return render_template("login.html", error=error, tab=tab)


# ── Signup (GPS-based) ──────────────────────────────────────────────────────

@app.route("/signup", methods=["POST"])
def signup():
    name     = request.form.get("name", "").strip()
    username = request.form.get("new_username", "").strip()
    password = request.form.get("new_password", "")
    lat_str  = request.form.get("lat", "").strip()
    lon_str  = request.form.get("lon", "").strip()

    # Validation
    if not all([name, username, password]):
        return render_template("login.html",
                               error="Please fill in your name, username and password.",
                               tab="family")
    if not lat_str or not lon_str:
        return render_template("login.html",
                               error="Please set the emergency location using GPS or the map.",
                               tab="family")
    if username in USERS or username in FAMILY_MEMBERS:
        return render_template("login.html",
                               error="Username already taken — please choose another.",
                               tab="family")
    if len(password) < 6:
        return render_template("login.html",
                               error="Password must be at least 6 characters.",
                               tab="family")

    try:
        fam_lat = float(lat_str)
        fam_lon = float(lon_str)
    except ValueError:
        return render_template("login.html",
                               error="Invalid location data — please try again.",
                               tab="family")

    # ── Match to nearest emergency by GPS distance ──────────────────────────
    data      = get_ems_data()
    emergencies = data.get("emergencies", [])

    # Fallback: if no emergencies exist yet, create a placeholder assignment
    if not emergencies:
        from emergency import generate_emergency
        new_e = generate_emergency(1)
        with _lock:
            if "emergencies" not in _cache or not _cache["emergencies"]:
                _cache["emergencies"] = [new_e]
                _cache["assignments"] = [{
                    "emergency": new_e, "ambulance": None,
                    "path": None, "eta": None,
                    "hospital": None, "transfer": False, "transfer_reason": None,
                }]
        emergencies = _cache.get("emergencies", [new_e])

    best_id   = emergencies[0]["id"]
    best_dist = float("inf")

    for e in emergencies:
        dist = haversine(fam_lat, fam_lon, e["lat"], e["lon"])
        if dist < best_dist:
            best_dist = dist
            best_id   = e["id"]

    print(f"👨‍👩‍👧 Family signup: {name} → "
          f"pinned ({fam_lat:.5f}, {fam_lon:.5f}) → "
          f"matched Emergency #{best_id} ({best_dist:.2f} km away)")

    # Store the matched emergency object — not just the ID — so /track
    # never loses it even if the cache is rebuilt with new IDs.
    matched_emergency = next((e for e in emergencies if e["id"] == best_id), emergencies[0])

    FAMILY_MEMBERS[username] = dict(
        password=password,
        name=name,
        emergency_id=best_id,
        emergency=matched_emergency,   # full object stored as backup
        lat=fam_lat,
        lon=fam_lon,
    )
    session.update(user=username, role="family", name=name, emergency_id=best_id)
    return redirect(url_for("family_track"))


# ── Main views ──────────────────────────────────────────────────────────────

@app.route("/dispatcher")
def dispatcher():
    if not is_dispatcher():
        return redirect(url_for("login"))
    data = get_ems_data()
    hospitals_with_status = []
    for h in data["hospitals"]:
        h2 = dict(h)
        h2["missing_resources"] = get_missing_resources(h["id"])
        hospitals_with_status.append(h2)
    data["hospitals"] = hospitals_with_status
    return render_template("dispatcher.html", **data,
                           user=session["name"], is_admin=is_admin())


@app.route("/hospital")
def hospital():
    if session.get("role") != "hospital":
        return redirect(url_for("login"))
    data        = get_ems_data()
    hospital_id = session.get("hospital_id", 1)
    missing     = get_missing_resources(hospital_id)
    return render_template("hospital.html", **data,
                           user=session["name"],
                           hospital_id=hospital_id,
                           all_resources=ALL_RESOURCES,
                           missing_resources=missing)


@app.route("/track")
def family_track():
    if session.get("role") != "family":
        return redirect(url_for("login"))
    data = get_ems_data()
    eid  = session.get("emergency_id")
    # If session lost emergency_id (e.g. after server restart), re-match by GPS
    if eid is None:
        fam_info_r = FAMILY_MEMBERS.get(session.get("user", ""), {})
        rlat = fam_info_r.get("lat")
        rlon = fam_info_r.get("lon")
        if rlat and rlon and data["assignments"]:
            best_a, best_d = data["assignments"][0], float("inf")
            for a in data["assignments"]:
                d = haversine(rlat, rlon, a["emergency"]["lat"], a["emergency"]["lon"])
                if d < best_d:
                    best_d, best_a = d, a
            eid = best_a["emergency"]["id"]
            session["emergency_id"] = eid
        else:
            eid = data["assignments"][0]["emergency"]["id"] if data["assignments"] else 0

    # 1st try: find assignment by the stored emergency_id
    assignment = next(
        (a for a in data["assignments"] if a["emergency"]["id"] == eid),
        None
    )

    # 2nd try: the cache was rebuilt with new IDs — re-match by GPS distance
    if assignment is None:
        fam_info_tmp = FAMILY_MEMBERS.get(session.get("user", ""), {})
        fam_lat_tmp  = fam_info_tmp.get("lat")
        fam_lon_tmp  = fam_info_tmp.get("lon")
        # Also check if we stored the full emergency object at signup
        stored_e = fam_info_tmp.get("emergency")
        if stored_e and data["assignments"]:
            # Try to find by type+severity as a loose match
            assignment = next(
                (a for a in data["assignments"]
                 if a["emergency"]["type"] == stored_e.get("type")),
                None
            )
        if assignment is None and fam_lat_tmp and fam_lon_tmp and data["assignments"]:
            # Re-match nearest emergency by GPS
            best_a, best_d = None, float("inf")
            for a in data["assignments"]:
                e = a["emergency"]
                d = haversine(fam_lat_tmp, fam_lon_tmp, e["lat"], e["lon"])
                if d < best_d:
                    best_d, best_a = d, a
            assignment = best_a
        if assignment is not None:
            session["emergency_id"] = assignment["emergency"]["id"]
            if session.get("user") in FAMILY_MEMBERS:
                FAMILY_MEMBERS[session["user"]]["emergency_id"] = assignment["emergency"]["id"]

    # Final fallback: use first assignment or build a safe empty placeholder
    if assignment is None:
        if data["assignments"]:
            assignment = data["assignments"][0]
            session["emergency_id"] = assignment["emergency"]["id"]
        else:
            assignment = {
                "emergency": {"id": 0, "type": "Pending", "severity": "unknown",
                              "lat": 36.8065, "lon": 10.1815, "status": "waiting", "timestamp": ""},
                "ambulance": None, "path": None, "eta": None,
                "hospital": None, "transfer": False, "transfer_reason": None,
            }

    # Get the family member's pinned location
    fam_info   = FAMILY_MEMBERS.get(session["user"], {})
    fam_lat    = fam_info.get("lat", None)
    fam_lon    = fam_info.get("lon", None)

    hospital = data["hospitals"][0] if data["hospitals"] else {}
    if hospital:
        hospital = dict(hospital)
        hospital["missing"] = get_missing_resources(hospital.get("id", 1))

    return render_template("family.html",
                           assignment=assignment,
                           hospital=hospital,
                           user=session["name"],
                           fam_lat=fam_lat,
                           fam_lon=fam_lon)


@app.route("/incidents")
def incidents_hub():
    if not is_dispatcher():
        return redirect(url_for("login"))
    return render_template("incidents.html", user=session["name"])


# ── Hospital resource API ───────────────────────────────────────────────────

@app.route("/api/hospital/resources", methods=["POST"])
def update_hospital_resources():
    if session.get("role") != "hospital":
        return jsonify({"error": "Unauthorized"}), 401
    body        = request.get_json(force=True)
    missing     = body.get("missing", [])
    hospital_id = session.get("hospital_id", 1)
    invalid = [r for r in missing if r not in ALL_RESOURCES]
    if invalid:
        return jsonify({"error": f"Unknown resources: {invalid}"}), 400
    set_missing_resources(hospital_id, missing)
    print(f"🏥 Hospital #{hospital_id} missing today: {missing}")
    return jsonify({"status": "ok", "missing": missing,
                    "date": datetime.date.today().isoformat()})


@app.route("/api/hospital/resources/<int:hospital_id>")
def get_hospital_resources_api(hospital_id):
    if "user" not in session:
        return jsonify({"error": "Unauthorized"}), 401
    return jsonify({
        "hospital_id": hospital_id,
        "missing":     get_missing_resources(hospital_id),
        "date":        datetime.date.today().isoformat(),
        "all":         ALL_RESOURCES,
    })


# ── Admin staff management ──────────────────────────────────────────────────

@app.route("/admin/staff")
def admin_staff():
    if not is_admin():
        return redirect(url_for("dispatcher"))
    dispatchers = [{"username": u, "name": d["name"]}
                   for u, d in USERS.items() if d["role"] == "dispatcher"]
    return render_template("admin_staff.html", user=session["name"], dispatchers=dispatchers)


@app.route("/admin/staff/add", methods=["POST"])
def admin_add_staff():
    if not is_admin():
        return jsonify({"error": "Unauthorized"}), 401
    body     = request.get_json(force=True)
    name     = body.get("name", "").strip()
    username = body.get("username", "").strip()
    password = body.get("password", "").strip()
    if not all([name, username, password]):
        return jsonify({"error": "All fields are required."}), 400
    if len(username) < 3:
        return jsonify({"error": "Username must be at least 3 characters."}), 400
    if len(password) < 6:
        return jsonify({"error": "Password must be at least 6 characters."}), 400
    if username in USERS or username in FAMILY_MEMBERS:
        return jsonify({"error": f"Username '{username}' is already taken."}), 400
    USERS[username] = {"password": password, "role": "dispatcher", "name": name}
    return jsonify({"status": "ok", "dispatcher": {"username": username, "name": name}}), 201


@app.route("/admin/staff/delete/<username>", methods=["DELETE"])
def admin_delete_staff(username):
    if not is_admin():
        return jsonify({"error": "Unauthorized"}), 401
    if username == "admin":
        return jsonify({"error": "Cannot delete the admin account."}), 400
    if username not in USERS:
        return jsonify({"error": "User not found."}), 404
    if USERS[username]["role"] != "dispatcher":
        return jsonify({"error": "Can only delete dispatcher accounts here."}), 400
    del USERS[username]
    return jsonify({"status": "deleted"})


@app.route("/api/staff")
def api_staff():
    if not is_admin():
        return jsonify({"error": "Unauthorized"}), 401
    return jsonify([{"username": u, "name": d["name"]}
                    for u, d in USERS.items() if d["role"] == "dispatcher"])


# ── Incident API ─────────────────────────────────────────────────────────────
from dispatcher import add_incident, resolve_incident, all_incidents


@app.route("/api/incident", methods=["POST"])
def report_incident():
    if not is_dispatcher():
        return jsonify({"error": "Unauthorized"}), 401
    body     = request.get_json(force=True)
    required = {"lat", "lon", "type", "description"}
    missing  = required - body.keys()
    if missing:
        return jsonify({"error": f"Missing fields: {missing}"}), 400
    incident = {
        "id":          len(all_incidents()) + 1,
        "lat":         float(body["lat"]),
        "lon":         float(body["lon"]),
        "type":        body["type"],
        "description": body["description"],
        "reported_by": session["name"],
        "reported_at": datetime.datetime.now().strftime("%Y-%m-%d %H:%M"),
        "active":      True,
    }
    add_incident(incident)
    return jsonify({"status": "ok", "incident": incident}), 201


@app.route("/api/incident/<int:incident_id>", methods=["DELETE"])
def clear_incident(incident_id):
    if not is_dispatcher():
        return jsonify({"error": "Unauthorized"}), 401
    if resolve_incident(incident_id):
        return jsonify({"status": "resolved"})
    return jsonify({"error": "Not found"}), 404


@app.route("/api/incidents")
def list_incidents():
    if "user" not in session:
        return jsonify({"error": "Unauthorized"}), 401
    return jsonify(all_incidents())


# ── Map & Logout ────────────────────────────────────────────────────────────

@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("login"))


@app.route("/map")
def map_view():
    map_path = "static/tunis_ems_map.html"
    if os.path.exists(map_path):
        return send_file(map_path)
    return "<p style='font-family:sans-serif;padding:40px'>Map not generated yet — visit /dispatcher first.</p>", 404


if __name__ == "__main__":
    app.run(debug=False, port=5000)