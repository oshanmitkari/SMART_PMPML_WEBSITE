from flask import Flask, request, jsonify, render_template, session, redirect, url_for
from flask_cors import CORS
from pymongo import MongoClient
from bson import ObjectId
import os, datetime, uuid
from functools import wraps
import hashlib

app = Flask(__name__, template_folder='../frontend/templates', static_folder='../frontend/static')
CORS(app)
app.secret_key = "pmpml_secret_key_2024_pune"

# ── Upload folder ────────────────────────────────────────────────────────────
UPLOAD_FOLDER = os.path.join(os.path.dirname(__file__), '..', 'frontend', 'static', 'uploads')
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# ── MongoDB Connection (local) ──────────────────────────────────────────────
client = MongoClient("mongodb://127.0.0.1:27017/")
db = client["smart_pmpml"]

bus_routes       = db["bus_routes"]
damage_reports   = db["damage_reports"]
delay_complaints = db["delay_complaints"]
bus_passes       = db["bus_passes"]
favorite_routes  = db["favorite_routes"]
users            = db["users"]

# ── Helper ──────────────────────────────────────────────────────────────────
def fix_id(doc):
    doc["_id"] = str(doc["_id"])
    return doc

def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

# ── Authentication Decorators ───────────────────────────────────────────────
def login_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session:
            return redirect(url_for('login_page'))
        return f(*args, **kwargs)
    return decorated_function

def role_required(role):
    def decorator(f):
        @wraps(f)
        def decorated_function(*args, **kwargs):
            if 'user_id' not in session:
                return redirect(url_for('login_page'))
            if session.get('role') != role:
                return jsonify({"error": "Unauthorized access"}), 403
            return f(*args, **kwargs)
        return decorated_function
    return decorator

# ════════════════════════════════════════════════════════════════════════════
#  AUTHENTICATION PAGES
# ════════════════════════════════════════════════════════════════════════════
@app.route("/")
def home():
    if 'user_id' in session:
        role = session.get('role')
        if role == 'customer':
            return redirect(url_for('customer_dashboard'))
        elif role == 'admin':
            return redirect(url_for('admin_dashboard'))
        elif role == 'conductor':
            return redirect(url_for('conductor_dashboard'))
    return redirect(url_for('login_page'))

@app.route("/login")
def login_page():
    return render_template("login.html")

@app.route("/register")
def register_page():
    return render_template("register.html")

@app.route("/api/register", methods=["POST"])
def register():
    data = request.json
    required = ["username", "password", "name", "email", "phone"]

    if not all(k in data for k in required):
        return jsonify({"error": f"Missing required fields: {required}"}), 400

    # Check if username already exists
    existing_user = users.find_one({"username": data["username"]})
    if existing_user:
        return jsonify({"error": "Username already exists"}), 400

    # Check if email already exists
    existing_email = users.find_one({"email": data["email"]})
    if existing_email:
        return jsonify({"error": "Email already registered"}), 400

    # Create new customer user
    new_user = {
        "username": data["username"],
        "password": hash_password(data["password"]),
        "name": data["name"],
        "email": data["email"],
        "phone": data["phone"],
        "role": "customer",
        "created_at": datetime.datetime.utcnow().isoformat()
    }

    result = users.insert_one(new_user)
    return jsonify({
        "message": "Registration successful",
        "user_id": str(result.inserted_id)
    }), 201

@app.route("/api/login", methods=["POST"])
def login():
    data = request.json
    username = data.get("username")
    password = data.get("password")

    if not username or not password:
        return jsonify({"error": "Username and password required"}), 400

    user = users.find_one({"username": username, "password": hash_password(password)})

    if not user:
        return jsonify({"error": "Invalid credentials"}), 401

    session['user_id'] = str(user['_id'])
    session['username'] = user['username']
    session['role'] = user['role']
    session['name'] = user['name']

    return jsonify({
        "message": "Login successful",
        "role": user['role'],
        "name": user['name']
    }), 200

@app.route("/api/logout", methods=["POST"])
def logout():
    session.clear()
    return jsonify({"message": "Logged out successfully"}), 200

# ════════════════════════════════════════════════════════════════════════════
#  CUSTOMER PANEL
# ════════════════════════════════════════════════════════════════════════════
@app.route("/customer/dashboard")
@login_required
@role_required('customer')
def customer_dashboard():
    return render_template("customer_dashboard.html")

@app.route("/customer/find-bus")
@login_required
@role_required('customer')
def find_bus_page():
    return render_template("find_bus.html")

@app.route("/customer/routes")
@login_required
@role_required('customer')
def routes_page():
    return render_template("routes.html")

