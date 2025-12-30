# System Architecture

## High-Level Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                    FACE RECOGNITION ATTENDANCE SYSTEM            │
└─────────────────────────────────────────────────────────────────┘
                              │
                    ┌─────────┴─────────┐
                    │                   │
            ┌───────▼────────┐   ┌──────▼──────────┐
            │  LOGIN SCREEN  │   │  (main_new.py)  │
            └───────┬────────┘   └─────────────────┘
                    │
        ┌───────────┴───────────┐
        │                       │
    ┌───▼────────┐      ┌──────▼────────┐
    │ ADMIN PATH │      │ STUDENT PATH  │
    └───┬────────┘      └──────┬────────┘
        │                      │
    ┌───▼──────────────┐   ┌──▼──────────────┐
    │  ADMIN MODULE    │   │ STUDENT MODULE  │
    │ (admin_app.py)   │   │(student_app.py) │
    └───┬──────────────┘   └──┬──────────────┘
        │                     │
        │  ┌──────────────────┘
        │  │
        └──┴──────────────────┐
                              │
                    ┌─────────▼──────────┐
                    │  ATTENDANCE SERVICE│
                    │(attendance_service)│
                    └─────────┬──────────┘
                              │
        ┌─────────────────────┼─────────────────────┐
        │                     │                     │
    ┌───▼────────┐    ┌──────▼──────┐    ┌────────▼──────┐
    │   FACE     │    │  LIVENESS   │    │  LOCATION     │
    │RECOGNITION│    │ DETECTION   │    │VERIFICATION   │
    │(face_utils)    │(face_utils) │    │(attendance_   │
    │            │    │            │    │ service)      │
    └────────────┘    └────────────┘    └───────────────┘
        │                   │                     │
        └───────────────────┼─────────────────────┘
                            │
                    ┌───────▼────────┐
                    │  EMAIL NOTIFY  │
                    │(attendance_    │
                    │ service)       │
                    └────────────────┘
                            │
                    ┌───────▼────────┐
                    │   DATABASE     │
                    │ (database.py)  │
                    │ SQLite DB      │
                    └────────────────┘
```

---

## Module Interaction Flow

### 1. Admin Registration Flow
```
Admin Login
    ↓
Register Student Form
    ↓
Capture Face Images (100 images)
    ↓
Save to TrainingImage/
    ↓
Train Model (LBPH)
    ↓
Save Model to TrainingImageLabel/
    ↓
Store Student in Database
    ↓
Success Message
```

### 2. Student Login & Portal Flow
```
Student Login (ID + Email)
    ↓
Verify in Database
    ↓
Open Student Portal
    ├─ Dashboard (stats)
    ├─ Attendance History
    ├─ Profile (edit email)
    └─ Take Attendance Button
```

### 3. Attendance Capture Flow
```
Open Camera
    ↓
Face Detection (Haar Cascade)
    ↓
Face Recognition (LBPH)
    ↓
Liveness Check
    ├─ Blink Detection (3 blinks)
    ├─ Motion Detection (10 frames)
    └─ Texture Analysis
    ↓
Location Verification (GPS)
    ├─ Calculate Distance
    └─ Check if within Radius
    ↓
Mark Attendance in Database
    ↓
Send Email Notification
    ↓
Show Success Message
```

---

## Component Breakdown

### Frontend Layer
```
main_new.py
├── LoginApp (Tkinter)
│   ├── Admin Login Dialog
│   └── Student Login Dialog
│
admin_app.py
├── AdminApp (Tkinter)
│   ├── Dashboard
│   ├── Registration Form
│   ├── Student Management
│   ├── Attendance Records
│   ├── Reports
│   └── Settings
│
student_app.py
└── StudentApp (Tkinter)
    ├── Dashboard
    ├── Attendance History
    ├── Profile
    └── Take Attendance
```

### Business Logic Layer
```
face_utils.py
├── verify_liveness_with_blinks()
├── capture_face_images()
├── train_face_model()
├── recognize_face()
└── Helper functions

