# Face Recognition Attendance System - Setup Guide

## Overview
A complete face-based attendance system with three modules:
1. **Admin Module** - Register students, manage attendance, generate reports
2. **Student Module** - View profile, attendance history, take attendance
3. **Attendance Service** - Face recognition, liveness detection, GPS validation, email notifications

## Features

### Admin Features
- ✓ Student registration with ID, name, branch, semester, email
- ✓ Automatic face image capture (100 images per student)
- ✓ Automatic model training after registration
- ✓ Student management (view, delete)
- ✓ Attendance records view
- ✓ Report generation (Daily, Weekly, Monthly - CSV format)
- ✓ Email configuration
- ✓ Geofence location settings
- ✓ Dashboard with statistics

### Student Features
- ✓ Login with ID and email
- ✓ View personal profile (read-only except email)
- ✓ Edit email address
- ✓ View attendance history
- ✓ Check attendance percentage
- ✓ View today's status

### Attendance Features
- ✓ Real-time face recognition (LBPH algorithm)
- ✓ Liveness detection (blink + head motion + texture analysis)
- ✓ Spoof/fake image detection
- ✓ GPS location verification
- ✓ Automatic email notification on successful attendance
- ✓ Duplicate attendance prevention

## Installation

### 1. Install Python Dependencies
```bash
pip install -r requirements.txt
```

### 2. Initialize Database
The database will be created automatically on first run.

### 3. Configure Admin Credentials
Default admin login:
- Username: `admin`
- Password: `admin123`

Change these in the admin settings after first login.

## Usage

### Starting the System
```bash
python main_new.py
```

### Admin Workflow
1. Click "Admin Login"
2. Enter credentials (default: admin/admin123)
3. Register students:
   - Go to "Register Student"
   - Fill in student details
   - Click "Capture & Register"
   - Face images will be captured (100 images)
   - Model will train automatically
4. Manage students, view attendance, generate reports

### Student Workflow
1. Click "Student Login"
2. Enter Student ID and Email
3. View dashboard, history, and profile
4. Edit email if needed

### Taking Attendance
1. Student clicks "Take Attendance" (from student portal)
2. System opens camera
3. Student's face is recognized
4. Liveness check: Student must blink 3 times and move head
5. GPS location is verified
6. If all checks pass, attendance is marked
7. Email notification is sent

## Configuration

### Email Settings
Admin → Settings → Email Configuration
- SMTP Server: smtp.gmail.com (for Gmail)
- SMTP Port: 587
- Sender Email: your-email@gmail.com
- Sender Password: your-app-password (for Gmail, use App Password)

### Geofence Settings
Admin → Settings → Classroom Location
- Latitude: Classroom latitude
- Longitude: Classroom longitude
- Radius: Allowed distance in meters (default: 100m)

## Database Schema

### Students Table
- id (TEXT, PRIMARY KEY)
- name (TEXT)
- branch (TEXT)
- semester (INTEGER)
- email (TEXT, UNIQUE)
- created_at (TIMESTAMP)
- face_encoding (BLOB)
- is_active (INTEGER)

### Attendance Table
- id (INTEGER, PRIMARY KEY)
- student_id (TEXT, FOREIGN KEY)
- date (TEXT)
- time (TEXT)
- status (TEXT)
- location_verified (INTEGER)
- liveness_verified (INTEGER)
- created_at (TIMESTAMP)

### Admin Settings Table
- id (INTEGER, PRIMARY KEY)
- setting_key (TEXT, UNIQUE)
- setting_value (TEXT)
- updated_at (TIMESTAMP)

## File Structure
```
Face_recognition/
├── main_new.py              # Entry point (login screen)
├── admin_app.py             # Admin module
├── student_app.py           # Student module
├── attendance_service.py    # Attendance capture service
├── face_utils.py            # Face recognition utilities
├── database.py              # Database operations
├── requirements.txt         # Python dependencies
├── attendance_system.db     # SQLite database (auto-created)
├── TrainingImage/           # Student face images (auto-created)
├── TrainingImageLabel/      # Trained model (auto-created)
└── reports/                 # Generated reports (auto-created)
```

## Troubleshooting

### Camera Not Opening
- Check if camera is connected
- Ensure no other application is using the camera
- Try restarting the application

### Face Not Recognized
- Ensure good lighting
- Face should be clearly visible
- Move closer to camera
- Register more images if needed

### Liveness Check Failing
- Ensure good lighting
- Blink clearly 3 times
- Move head side to side
- Don't wear sunglasses or face masks

### Email Not Sending
- Check email configuration in admin settings
- Verify SMTP credentials
- For Gmail, use App Password (not regular password)
- Check internet connection

### GPS Location Not Verified
- Ensure device has GPS capability
- Check geofence settings in admin panel
- Verify classroom coordinates are correct

## Security Notes
- Change default admin password immediately
- Store email credentials securely
- Use HTTPS for production deployment
- Implement user session management for production
- Regularly backup the database

## Support
For issues or questions, contact the system administrator.