@app.route("/customer/report-damage")
@login_required
@role_required('customer')
def damage_page():
    return render_template("report_damage.html")

@app.route("/customer/delay-complaint")
@login_required
@role_required('customer')
def delay_page():
    return render_template("delay_complaint.html")

@app.route("/customer/bus-stops")
@login_required
@role_required('customer')
def stops_page():
    return render_template("bus_stops.html")

@app.route("/customer/fare-calculator")
@login_required
@role_required('customer')
def fare_calculator_page():
    return render_template("fare_calculator.html")

@app.route("/customer/bus-passes")
@login_required
@role_required('customer')
def bus_passes_page():
    return render_template("bus_passes.html")

@app.route("/customer/live-tracking")
@login_required
@role_required('customer')
def live_tracking_page():
    return render_template("live_tracking.html")

@app.route("/customer/trip-planner")
@login_required
@role_required('customer')
def trip_planner_page():
    return render_template("trip_planner.html")

@app.route("/customer/nearby-stops")
@login_required
@role_required('customer')
def nearby_stops_page():
    return render_template("nearby_stops.html")

# ════════════════════════════════════════════════════════════════════════════
#  ADMIN PANEL
# ════════════════════════════════════════════════════════════════════════════
@app.route("/admin/dashboard")
@login_required
@role_required('admin')
def admin_dashboard():
    return render_template("admin_dashboard.html")

@app.route("/admin/view-reports")
@login_required
@role_required('admin')
def admin_view_reports():
    return render_template("admin_reports.html")

@app.route("/admin/manage-routes")
@login_required
@role_required('admin')
def admin_manage_routes():
    return render_template("admin_routes.html")

@app.route("/admin/view-passes")
@login_required
@role_required('admin')
def admin_view_passes():
    return render_template("admin_passes.html")

# ════════════════════════════════════════════════════════════════════════════
#  CONDUCTOR PANEL
# ════════════════════════════════════════════════════════════════════════════
@app.route("/conductor/dashboard")
@login_required
@role_required('conductor')
def conductor_dashboard():
    return render_template("conductor_dashboard.html")

@app.route("/conductor/verify-pass")
@login_required
@role_required('conductor')
def conductor_verify_pass():
    return render_template("conductor_verify_pass.html")

@app.route("/conductor/report-damage")
@login_required
@role_required('conductor')
def conductor_report_damage():
    return render_template("conductor_report_damage.html")

# ════════════════════════════════════════════════════════════════════════════
#  API — BUS ROUTES
# ════════════════════════════════════════════════════════════════════════════
@app.route("/api/routes", methods=["GET"])
def get_routes():
    routes = [fix_id(r) for r in bus_routes.find()]
    return jsonify(routes)

@app.route("/api/routes/<route_id>", methods=["GET"])
def get_route(route_id):
    r = bus_routes.find_one({"_id": ObjectId(route_id)})
    if not r:
        return jsonify({"error": "Route not found"}), 404
    return jsonify(fix_id(r))

@app.route("/api/routes", methods=["POST"])
def add_route():
    data = request.json
    required = ["bus_number", "route_name", "source", "destination", "stops"]
    if not all(k in data for k in required):
        return jsonify({"error": f"Missing fields: {required}"}), 400
    result = bus_routes.insert_one(data)
    return jsonify({"inserted_id": str(result.inserted_id)}), 201

# ════════════════════════════════════════════════════════════════════════════
#  API — FIND BUS (source → destination)
# ════════════════════════════════════════════════════════════════════════════
@app.route("/api/find-bus", methods=["GET"])
def find_bus():
    source = request.args.get("source", "").strip().lower()
    destination = request.args.get("destination", "").strip().lower()
    if not source or not destination:
        return jsonify({"error": "source and destination are required"}), 400

    matched = []
    for route in bus_routes.find():
        stops_lower = [s.lower() for s in route.get("stops", [])]
        if source in stops_lower and destination in stops_lower:
            si = stops_lower.index(source)
            di = stops_lower.index(destination)
            if si < di:          # travelling in correct direction
                route["_id"] = str(route["_id"])
                matched.append(route)
    return jsonify(matched)

# ════════════════════════════════════════════════════════════════════════════
#  API — ALL BUS STOPS
# ════════════════════════════════════════════════════════════════════════════
@app.route("/api/stops", methods=["GET"])
def all_stops():
    stops = set()
    for route in bus_routes.find():
        for s in route.get("stops", []):
            stops.add(s)
    return jsonify(sorted(list(stops)))

