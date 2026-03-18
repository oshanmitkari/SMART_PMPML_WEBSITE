# 📸 Screenshots Guide

This folder contains screenshots of the Smart PMPML application.

## 📋 Required Screenshots

Please capture the following screenshots and save them in this folder:

### 1. Authentication Pages
- **`login.png`** - Login page showing the login form
- **`register.png`** - Registration page with all fields

### 2. Customer Panel
- **`customer-dashboard.png`** - Customer dashboard with all 10 features
- **`fare-calculator.png`** - Fare calculator page with autocomplete dropdown visible
- **`find-bus.png`** - Find bus page with autocomplete suggestions
- **`trip-planner.png`** - Trip planner with autocomplete feature
- **`bus-passes.png`** - Bus passes purchase page
- **`live-tracking.png`** - Live tracking page
- **`report-damage.png`** - Damage report form with photo upload

### 3. Admin Panel
- **`admin-dashboard.png`** - Admin dashboard showing statistics
- **`admin-reports.png`** - Admin viewing damage reports with photos
- **`admin-routes.png`** - Admin managing bus routes
- **`admin-passes.png`** - Admin viewing all purchased passes

### 4. Conductor Panel
- **`conductor-dashboard.png`** - Conductor dashboard
- **`pass-verification.png`** - Pass verification page showing verified pass
- **`conductor-report.png`** - Conductor reporting damage

### 5. Feature Demonstrations
- **`autocomplete-demo.png`** - Close-up of autocomplete dropdown in action
- **`simplified-pass-id.png`** - Screenshot showing the new PMPML01 format
- **`mobile-view.png`** - Mobile responsive view (optional)

---

## 🎯 Screenshot Guidelines

### Quality
- **Resolution:** At least 1920x1080 (Full HD)
- **Format:** PNG (preferred) or JPG
- **File size:** Keep under 500KB per image (compress if needed)

### Content
- **Show full page** including navigation and headers
- **Include data** - Use actual data, not empty forms
- **Highlight features** - Show autocomplete dropdowns, filled forms, etc.
- **Use demo accounts** - Login with provided credentials

### Tools
- **Windows:** Snipping Tool, Snip & Sketch, or Win + Shift + S
- **Mac:** Cmd + Shift + 4
- **Browser:** F12 → Device toolbar for mobile views
- **Extensions:** Awesome Screenshot, Nimbus Screenshot

---

## 📝 How to Take Screenshots

### 1. Login Page
1. Open `http://127.0.0.1:5000/login`
2. Take screenshot showing the login form and "Register here" link
3. Save as `login.png`

### 2. Registration Page
1. Click "Register here"
2. Fill in some sample data
3. Take screenshot before submitting
4. Save as `register.png`

### 3. Customer Dashboard
1. Login as `customer1` / `customer123`
2. Take screenshot of the dashboard showing all 10 feature cards
3. Save as `customer-dashboard.png`

### 4. Fare Calculator with Autocomplete
1. Go to Fare Calculator
2. Click on "Source" field
3. Type "shiv" to show autocomplete dropdown
4. Take screenshot with dropdown visible
5. Save as `fare-calculator.png`

### 5. Find Bus with Autocomplete
1. Go to Find Bus
2. Click on "Destination" field
3. Type "hada" to show suggestions
4. Take screenshot with dropdown visible
5. Save as `find-bus.png`

### 6. Trip Planner with Autocomplete
1. Go to Trip Planner
2. Show autocomplete in action
3. Save as `trip-planner.png`

### 7. Admin Dashboard
1. Logout and login as `admin` / `admin123`
2. Take screenshot of admin dashboard with statistics
3. Save as `admin-dashboard.png`

### 8. Admin Reports
1. Go to "View All Reports"
2. Make sure there are damage reports with photos
3. Take screenshot showing uploaded photos
4. Save as `admin-reports.png`

### 9. Conductor Dashboard
1. Logout and login as `conductor1` / `conductor123`
2. Take screenshot of conductor dashboard
3. Save as `conductor-dashboard.png`

### 10. Pass Verification
1. First, purchase a pass as customer (note the Pass ID)
2. Login as conductor
3. Go to "Verify Pass"
4. Enter the Pass ID (e.g., PMPML01)
5. Take screenshot showing verified pass details
6. Save as `pass-verification.png`

### 11. Autocomplete Demo
1. Take a close-up screenshot of autocomplete dropdown
2. Show multiple suggestions
3. Save as `autocomplete-demo.png`

---

## 🔄 After Taking Screenshots

1. **Compress images** if they're too large:
   - Use TinyPNG.com or similar tools
   - Keep quality high but file size reasonable

2. **Add to Git:**
   ```bash
   git add screenshots/
   git commit -m "Add application screenshots"
   git push
   ```

3. **Verify on GitHub:**
   - Check that images display correctly in README.md
   - Ensure all images are visible

---

## 📐 Image Dimensions

Recommended dimensions for different screenshot types:

- **Full page:** 1920x1080 or 1366x768
- **Feature close-up:** 800x600
- **Mobile view:** 375x667 (iPhone) or 360x640 (Android)
- **Autocomplete dropdown:** 600x400

---

## ✅ Checklist

Before pushing to GitHub, ensure you have:

- [ ] login.png
- [ ] register.png
- [ ] customer-dashboard.png
- [ ] fare-calculator.png (with autocomplete visible)
- [ ] find-bus.png (with autocomplete visible)
- [ ] trip-planner.png (with autocomplete visible)
- [ ] admin-dashboard.png
- [ ] admin-reports.png (showing photos)
- [ ] conductor-dashboard.png
- [ ] pass-verification.png (showing verified pass)
- [ ] autocomplete-demo.png
- [ ] All images are compressed and under 500KB
- [ ] All images are clear and readable

---

## 🎨 Optional Enhancements

- Add annotations/arrows to highlight features
- Create a GIF showing autocomplete in action
- Add mobile responsive screenshots
- Create a video demo (upload to YouTube and link in README)

---

**Happy screenshotting! 📸**

