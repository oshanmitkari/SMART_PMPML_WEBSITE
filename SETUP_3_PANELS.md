# 🚀 Quick Setup Guide - 3 Panel System

## ✨ What's New?

Your Smart PMPML app now has **3 separate panels** with role-based access:

1. **👤 Customer Panel** - For passengers
2. **👨‍💼 Admin Panel** - For PMPML administrators
3. **🎫 Conductor Panel** - For bus conductors

---

## 📋 Setup Steps

### Step 1: Create Users
```bash
cd backend
python create_users.py
```

**Output:**
```
✅ Created default users:

📱 CUSTOMER LOGIN:
   Username: customer1
   Password: customer123

👨‍💼 ADMIN LOGIN:
   Username: admin
   Password: admin123

🎫 CONDUCTOR LOGIN:
   Username: conductor1 (Bus 4)
   Password: conductor123
```

### Step 2: Seed Database (if not already done)
```bash
python seed_db.py
```

### Step 3: Start the Server
```bash
python app.py
```

### Step 4: Open Browser
Navigate to: **http://127.0.0.1:5000**

You'll be redirected to the **Login Page**.

---

## 🔐 Login Credentials

### Customer
- **Username:** `customer1`
- **Password:** `customer123`

### Admin
- **Username:** `admin`
- **Password:** `admin123`

### Conductor
- **Username:** `conductor1`
- **Password:** `conductor123`

---

## 🎯 Panel Features

### 👤 Customer Panel (`/customer/dashboard`)
- ✅ Find Bus
- ✅ View Routes
- ✅ Fare Calculator
- ✅ Purchase Bus Passes
- ✅ Live Tracking
- ✅ Trip Planner
- ✅ Nearby Stops
- ✅ All Stops
- ✅ Report Damage (with photo)
- ✅ Delay Complaint

### 👨‍💼 Admin Panel (`/admin/dashboard`)
- ✅ Dashboard Statistics
- ✅ View All Damage Reports (with photos)
- ✅ View All Delay Complaints
- ✅ Manage Routes
- ✅ View All Passes

### 🎫 Conductor Panel (`/conductor/dashboard`)
- ✅ Verify Passenger Passes
- ✅ Report Bus Damage (with photo)

---

## 📸 How to See Uploaded Damage Photos

### Method 1: Admin Panel (Recommended)
1. Login as **admin** / **admin123**
2. Click **"View All Reports"**
3. Click **"Damage Reports"** tab
4. All photos are displayed in the report cards

### Method 2: File System
- **Location:** `frontend/static/uploads/`
- Photos are saved with unique UUID filenames

### Method 3: MongoDB
- **Database:** `smart_pmpml`
- **Collection:** `damage_reports`
- **Field:** `image_filename`

---

## 🧪 Testing the System

### Test 1: Customer Reports Damage
1. Login as `customer1`
2. Go to "Report Damage"
3. Enter bus number, description, and upload a photo
4. Submit

### Test 2: Admin Views the Report
1. Logout
2. Login as `admin`
3. Go to "View All Reports"
4. See the damage report with the uploaded photo

### Test 3: Customer Purchases Pass
1. Login as `customer1`
2. Go to "Bus Passes"
3. Purchase any pass
4. Copy the Pass ID (e.g., `PMPML20240315123456`)

### Test 4: Conductor Verifies Pass
1. Logout
2. Login as `conductor1`
3. Go to "Verify Pass"
4. Enter the Pass ID
5. See pass details ✅

---

## 🔒 Security Features

- ✅ Session-based authentication
- ✅ Role-based access control
- ✅ Password hashing (SHA-256)
- ✅ Protected routes (login required)
- ✅ Automatic redirection based on role

---

## 📁 New Files Created

### Backend
- `backend/app.py` - Updated with authentication
- `backend/create_users.py` - User creation script

### Frontend Templates
- `frontend/templates/login.html` - Login page
- `frontend/templates/customer_dashboard.html` - Customer panel
- `frontend/templates/admin_dashboard.html` - Admin panel
- `frontend/templates/admin_reports.html` - View reports with photos
- `frontend/templates/admin_routes.html` - Manage routes
- `frontend/templates/admin_passes.html` - View all passes
- `frontend/templates/conductor_dashboard.html` - Conductor panel
- `frontend/templates/conductor_verify_pass.html` - Verify passes
- `frontend/templates/conductor_report_damage.html` - Report damage

### Documentation
- `CREDENTIALS.md` - Complete credentials guide
- `SETUP_3_PANELS.md` - This file

---

## 🔄 Route Changes

All customer routes now require authentication:
- `/customer/find-bus`
- `/customer/routes`
- `/customer/fare-calculator`
- `/customer/bus-passes`
- `/customer/live-tracking`
- `/customer/trip-planner`
- `/customer/nearby-stops`
- `/customer/bus-stops`
- `/customer/report-damage`
- `/customer/delay-complaint`

---

## 🎉 You're All Set!

The 3-panel system is now fully functional. All existing features are preserved and accessible through the appropriate panels.

**Happy Testing! 🚌**