attendance_service.py
├── get_distance()
├── send_attendance_email()
└── capture_attendance()
```

### Data Layer
```
database.py
├── Student Operations
│   ├── add_student()
│   ├── get_student()
│   ├── get_all_students()
│   ├── update_student_email()
│   └── delete_student()
│
├── Attendance Operations
│   ├── mark_attendance()
│   ├── get_attendance_by_date()
│   ├── get_student_attendance_history()
│   ├── get_attendance_percentage()
│   └── get_absent_students()
│
├── Admin Settings
│   ├── set_admin_setting()
│   ├── get_admin_setting()
│   ├── get_email_config()
│   └── set_email_config()
│
├── Geofence Operations
│   ├── add_geofence_location()
│   ├── get_geofence_locations()
│   └── get_primary_geofence()
│
└── Email Logging
    └── log_email()
```

---

## Data Flow Diagram

### Registration Process
```
┌──────────────┐
│ Admin Portal │
└──────┬───────┘
       │
       ├─→ Student Details Input
       │   (ID, Name, Branch, Semester, Email)
       │
       ├─→ Face Image Capture (100 images)
       │   └─→ Saved to TrainingImage/
       │
       ├─→ Model Training (LBPH)
       │   └─→ Saved to TrainingImageLabel/Trainner.yml
       │
       └─→ Database Insert
           └─→ attendance_system.db (students table)
```

### Attendance Process
```
┌──────────────┐
│ Camera Input │
└──────┬───────┘
       │
       ├─→ Face Detection (Haar Cascade)
       │
       ├─→ Face Recognition (LBPH)
       │   └─→ Compare with trained model
       │
       ├─→ Liveness Detection
       │   ├─→ Blink Detection (EAR)
       │   ├─→ Motion Detection (3D tracking)
       │   └─→ Texture Analysis (Laplacian)
       │
       ├─→ Location Verification
       │   ├─→ Get GPS coordinates
       │   └─→ Calculate distance from classroom
       │
       ├─→ Database Update
       │   └─→ Insert into attendance table
       │
       └─→ Email Notification
           ├─→ Compose HTML email
           ├─→ Send via SMTP
           └─→ Log in email_logs table
```

---

## Database Schema Relationships

```
┌─────────────────┐
│    STUDENTS     │
├─────────────────┤
│ id (PK)         │
│ name            │
│ branch          │
│ semester        │
│ email (UNIQUE)  │
│ created_at      │
│ face_encoding   │
│ is_active       │
└────────┬────────┘
         │ (1:N)
         │
         ├──────────────────────────┐
         │                          │
    ┌────▼──────────────┐   ┌──────▼──────────┐
    │   ATTENDANCE      │   │  EMAIL_LOGS     │
    ├───────────────────┤   ├─────────────────┤
    │ id (PK)           │   │ id (PK)         │
    │ student_id (FK)   │   │ student_id (FK) │
    │ date              │   │ email_type      │
    │ time              │   │ recipient_email │
    │ status            │   │ sent_at         │
    │ location_verified │   │ status          │
    │ liveness_verified │   └─────────────────┘
    │ created_at        │
    └───────────────────┘

┌──────────────────────┐
│  ADMIN_SETTINGS      │
├──────────────────────┤
│ id (PK)              │
│ setting_key (UNIQUE) │
│ setting_value        │
│ updated_at           │
└──────────────────────┘

