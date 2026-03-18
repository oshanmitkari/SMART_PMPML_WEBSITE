# 🚌 Smart PMPML Bus App
**Flask + MongoDB | Pune Bus Network Web App - Professional Edition**

> A comprehensive, role-based web application for Pune's PMPML bus service with advanced features including customer registration, autocomplete search, and multi-panel access control!

[![GitHub](https://img.shields.io/badge/GitHub-Repository-blue)](https://github.com/oshanmitkari/SMART_PMPML_WEBSITE)
[![Python](https://img.shields.io/badge/Python-3.8+-green.svg)](https://www.python.org/)
[![Flask](https://img.shields.io/badge/Flask-3.0.3-orange.svg)](https://flask.palletsprojects.com/)
[![MongoDB](https://img.shields.io/badge/MongoDB-Database-brightgreen.svg)](https://www.mongodb.com/)

---

## 🎯 Overview

Smart PMPML is a modern, full-featured bus transit management system designed for Pune's PMPML (Pune Mahanagar Parivahan Mahamandal Limited) bus service. The application features a **3-panel role-based architecture** with separate interfaces for Customers, Administrators, and Conductors.

### 🌟 Key Highlights

- ✅ **3 Role-Based Panels** - Customer, Admin, and Conductor dashboards
- ✅ **Customer Self-Registration** - New users can create accounts instantly
- ✅ **Smart Autocomplete** - Intelligent bus stop suggestions as you type
- ✅ **Simplified Pass IDs** - Easy-to-remember format (PMPML01, PMPML02, etc.)
- ✅ **Digital Bus Passes** - Purchase and verify passes online
- ✅ **Live Tracking** - Real-time bus location and ETA
- ✅ **Trip Planner** - Multi-route journey planning with transfers
- ✅ **Damage Reporting** - Report bus issues with photo uploads
- ✅ **Modern Dark UI** - Professional design with PMPML branding

---

## 🆕 Latest Features (v3.0)

### 1. 🔐 **Role-Based Access Control**
Three distinct panels with secure authentication:
- **Customer Panel** - 10 features for passengers
- **Admin Panel** - 4 management features
- **Conductor Panel** - 2 operational features

### 2. 📝 **Customer Registration**
- Self-service account creation
- Email and username validation
- Secure password hashing (SHA-256)
- Automatic customer role assignment

### 3. 🔍 **Autocomplete Search**
- Real-time bus stop suggestions
- Case-insensitive matching
- Works on Fare Calculator, Find Bus, and Trip Planner
- Modern dropdown UI matching dark theme

### 4. 🎫 **Simplified Pass System**
- Short, memorable Pass IDs (PMPML01, PMPML02, etc.)
- Easy for conductors to verify
- Auto-incrementing system
- Digital pass management

📖 **See [NEW_FEATURES_UPDATE.md](NEW_FEATURES_UPDATE.md) and [AUTOCOMPLETE_FEATURE.md](AUTOCOMPLETE_FEATURE.md) for details**

---

## 📸 Screenshots

### Login & Registration
<table>
  <tr>
    <td><img src="screenshots/login.png" alt="Login Page" width="400"/><br/><b>Login Page</b></td>
    <td><img src="screenshots/register.png" alt="Registration Page" width="400"/><br/><b>Customer Registration</b></td>
  </tr>
</table>

### Customer Panel
<table>
  <tr>
    <td><img src="screenshots/customer-dashboard.png" alt="Customer Dashboard" width="400"/><br/><b>Customer Dashboard</b></td>
    <td><img src="screenshots/fare-calculator.png" alt="Fare Calculator" width="400"/><br/><b>Fare Calculator with Autocomplete</b></td>
  </tr>
  <tr>
    <td><img src="screenshots/find-bus.png" alt="Find Bus" width="400"/><br/><b>Find Bus with Autocomplete</b></td>
    <td><img src="screenshots/trip-planner.png" alt="Trip Planner" width="400"/><br/><b>Trip Planner with Autocomplete</b></td>
  </tr>
</table>

### Admin & Conductor Panels
<table>
  <tr>
    <td><img src="screenshots/admin-dashboard.png" alt="Admin Dashboard" width="400"/><br/><b>Admin Dashboard</b></td>
    <td><img src="screenshots/conductor-dashboard.png" alt="Conductor Dashboard" width="400"/><br/><b>Conductor Dashboard</b></td>
  </tr>
  <tr>
    <td><img src="screenshots/pass-verification.png" alt="Pass Verification" width="400"/><br/><b>Pass Verification</b></td>
    <td><img src="screenshots/autocomplete-demo.png" alt="Autocomplete Feature" width="400"/><br/><b>Autocomplete in Action</b></td>
  </tr>
</table>

> **Note:** Screenshots will be added after capturing the application interface.

---

## 📁 Project Structure

```
smart-pmpml-bus-app/
├── backend/
│   ├── app.py                  ← Flask app with authentication & 20+ API routes
│   ├── seed_db.py              ← Database seeding with 20+ routes
│   ├── create_users.py         ← User creation script
│   └── requirements.txt        ← Python dependencies
├── frontend/
│   ├── templates/              ← 20+ HTML pages
│   │   ├── login.html              ← Login page
│   │   ├── register.html           ← Customer registration
│   │   ├── customer_dashboard.html ← Customer panel
│   │   ├── admin_dashboard.html    ← Admin panel
│   │   ├── conductor_dashboard.html← Conductor panel
│   │   ├── fare_calculator.html    ← With autocomplete
│   │   ├── find_bus.html           ← With autocomplete
│   │   ├── trip_planner.html       ← With autocomplete
│   │   ├── bus_passes.html         ← Digital passes
│   │   ├── live_tracking.html      ← Real-time tracking
│   │   └── ... (15+ more pages)
│   └── static/
│       └── uploads/            ← User uploaded images
├── screenshots/                ← Application screenshots
├── CREDENTIALS.md              ← Login credentials
├── 3_PANELS_SUMMARY.md         ← Panel system documentation
├── NEW_FEATURES_UPDATE.md      ← Registration & Pass ID features
├── AUTOCOMPLETE_FEATURE.md     ← Autocomplete documentation
├── QUICKSTART.md               ← Quick start guide
├── .gitignore                  ← Git ignore rules
└── README.md                   ← This file
```

---

## 🚀 Quick Start

### Prerequisites
- Python 3.8 or higher
- MongoDB (local installation or MongoDB Compass)
- Git (for cloning the repository)

### Installation Steps

#### 1. Clone the Repository
```bash
git clone https://github.com/oshanmitkari/SMART_PMPML_WEBSITE.git
cd SMART_PMPML_WEBSITE
```

#### 2. Install Python Dependencies
```bash
cd backend
pip install -r requirements.txt
```

#### 3. Start MongoDB
**Windows:**
```bash
net start MongoDB
```
**Or check if already running:**
```bash
tasklist | findstr mongod
```

**Mac/Linux:**
```bash
sudo systemctl start mongod
```

#### 4. Create Default Users
```bash
python create_users.py
```
This creates default accounts for testing (customer, admin, conductor).

#### 5. Seed the Database
```bash
python seed_db.py
```
This loads **20+ PMPML routes** with complete metadata.

#### 6. Run the Application
```bash
python app.py
```

#### 7. Open in Browser
Navigate to: **http://127.0.0.1:5000**

---

## 🔐 Login Credentials

### Customer Account
- **Username:** `customer1`
- **Password:** `customer123`
- **Or:** Register a new account at `/register`

### Admin Account
- **Username:** `admin`
- **Password:** `admin123`

### Conductor Account
- **Username:** `conductor1`
- **Password:** `conductor123`

📖 **See [CREDENTIALS.md](CREDENTIALS.md) for complete credentials and testing guide**

---

## 🎯 Features by Panel

### 👤 Customer Panel (10 Features)
1. **Find Bus** - Search buses between any two stops
2. **View Routes** - Browse all available bus routes
3. **Fare Calculator** - Calculate exact fare with autocomplete
4. **Purchase Bus Passes** - Buy daily/weekly/monthly passes
5. **Live Tracking** - Track buses in real-time
6. **Trip Planner** - Plan multi-route journeys with autocomplete
7. **Nearby Stops** - Find stops near your location
8. **All Stops** - View complete list of bus stops
9. **Report Damage** - Report bus issues with photo upload
10. **Delay Complaint** - Submit delay complaints

### 👨‍💼 Admin Panel (4 Features)
1. **Dashboard** - View statistics (routes, reports, complaints, passes)
2. **View Reports** - See all damage reports with uploaded photos
3. **Manage Routes** - View and manage all bus routes
4. **View Passes** - Monitor all purchased bus passes

### 🎫 Conductor Panel (2 Features)
1. **Verify Pass** - Verify passenger passes by Pass ID
2. **Report Damage** - Report bus damage with photo upload

---

## 🔌 API Endpoints

### Authentication
| Method | Endpoint          | Description                    |
|--------|-------------------|--------------------------------|
| POST   | `/api/login`      | User login                     |
| POST   | `/api/register`   | Customer registration          |
| GET    | `/api/logout`     | User logout                    |

### Bus Routes & Stops
| Method | Endpoint                  | Description                        |
|--------|---------------------------|------------------------------------|
| GET    | `/api/routes`             | Get all bus routes                 |
| POST   | `/api/routes`             | Add a new bus route                |
| GET    | `/api/find-bus`           | Find buses between stops           |
| GET    | `/api/stops`              | Get all unique bus stops           |
| GET    | `/api/calculate-fare`     | Calculate fare between stops       |
| GET    | `/api/plan-trip`          | Plan journey with routes           |

### Bus Passes
| Method | Endpoint                  | Description                        |
|--------|---------------------------|------------------------------------|
| GET    | `/api/bus-passes`         | Get available pass types           |
| POST   | `/api/bus-passes/purchase`| Purchase a bus pass                |
| GET    | `/api/bus-passes/verify`  | Verify a pass by Pass ID           |

### Reports & Complaints
| Method | Endpoint                  | Description                        |
|--------|---------------------------|------------------------------------|
| GET    | `/api/damage-reports`     | Get all damage reports             |
| POST   | `/api/damage-reports`     | Submit damage report (with photo)  |
| GET    | `/api/delay-complaints`   | Get all delay complaints           |
| POST   | `/api/delay-complaints`   | Submit delay complaint             |

### Live Tracking
| Method | Endpoint                  | Description                        |
|--------|---------------------------|------------------------------------|
| GET    | `/api/live-tracking/<bus_no>` | Get live bus location          |

---

## 🗄️ Database Schema

**Database:** `smart_pmpml`

### Collections

#### `users` 🆕
```json
{
  "username": "string",
  "password": "hashed_string",
  "name": "string",
  "email": "string",
  "phone": "string",
  "role": "customer|admin|conductor",
  "created_at": "ISO_date"
}
```

#### `bus_routes`
```json
{
  "bus_number": "string",
  "route_name": "string",
  "source": "string",
  "destination": "string",
  "stops": ["array"],
  "bus_type": "CNG|Electric",
  "distance_km": "number",
  "first_bus": "time",
  "last_bus": "time",
  "frequency_mins": "number"
}
```

#### `bus_passes` 🆕
```json
{
  "pass_id": "PMPML01",
  "pass_number": "number",
  "pass_type": "daily|weekly|monthly",
  "user_name": "string",
  "user_email": "string",
  "user_phone": "string",
  "purchase_date": "ISO_date",
  "status": "active|expired"
}
```

#### `damage_reports`
```json
{
  "bus_number": "string",
  "description": "string",
  "image_filename": "string",
  "submitted_at": "ISO_date"
}
```

#### `delay_complaints`
```json
{
  "bus_number": "string",
  "stop_name": "string",
  "delay_time": "number",
  "comment": "string",
  "submitted_at": "ISO_date"
}
```

---

## 🛠️ Technology Stack

### Backend
- **Framework:** Flask 3.0.3
- **Database:** MongoDB (PyMongo 4.7.2)
- **Authentication:** Flask-Login 0.6.3
- **Password Hashing:** Flask-Bcrypt 1.0.1
- **CORS:** Flask-CORS 4.0.1
- **JWT:** PyJWT 2.8.0

### Frontend
- **Templates:** Jinja2 (Flask templating)
- **Styling:** CSS3 with custom dark theme
- **JavaScript:** Vanilla JS (ES6+)
- **Fonts:** Google Fonts (Syne, DM Sans)
- **Icons:** Unicode emojis
- **Design:** Modern dark theme with PMPML orange (#F15A22)

### Features
- **Authentication:** Session-based with role-based access control (RBAC)
- **File Upload:** Multipart form data for damage report photos
- **Autocomplete:** Real-time client-side filtering
- **Responsive:** Mobile-friendly design
- **APIs:** RESTful JSON endpoints

---

## 📖 Documentation

- **[CREDENTIALS.md](CREDENTIALS.md)** - Complete login credentials and testing guide
- **[3_PANELS_SUMMARY.md](3_PANELS_SUMMARY.md)** - Detailed panel system documentation
- **[NEW_FEATURES_UPDATE.md](NEW_FEATURES_UPDATE.md)** - Registration and simplified Pass ID features
- **[AUTOCOMPLETE_FEATURE.md](AUTOCOMPLETE_FEATURE.md)** - Autocomplete implementation details
- **[QUICKSTART.md](QUICKSTART.md)** - Quick start and setup guide
- **[SETUP_3_PANELS.md](SETUP_3_PANELS.md)** - Panel configuration guide

---

## 🧪 Testing Guide

### Test Customer Registration
1. Go to `/register`
2. Fill in: username, password, name, email, phone
3. Click "Register"
4. Login with new credentials ✅

### Test Autocomplete
1. Login as customer
2. Go to Fare Calculator
3. Click "Source" field
4. Type "shiv"
5. See suggestions appear ✅
6. Click "Shivajinagar"
7. Field auto-fills ✅

### Test Pass Purchase & Verification
1. Login as customer
2. Go to "Bus Passes"
3. Purchase a pass
4. Note the Pass ID (e.g., PMPML01) ✅
5. Logout, login as conductor
6. Go to "Verify Pass"
7. Enter Pass ID
8. See pass details ✅

### Test Damage Report
1. Login as customer
2. Go to "Report Damage"
3. Enter bus number, description
4. Upload a photo
5. Submit ✅
6. Logout, login as admin
7. Go to "View All Reports"
8. See uploaded photo ✅

---

## 🎯 Key Advantages

| Feature | Traditional Apps | Smart PMPML |
|---------|-----------------|-------------|
| **User Registration** | Admin-only | ✅ Self-service |
| **Pass ID Format** | Long timestamps | ✅ Short (PMPML01) |
| **Autocomplete** | None | ✅ Smart suggestions |
| **Role-Based Access** | Single interface | ✅ 3 separate panels |
| **Pass Verification** | Manual | ✅ Digital & instant |
| **Damage Reports** | Phone/email | ✅ With photo upload |
| **UI/UX** | Basic | ✅ Modern dark theme |
| **Trip Planning** | Basic | ✅ Multi-route with transfers |

---

## 🚀 Future Enhancements

- [ ] Real GPS integration with PMPML API
- [ ] Push notifications for bus arrivals
- [ ] Offline mode with Service Workers
- [ ] Multi-language support (Marathi, Hindi)
- [ ] Payment gateway integration for passes
- [ ] Crowdsourced bus occupancy updates
- [ ] Mobile app (React Native/Flutter)
- [ ] QR code-based pass verification
- [ ] Route optimization algorithms
- [ ] Analytics dashboard for admin

---

## 🤝 Contributing

Contributions are welcome! Please follow these steps:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

Please read [CONTRIBUTING.md](CONTRIBUTING.md) for details on our code of conduct and development process.

---

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

### MIT License Summary
- ✅ Commercial use
- ✅ Modification
- ✅ Distribution
- ✅ Private use
- ⚠️ Liability and warranty limitations

---

## 👨‍💻 Author

**Oshan Mitkari**
- GitHub: [@oshanmitkari](https://github.com/oshanmitkari)
- Repository: [SMART_PMPML_WEBSITE](https://github.com/oshanmitkari/SMART_PMPML_WEBSITE)

---

## 🙏 Acknowledgments

- **PMPML** (Pune Mahanagar Parivahan Mahamandal Limited) - For the bus service
- **Pune Municipal Corporation** - For public transportation infrastructure
- **All PMPML commuters** - For inspiration and feedback
- **Open Source Community** - For amazing tools and libraries

---

## 📞 Support

If you encounter any issues or have questions:

1. Check the [Documentation](#-documentation) section
2. Review existing [Issues](https://github.com/oshanmitkari/SMART_PMPML_WEBSITE/issues)
3. Create a new issue with detailed information
4. Contact via GitHub

---

## ⭐ Show Your Support

If you find this project helpful, please consider:
- ⭐ Starring the repository
- 🍴 Forking for your own use
- 📢 Sharing with others
- 🐛 Reporting bugs
- 💡 Suggesting new features

---

**Made with ❤️ for Pune's bus commuters**

**Version:** 3.0
**Last Updated:** March 2026
**Status:** Active Development