# ════════════════════════════════════════════════════════════════════════════
#  API — DAMAGE REPORTS
# ════════════════════════════════════════════════════════════════════════════
@app.route("/api/damage-reports", methods=["GET"])
def get_damage_reports():
    reports = [fix_id(r) for r in damage_reports.find()]
    return jsonify(reports)

@app.route("/api/damage-reports", methods=["POST"])
def submit_damage_report():
    bus_number  = request.form.get("bus_number")
    description = request.form.get("description")
    photo       = request.files.get("photo")

    if not bus_number or not description:
        return jsonify({"error": "bus_number and description required"}), 400

    image_filename = None
    if photo and photo.filename:
        ext = os.path.splitext(photo.filename)[1].lower() or ".jpg"
        image_filename = f"{uuid.uuid4().hex}{ext}"
        photo.save(os.path.join(UPLOAD_FOLDER, image_filename))

    doc = {
        "bus_number": bus_number,
        "description": description,
        "image_filename": image_filename,
        "submitted_at": datetime.datetime.utcnow().isoformat()
    }
    result = damage_reports.insert_one(doc)
    return jsonify({"inserted_id": str(result.inserted_id), "message": "Report submitted"}), 201

# ════════════════════════════════════════════════════════════════════════════
#  API — DELAY COMPLAINTS
# ════════════════════════════════════════════════════════════════════════════
@app.route("/api/delay-complaints", methods=["GET"])
def get_complaints():
    complaints = [fix_id(c) for c in delay_complaints.find()]
    return jsonify(complaints)

@app.route("/api/delay-complaints", methods=["POST"])
def submit_complaint():
    data = request.json
    required = ["bus_number", "stop_name", "delay_time"]
    if not all(k in data for k in required):
        return jsonify({"error": f"Missing fields: {required}"}), 400
    data["submitted_at"] = datetime.datetime.utcnow().isoformat()
    result = delay_complaints.insert_one(data)
    return jsonify({"inserted_id": str(result.inserted_id), "message": "Complaint submitted"}), 201

# ════════════════════════════════════════════════════════════════════════════
#  API — FARE CALCULATOR
# ════════════════════════════════════════════════════════════════════════════
@app.route("/api/calculate-fare", methods=["GET"])
def calculate_fare():
    source = request.args.get("source", "").strip().lower()
    destination = request.args.get("destination", "").strip().lower()

    if not source or not destination:
        return jsonify({"error": "source and destination are required"}), 400

    # Find route containing both stops
    for route in bus_routes.find():
        stops_lower = [s.lower() for s in route.get("stops", [])]
        if source in stops_lower and destination in stops_lower:
            si = stops_lower.index(source)
            di = stops_lower.index(destination)
            if si < di:
                num_stops = di - si
                # PMPML fare structure: Base fare ₹5 + ₹1 per stop
                base_fare = 5
                fare = base_fare + (num_stops * 1)
                return jsonify({
                    "fare": fare,
                    "currency": "INR",
                    "num_stops": num_stops,
                    "distance_km": round(route.get("distance_km", 0) * (num_stops / len(route["stops"])), 2),
                    "bus_number": route["bus_number"],
                    "route_name": route["route_name"]
                })

    return jsonify({"error": "No direct route found"}), 404

# ════════════════════════════════════════════════════════════════════════════
#  API — BUS PASSES
# ════════════════════════════════════════════════════════════════════════════
@app.route("/api/bus-passes", methods=["GET"])
def get_passes():
    return jsonify([
        {"type": "daily", "name": "Daily Pass", "price": 70, "validity_days": 1, "description": "Unlimited travel for 1 day"},
        {"type": "weekly", "name": "Weekly Pass", "price": 400, "validity_days": 7, "description": "Unlimited travel for 7 days"},
        {"type": "monthly", "name": "Monthly Pass", "price": 1500, "validity_days": 30, "description": "Unlimited travel for 30 days"},
        {"type": "student_monthly", "name": "Student Monthly Pass", "price": 750, "validity_days": 30, "description": "Student pass with 50% discount"}
    ])

@app.route("/api/bus-passes/purchase", methods=["POST"])
def purchase_pass():
    data = request.json
    required = ["pass_type", "user_name", "user_email", "user_phone"]
    if not all(k in data for k in required):
        return jsonify({"error": f"Missing fields: {required}"}), 400

    # Generate simple incrementing Pass ID
    # Find the highest pass number
    last_pass = bus_passes.find_one(sort=[("pass_number", -1)])
    next_number = 1 if not last_pass else last_pass.get("pass_number", 0) + 1
    pass_id = f"PMPML{next_number:02d}"  # Format: PMPML01, PMPML02, etc.

    pass_info = {
        "pass_type": data["pass_type"],
        "user_name": data["user_name"],
        "user_email": data["user_email"],
        "user_phone": data["user_phone"],
        "purchase_date": datetime.datetime.utcnow().isoformat(),
        "status": "active",
        "pass_id": pass_id,
        "pass_number": next_number  # Store the number for easy incrementing
    }

    result = bus_passes.insert_one(pass_info)
    return jsonify({"inserted_id": str(result.inserted_id), "pass_id": pass_info["pass_id"], "message": "Pass purchased successfully"}), 201

