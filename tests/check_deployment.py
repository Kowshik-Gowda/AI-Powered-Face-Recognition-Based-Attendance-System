import os
import sqlite3
import database

print("FACE RECOGNITION ATTENDANCE SYSTEM - DEPLOYMENT CHECK")
print("=" * 50)

# Check database
if os.path.exists('attendance_system.db'):
    print("Database file exists: OK")
    
    conn = sqlite3.connect('attendance_system.db')
    cursor = conn.cursor()
    cursor.execute("SELECT name FROM sqlite_master WHERE type='table'")
    tables = [row[0] for row in cursor.fetchall()]
    print(f"Tables: {tables}")
    conn.close()
else:
    print("Database file: MISSING")

# Check required files
required_files = ['main_new.py', 'admin_app.py', 'student_app.py', 'attendance_service.py', 'face_utils.py', 'database.py']
for file in required_files:
    if os.path.exists(file):
        print(f"{file}: OK")
    else:
        print(f"{file}: MISSING")

# Check dependencies
try:
    import cv2
    print("OpenCV: OK")
except:
    print("OpenCV: MISSING")

try:
    import numpy
    print("NumPy: OK")
except:
    print("NumPy: MISSING")

# Check admin settings
admin_user = database.get_admin_setting('admin_username', 'admin')
admin_pass = database.get_admin_setting('admin_password', 'admin123')
print(f"Admin username: {admin_user}")
print(f"Admin password: {'*' * len(admin_pass)}")

print("\nDEPLOYMENT CHECK COMPLETE")
print("Run: python main_new.py to start the system")
