#!/usr/bin/env python3
"""
Deployment verification script for Face Recognition Attendance System
"""

import os
import sqlite3
import database

def verify_database():
    """Verify database structure and tables."""
    print("Verifying Database...")
    
    if not os.path.exists('attendance_system.db'):
        print("Database file not found")
        return False
    
    conn = sqlite3.connect('attendance_system.db')
    cursor = conn.cursor()
    
    # Check tables
    cursor.execute("SELECT name FROM sqlite_master WHERE type='table'")
    tables = [row[0] for row in cursor.fetchall()]
    
    expected_tables = ['students', 'attendance', 'admin_settings', 'geofence_locations', 'email_logs']
    
    print(f"Database file exists: attendance_system.db")
    print(f"Tables found: {tables}")
    
    for table in expected_tables:
        if table in tables:
            print(f"Table '{table}' exists")
        else:
            print(f"Table '{table}' missing")
            return False
    
    conn.close()
    return True

def verify_files():
    """Verify all required files exist."""
    print("\n🔍 Verifying Files...")
    
    required_files = [
        'main_new.py',
        'admin_app.py',
        'student_app.py',
        'attendance_service.py',
        'face_utils.py',
        'database.py',
        'requirements.txt',
        'haarcascade_frontalface_default.xml'
    ]
    
    for file in required_files:
        if os.path.exists(file):
            print(f"✅ {file}")
        else:
            print(f"❌ {file} missing")
            return False
    
    return True

def verify_directories():
    """Verify required directories exist."""
    print("\n🔍 Verifying Directories...")
    
    required_dirs = ['TrainingImage', 'TrainingImageLabel']
    
    for dir_name in required_dirs:
        if os.path.exists(dir_name):
            print(f"✅ {dir_name}/")
        else:
            print(f"⚠️  {dir_name}/ will be created automatically")
    
    return True

def verify_dependencies():
    """Verify Python dependencies."""
    print("\n🔍 Verifying Dependencies...")
    
    try:
        import cv2
        print("✅ OpenCV")
    except ImportError:
        print("❌ OpenCV not installed")
        return False
    
    try:
        import numpy
        print("✅ NumPy")
    except ImportError:
        print("❌ NumPy not installed")
        return False
    
    try:
        import PIL
        print("✅ Pillow")
    except ImportError:
        print("❌ Pillow not installed")
        return False
    
    try:
        import pandas
        print("✅ Pandas")
    except ImportError:
        print("❌ Pandas not installed")
        return False
    
    try:
        import mediapipe
        print("✅ MediaPipe")
    except ImportError:
        print("❌ MediaPipe not installed")
        return False
    
    return True

def verify_admin_settings():
    """Verify admin settings are initialized."""
    print("\n🔍 Verifying Admin Settings...")
    
    admin_user = database.get_admin_setting('admin_username', 'admin')
    admin_pass = database.get_admin_setting('admin_password', 'admin123')
    
    print(f"✅ Admin username: {admin_user}")
    print(f"✅ Admin password: {'*' * len(admin_pass)}")
    
    return True

def main():
    """Run all verification checks."""
    print("FACE RECOGNITION ATTENDANCE SYSTEM - DEPLOYMENT VERIFICATION")
    print("=" * 60)
    
    all_good = True
    
    # Check files
    if not verify_files():
        all_good = False
    
    # Check directories
    if not verify_directories():
        all_good = False
    
    # Check dependencies
    if not verify_dependencies():
        all_good = False
        print("\n💡 To install dependencies, run:")
        print("   pip install -r requirements.txt")
    
    # Check database
    if not verify_database():
        all_good = False
    
    # Check admin settings
    if not verify_admin_settings():
        all_good = False
    
    print("\n" + "=" * 60)
    
    if all_good:
        print("🎉 DEPLOYMENT VERIFICATION SUCCESSFUL!")
        print("\n📋 NEXT STEPS:")
        print("1. Run: python main_new.py")
        print("2. Login as admin (username: admin, password: admin123)")
        print("3. Configure email settings")
        print("4. Set classroom location")
        print("5. Register students")
        print("6. Start taking attendance")
    else:
        print("❌ DEPLOYMENT VERIFICATION FAILED!")
        print("Please fix the issues above before proceeding.")
    
    return all_good

if __name__ == "__main__":
    main()