┌──────────────────────┐
│ GEOFENCE_LOCATIONS   │
├──────────────────────┤
│ id (PK)              │
│ location_name        │
│ latitude             │
│ longitude            │
│ radius_meters        │
│ is_active            │
│ created_at           │
└──────────────────────┘
```

---

## Technology Stack Details

### Face Recognition
- **Algorithm**: LBPH (Local Binary Patterns Histograms)
- **Library**: OpenCV (cv2.face.LBPHFaceRecognizer)
- **Detection**: Haar Cascade Classifier
- **Confidence Threshold**: 50

### Liveness Detection
- **Blink Detection**: Eye Aspect Ratio (EAR) calculation
- **Motion Detection**: 3D nose tip tracking
- **Texture Analysis**: Laplacian variance
- **Library**: MediaPipe Face Mesh

### Location Verification
- **Algorithm**: Haversine formula
- **Coordinates**: Latitude/Longitude
- **Distance Unit**: Meters
- **Configurable Radius**: Default 100m

### Email Notifications
- **Protocol**: SMTP
- **Format**: HTML
- **Providers**: Gmail, Outlook, Custom SMTP

### Database
- **Type**: SQLite3
- **File**: attendance_system.db
- **Tables**: 6 (Students, Attendance, Settings, Geofence, EmailLogs, etc.)

### GUI Framework
- **Framework**: Tkinter
- **Color Scheme**: Modern dark theme (#0F172A primary)
- **Responsive**: Adaptive to window size

---

## Security Architecture

```
┌─────────────────────────────────────┐
│      AUTHENTICATION LAYER           │
├─────────────────────────────────────┤
│ Admin: Username + Password          │
│ Student: ID + Email Verification    │
└─────────────────────────────────────┘
                  │
┌─────────────────▼─────────────────┐
│    ANTI-SPOOFING LAYER            │
├───────────────────────────────────┤
│ Liveness Detection (3 layers)      │
│ - Blink Detection                 │
│ - Motion Detection                │
│ - Texture Analysis                │
└───────────────────────────────────┘
                  │
┌─────────────────▼─────────────────┐
│    LOCATION VERIFICATION LAYER     │
├───────────────────────────────────┤
│ GPS Geofencing                    │
│ - Latitude/Longitude Check        │
│ - Radius Validation               │
└───────────────────────────────────┘
                  │
┌─────────────────▼─────────────────┐
│    DATA INTEGRITY LAYER           │
├───────────────────────────────────┤
│ Duplicate Prevention              │
│ Soft Delete (data preservation)   │
│ Email Logging (audit trail)       │
└───────────────────────────────────┘
```

---

## Deployment Architecture

```
┌──────────────────────────────────────┐
│      SINGLE MACHINE DEPLOYMENT       │
├──────────────────────────────────────┤
│                                      │
│  ┌────────────────────────────────┐  │
│  │   Python Application           │  │
│  │   (main_new.py)                │  │
│  └────────────────────────────────┘  │
│                │                      │
│  ┌─────────────▼────────────────────┐ │
│  │   SQLite Database                │ │
│  │   (attendance_system.db)         │ │
│  └──────────────────────────────────┘ │
│                                      │
│  ┌────────────────────────────────┐  │
│  │   File Storage                 │  │
│  │   - TrainingImage/             │  │
│  │   - TrainingImageLabel/        │  │
│  │   - reports/                   │  │
│  └────────────────────────────────┘  │
│                                      │
│  ┌────────────────────────────────┐  │
│  │   Webcam/Camera                │  │
│  │   (USB or Built-in)            │  │
│  └────────────────────────────────┘  │
│                                      │
└──────────────────────────────────────┘
```

---

## Performance Considerations

| Component | Performance | Notes |
|-----------|-------------|-------|
| Face Detection | ~30ms per frame | Real-time at 30 FPS |
| Face Recognition | ~50ms per match | LBPH is fast |
| Liveness Check | ~10 seconds | Requires user interaction |
| Location Verification | <1ms | Simple distance calculation |
| Email Sending | ~2-5 seconds | Depends on network |
| Model Training | ~30-60 seconds | Per 100 images |
| Database Queries | <10ms | SQLite is fast for small DB |

---

## Scalability Notes

For production deployment with 1000+ students:
1. Consider migrating to PostgreSQL
2. Implement caching for frequently accessed data
3. Use async email sending
4. Implement batch report generation
5. Add database indexing on frequently queried fields
6. Consider distributed face recognition for multiple cameras

---

## Conclusion

A well-architected system with clear separation of concerns:
- **Presentation Layer**: Tkinter GUI (admin_app.py, student_app.py)
- **Business Logic Layer**: Face recognition and attendance (face_utils.py, attendance_service.py)
- **Data Layer**: SQLite database (database.py)
- **Entry Point**: Login screen (main_new.py)

All components are modular, maintainable, and extensible for future enhancements.
