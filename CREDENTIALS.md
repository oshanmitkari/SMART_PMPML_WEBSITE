# 🔐 Smart PMPML - Login Credentials

## 🆕 New User Registration
**New customers can now register!**
- Go to: **http://127.0.0.1:5000/register**
- Or click "Register here" link on the login page
- Fill in: Username, Password, Name, Email, Phone
- After registration, login with your credentials

## 📱 Customer Panel
**Username:** `customer1`
**Password:** `customer123`

**OR create your own account via registration!**

**Features Available:**
- Find Bus between stops
- View all routes
- Fare Calculator
- Purchase Bus Passes
- Live Bus Tracking
- Trip Planner
- Find Nearby Stops
- View all bus stops
- Report Bus Damage (with photo upload)
- Submit Delay Complaints

---

## 👨‍💼 Admin Panel
**Username:** `admin`  
**Password:** `admin123`

**Features Available:**
- View Dashboard Statistics
- View All Damage Reports (with uploaded photos)
- View All Delay Complaints
- Manage Bus Routes
- View All Purchased Passes
- Monitor System Activity

**Where to See Uploaded Damage Photos:**
1. Login as Admin
2. Go to "View All Reports"
3. Click on "Damage Reports" tab
4. All damage reports with photos will be displayed
5. Photos are stored in: `frontend/static/uploads/`

---

## 🎫 Conductor Panel
**Username:** `conductor1`  
**Password:** `conductor123`  
**Assigned Bus:** Bus #4

**OR**

**Username:** `conductor2`  
**Password:** `conductor123`  
**Assigned Bus:** Bus #105

**Features Available:**
- Verify Passenger Passes (by Pass ID)
- Report Bus Damage (with photo upload)

---

## 🚀 How to Run

### 1. Create Users (First Time Only)
```bash
cd backend
python create_users.py
```

### 2. Seed Database (First Time Only)
```bash
python seed_db.py
```

### 3. Start the Application
```bash
python app.py
```

### 4. Access the Application
Open browser and go to: **http://127.0.0.1:5000**

You will be redirected to the login page.

---

## 📸 Where to Find Uploaded Damage Photos

### For Admin:
1. Login with admin credentials
2. Navigate to **Admin Dashboard**
3. Click on **"View All Reports"**
4. Select **"Damage Reports"** tab
5. All damage reports with photos will be displayed in a grid
6. Photos are visible directly in the report cards

### File System Location:
- **Path:** `frontend/static/uploads/`
- **Format:** Images are saved with unique UUID filenames
- **Access via URL:** `http://127.0.0.1:5000/static/uploads/{filename}`

### MongoDB Location:
- **Database:** `smart_pmpml`
- **Collection:** `damage_reports`
- **Field:** `image_filename` (stores the filename)

---

## 🎫 How to Test Pass Verification (Conductor)

### Step 1: Purchase a Pass (as Customer)
1. Login as `customer1`
2. Go to **"Bus Passes"**
3. Select any pass type (Daily/Weekly/Monthly)
4. Fill in details and purchase
5. **Copy the Pass ID** (e.g., `PMPML01`, `PMPML02`, etc.)
   - **New simplified format!** Easy to type and remember

### Step 2: Verify the Pass (as Conductor)
1. Logout and login as `conductor1`
2. Go to **"Verify Pass"**
3. Enter the Pass ID you copied (e.g., `PMPML01`)
4. Click **"Verify Pass"**
5. You'll see pass details if valid ✅

---

## 🆕 New Features Added

### 1. Customer Registration
- **URL:** `/register`
- New customers can create their own accounts
- No need for admin to create customer accounts
- Automatic customer role assignment
- Validates unique username and email

### 2. Simplified Pass IDs
- **Old Format:** `PMPML20240315123456` (16 characters)
- **New Format:** `PMPML01`, `PMPML02`, `PMPML03` (7-8 characters)
- Much easier for conductors to type when verifying
- Auto-incrementing number system
- Still guaranteed to be unique

---

## 📊 Database Collections

| Collection | Description |
|------------|-------------|
| `users` | User accounts (customer, admin, conductor) |
| `bus_routes` | All bus routes with schedules |
| `damage_reports` | Damage reports with photo filenames |
| `delay_complaints` | Delay complaints from customers |
| `bus_passes` | Purchased bus passes |
| `favorite_routes` | User favorite routes |

---

## 🔄 Reset Everything

To start fresh:
```bash
cd backend
python create_users.py
python seed_db.py
```

This will:
- Delete all existing users and create fresh ones
- Delete all routes and seed 13 PMPML routes
- Clear all reports, complaints, and passes

---

## 📞 Support

If you encounter any issues:
1. Make sure MongoDB is running
2. Check that all dependencies are installed
3. Verify you're in the correct directory
4. Check the terminal for error messages

---

**Made with ❤️ for Pune's bus commuters**

