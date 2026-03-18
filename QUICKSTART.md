# 🚀 Quick Start Guide - Smart PMPML

## Prerequisites
- Python 3.7+
- MongoDB (running on localhost:27017)
- Modern web browser

## Installation & Setup

### Step 1: Install Dependencies
```bash
cd smart-pmpml-bus-app/backend
pip install flask pymongo flask-cors
```

### Step 2: Start MongoDB
Make sure MongoDB is running on your system:
```bash
# Windows
net start MongoDB

# macOS/Linux
sudo systemctl start mongod
```

### Step 3: Seed the Database
```bash
cd smart-pmpml-bus-app/backend
python seed_db.py
```

Expected output:
```
✅ Inserted 20 bus routes
✅ Database seeded successfully!
```

### Step 4: Start the Flask Server
```bash
python app.py
```

Expected output:
```
 * Running on http://127.0.0.1:5000
 * Debug mode: on
```

### Step 5: Open in Browser
Navigate to: **http://127.0.0.1:5000**

## 🎯 Testing the New Features

### 1. Fare Calculator
- Go to: http://127.0.0.1:5000/fare-calculator
- Enter: Source = "Shivajinagar", Destination = "Swargate"
- Click "Calculate Fare"
- Should show fare, stops, and distance

### 2. Bus Passes
- Go to: http://127.0.0.1:5000/bus-passes
- Click on any pass card
- Fill in your details
- Click "Purchase Pass"
- Should generate a Pass ID

### 3. Live Tracking
- Go to: http://127.0.0.1:5000/live-tracking
- Enter bus number: "4" or "105" or "50"
- Click "Track Bus"
- Should show current location, ETA, and occupancy

### 4. Trip Planner
- Go to: http://127.0.0.1:5000/trip-planner
- Enter: Source = "Shivajinagar", Destination = "Hadapsar"
- Click "Plan My Trip"
- Should show route options with timings

### 5. Nearby Stops
- Go to: http://127.0.0.1:5000/nearby-stops
- Click "Find Nearby Stops"
- Allow location access when prompted
- Should show nearest stops with distances

## 📱 All Available Routes

| Page | URL | Description |
|------|-----|-------------|
| Home | `/` | Main dashboard |
| Find Bus | `/find-bus` | Search buses between stops |
| View Routes | `/routes` | Browse all routes |
| All Stops | `/bus-stops` | List of all stops |
| Fare Calculator | `/fare-calculator` | Calculate journey fare |
| Bus Passes | `/bus-passes` | Purchase digital passes |
| Live Tracking | `/live-tracking` | Track buses in real-time |
| Trip Planner | `/trip-planner` | Plan multi-route trips |
| Nearby Stops | `/nearby-stops` | Find stops near you |
| Report Damage | `/report-damage` | Report bus damage |
| Delay Complaint | `/delay-complaint` | Report delays |
| View Reports | `/view-reports` | See all reports |

## 🔧 Troubleshooting

### MongoDB Connection Error
```
Error: Could not connect to MongoDB
```
**Solution**: Make sure MongoDB is running on port 27017

### No Routes Found
```
Error: No routes found in database
```
**Solution**: Run `python seed_db.py` again

### Port Already in Use
```
Error: Address already in use
```
**Solution**: Change port in app.py or kill the process using port 5000

### Location Not Working (Nearby Stops)
**Solution**: 
- Use HTTPS or localhost (HTTP is fine for localhost)
- Allow location permissions in browser
- Check browser console for errors

## 📊 Sample Data

The seed script adds 20 bus routes including:
- Bus 4: Swargate to Shivajinagar
- Bus 105: Hadapsar to Katraj
- Bus 50: Pune Station to Kothrud
- Bus 1: Shivajinagar to Swargate
- Bus 2: Hadapsar to Deccan
- And 15 more routes...

## 🎨 Customization

### Change Theme Colors
Edit the CSS variables in any HTML template:
```css
:root {
  --orange: #F15A22;  /* Primary color */
  --dark: #111318;    /* Background */
  --card: #1A1D24;    /* Card background */
}
```

### Add More Routes
Edit `backend/seed_db.py` and add to the `routes` array, then run:
```bash
python seed_db.py
```

## 📞 Support

For issues or questions:
1. Check the ENHANCEMENTS.md file
2. Review the code comments in app.py
3. Check MongoDB connection
4. Verify all dependencies are installed

## 🎉 You're All Set!

Enjoy exploring the enhanced Smart PMPML bus application!