@app.route("/api/bus-passes/all", methods=["GET"])
def get_all_passes():
    passes = [fix_id(p) for p in bus_passes.find()]
    return jsonify(passes)

@app.route("/api/bus-passes/verify/<pass_id>", methods=["GET"])
def verify_pass(pass_id):
    pass_doc = bus_passes.find_one({"pass_id": pass_id})
    if not pass_doc:
        return jsonify({"error": "Pass not found", "valid": False}), 404

    return jsonify({
        "valid": pass_doc["status"] == "active",
        "pass_type": pass_doc["pass_type"],
        "user_name": pass_doc["user_name"],
        "purchase_date": pass_doc["purchase_date"],
        "status": pass_doc["status"]
    })

# ════════════════════════════════════════════════════════════════════════════
#  API — LIVE TRACKING (Simulated)
# ════════════════════════════════════════════════════════════════════════════
@app.route("/api/live-tracking/<bus_number>", methods=["GET"])
def live_tracking(bus_number):
    route = bus_routes.find_one({"bus_number": bus_number})
    if not route:
        return jsonify({"error": "Bus not found"}), 404

    # Simulated live data
    import random
    stops = route.get("stops", [])
    current_stop_index = random.randint(0, len(stops) - 1)

    return jsonify({
        "bus_number": bus_number,
        "route_name": route["route_name"],
        "current_stop": stops[current_stop_index],
        "next_stop": stops[current_stop_index + 1] if current_stop_index < len(stops) - 1 else "Destination",
        "stops_remaining": len(stops) - current_stop_index - 1,
        "eta_minutes": random.randint(2, 15),
        "bus_type": route.get("bus_type", "CNG"),
        "occupancy": random.choice(["Low", "Medium", "High"])
    })

# ════════════════════════════════════════════════════════════════════════════
#  API — FAVORITE ROUTES
# ════════════════════════════════════════════════════════════════════════════
@app.route("/api/favorites", methods=["GET"])
def get_favorites():
    user_id = request.args.get("user_id", "default_user")
    favorites = favorite_routes.find_one({"user_id": user_id})
    if not favorites:
        return jsonify({"routes": []})
    return jsonify({"routes": favorites.get("routes", [])})

@app.route("/api/favorites", methods=["POST"])
def add_favorite():
    data = request.json
    user_id = data.get("user_id", "default_user")
    route_id = data.get("route_id")

    if not route_id:
        return jsonify({"error": "route_id required"}), 400

    favorite_routes.update_one(
        {"user_id": user_id},
        {"$addToSet": {"routes": route_id}},
        upsert=True
    )
    return jsonify({"message": "Added to favorites"}), 200

@app.route("/api/favorites/<route_id>", methods=["DELETE"])
def remove_favorite(route_id):
    user_id = request.args.get("user_id", "default_user")
    favorite_routes.update_one(
        {"user_id": user_id},
        {"$pull": {"routes": route_id}}
    )
    return jsonify({"message": "Removed from favorites"}), 200

# ════════════════════════════════════════════════════════════════════════════
#  API — TRIP PLANNER
# ════════════════════════════════════════════════════════════════════════════
@app.route("/api/plan-trip", methods=["GET"])
def plan_trip():
    source = request.args.get("source", "").strip().lower()
    destination = request.args.get("destination", "").strip().lower()

    if not source or not destination:
        return jsonify({"error": "source and destination required"}), 400

    # Find direct routes
    direct_routes = []
    for route in bus_routes.find():
        stops_lower = [s.lower() for s in route.get("stops", [])]
        if source in stops_lower and destination in stops_lower:
            si = stops_lower.index(source)
            di = stops_lower.index(destination)
            if si < di:
                route["_id"] = str(route["_id"])
                direct_routes.append({
                    "type": "direct",
                    "routes": [route],
                    "transfers": 0,
                    "total_stops": di - si,
                    "estimated_time_mins": (di - si) * 3 + route.get("frequency_mins", 15)
                })

    return jsonify({"trips": direct_routes})

# ════════════════════════════════════════════════════════════════════════════
if __name__ == "__main__":
    app.run(debug=True, port=5000)
