#!/usr/bin/env python3
"""
Test script for attendance system
"""

import tkinter as tk
from tkinter import messagebox
import cv2
import os

def test_camera():
    """Test if camera is working."""
    print("Testing camera...")
    
    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        print("❌ Camera not found!")
        return False
    
    print("✅ Camera found!")
    
    # Try to capture a frame
    ret, frame = cap.read()
    if not ret:
        print("❌ Cannot capture frame!")
        cap.release()
        return False
    
    print("✅ Frame captured successfully!")
    
    # Show test window
    cv2.imshow('Camera Test - Press Q to close', frame)
    print("📸 Camera test window opened. Press Q to close.")
    
    # Wait for key press
    while True:
        key = cv2.waitKey(1) & 0xFF
        if key == ord('q'):
            break
        ret, frame = cap.read()
        if ret:
            cv2.imshow('Camera Test - Press Q to close', frame)
    
    cap.release()
    cv2.destroyAllWindows()
    print("✅ Camera test completed!")
    return True

def test_model():
    """Test if trained model exists."""
    print("\nTesting trained model...")
    
    if not os.path.exists("TrainingImageLabel/Trainner.yml"):
        print("❌ No trained model found!")
        return False
    
    print("✅ Trained model found!")
    
    try:
        recognizer = cv2.face.LBPHFaceRecognizer_create()
        recognizer.read("TrainingImageLabel/Trainner.yml")
        print("✅ Model loaded successfully!")
        return True
    except Exception as e:
        print(f"❌ Failed to load model: {e}")
        return False

def test_database():
    """Test database connection."""
    print("\nTesting database...")
    
    try:
        import database as db
        students = db.get_all_students()
        print(f"✅ Database connected! Found {len(students)} registered students.")
        
        if len(students) == 0:
            print("⚠️  No students registered. Please register students first.")
        
        return True
    except Exception as e:
        print(f"❌ Database error: {e}")
        return False

def test_attendance_service():
    """Test attendance service import."""
    print("\nTesting attendance service...")
    
    try:
        from attendance_service import capture_attendance
        print("✅ Attendance service imported successfully!")
        return True
    except Exception as e:
        print(f"❌ Attendance service error: {e}")
        return False

def main():
    """Run all tests."""
    print("🔍 FACE RECOGNITION ATTENDANCE SYSTEM - DIAGNOSTICS")
    print("=" * 60)
    
    tests = [
        ("Camera", test_camera),
        ("Trained Model", test_model),
        ("Database", test_database),
        ("Attendance Service", test_attendance_service)
    ]
    
    results = []
    
    for test_name, test_func in tests:
        print(f"\n🧪 Testing {test_name}...")
        try:
            result = test_func()
            results.append((test_name, result))
        except Exception as e:
            print(f"❌ {test_name} test failed: {e}")
            results.append((test_name, False))
    
    # Summary
    print("\n" + "=" * 60)
    print("📊 TEST RESULTS SUMMARY")
    print("=" * 60)
    
    all_passed = True
    for test_name, result in results:
        status = "✅ PASS" if result else "❌ FAIL"
        print(f"{test_name:20} : {status}")
        if not result:
            all_passed = False
    
    print("\n" + "=" * 60)
    
    if all_passed:
        print("🎉 ALL TESTS PASSED! System is ready to use.")
        print("\n📋 Next steps:")
        print("1. Run: python main_new.py")
        print("2. Register students if not done")
        print("3. Students can take attendance")
    else:
        print("⚠️  SOME TESTS FAILED! Please fix issues before using.")
        print("\n🔧 Common fixes:")
        print("• Camera: Check camera connection and drivers")
        print("• Model: Register and train students first")
        print("• Database: Check database file exists")
        print("• Service: Check all Python dependencies")
    
    print("\nPress Enter to exit...")
    input()

if __name__ == "__main__":
    main()
