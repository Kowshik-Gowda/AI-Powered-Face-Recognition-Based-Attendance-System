# Quick Start Guide

## Installation (2 minutes)
```bash
# Install dependencies
pip install -r requirements.txt

# Run the system
python main_new.py
```

## First Time Setup

### 1. Admin Login
- Username: `admin`
- Password: `admin123`

### 2. Configure Email (Optional but Recommended)
- Go to Settings → Email Configuration
- Enter Gmail SMTP details:
  - Server: smtp.gmail.com
  - Port: 587
  - Email: your-email@gmail.com
  - Password: your-app-password (Gmail App Password)

### 3. Set Classroom Location
- Go to Settings → Classroom Location
- Enter classroom coordinates (latitude, longitude)
- Set radius (default 100m)

### 4. Register First Student
- Go to Register Student
- Fill in details:
  - Student ID: 101
  - Name: John Doe
  - Branch: CSE
  - Semester: 1
  - Email: john@example.com
- Click "Capture & Register"
- Face images will be captured automatically
- Model will train automatically

## Daily Usage

### For Admin
1. Login with admin credentials
2. View dashboard for today's attendance
3. Check attendance records
4. Generate reports as needed

### For Students
1. Login with Student ID and Email
2. Click "Take Attendance"
3. Face camera
4. Blink 3 times and move head
5. Attendance marked automatically
6. Email confirmation sent

## Key Features

### Anti-Spoofing (Liveness Detection)
- Requires 3 blinks
- Requires head motion
- Detects texture changes
- Prevents photo/video spoofing

### Location Verification
- GPS-based geofencing
- Student must be within classroom radius
- Shows "Head to classroom first!" if outside

### Email Notifications
- Automatic email when attendance marked
- Includes date, time, student details
- Professional HTML format

### Reports
- Daily: All attendance for a date
- Weekly: 7-day attendance summary
- Monthly: 30-day attendance summary
- CSV format for easy import to Excel

## Default Credentials
- Admin Username: `admin`
- Admin Password: `admin123`

⚠️ **Change these immediately after first login!**

## Troubleshooting

| Issue | Solution |
|-------|----------|
| Camera not opening | Check camera connection, restart app |
| Face not recognized | Ensure good lighting, move closer |
| Liveness check fails | Blink clearly, move head, good lighting |
| Email not sending | Check SMTP settings, verify credentials |
| Location verification fails | Check geofence coordinates |

## File Locations
- Database: `attendance_system.db`
- Student images: `TrainingImage/`
- Trained model: `TrainingImageLabel/Trainner.yml`
- Reports: `reports/`

## Next Steps
1. Change admin password
2. Configure email settings
3. Set classroom location
4. Register students
5. Start taking attendance

---
For detailed information, see `SETUP_GUIDE.md`
