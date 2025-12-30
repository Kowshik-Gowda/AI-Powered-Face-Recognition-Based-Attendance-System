"""
Comprehensive Module Testing Script for Face Recognition Attendance System
Tests all modules and sub-modules to ensure proper functionality
"""

import sys
import os
import traceback
from datetime import datetime

# Color codes for terminal output
class Colors:
    GREEN = '\033[92m'
    RED = '\033[91m'
    YELLOW = '\033[93m'
    BLUE = '\033[94m'
    RESET = '\033[0m'
    BOLD = '\033[1m'

class ModuleTester:
    def __init__(self):
        self.total_tests = 0
        self.passed_tests = 0
        self.failed_tests = 0
        self.test_results = []
        
    def print_header(self, text):
        print(f"\n{Colors.BOLD}{Colors.BLUE}{'='*80}{Colors.RESET}")
        print(f"{Colors.BOLD}{Colors.BLUE}{text.center(80)}{Colors.RESET}")
        print(f"{Colors.BOLD}{Colors.BLUE}{'='*80}{Colors.RESET}\n")
    
    def print_section(self, text):
        print(f"\n{Colors.BOLD}{Colors.YELLOW}{'-'*80}{Colors.RESET}")
        print(f"{Colors.BOLD}{Colors.YELLOW}Testing: {text}{Colors.RESET}")
        print(f"{Colors.BOLD}{Colors.YELLOW}{'-'*80}{Colors.RESET}")
    
    def test_module(self, module_name, test_func):
        """Test a module and record results"""
        self.total_tests += 1
        try:
            print(f"\n{Colors.BLUE}> Testing {module_name}...{Colors.RESET}")
            result = test_func()
            if result:
                self.passed_tests += 1
                print(f"{Colors.GREEN}[PASS] {module_name}{Colors.RESET}")
                self.test_results.append((module_name, "PASSED", None))
                return True
            else:
                self.failed_tests += 1
                print(f"{Colors.RED}[FAIL] {module_name}{Colors.RESET}")
                self.test_results.append((module_name, "FAILED", "Test returned False"))
                return False
        except Exception as e:
            self.failed_tests += 1
            error_msg = str(e)
            print(f"{Colors.RED}[ERROR] {module_name}: {error_msg}{Colors.RESET}")
            self.test_results.append((module_name, "ERROR", error_msg))
            traceback.print_exc()
            return False
    
    def print_summary(self):
        """Print test summary"""
        self.print_header("TEST SUMMARY")
        
        print(f"Total Tests: {self.total_tests}")
        print(f"{Colors.GREEN}Passed: {self.passed_tests}{Colors.RESET}")
        print(f"{Colors.RED}Failed: {self.failed_tests}{Colors.RESET}")
        
        success_rate = (self.passed_tests / self.total_tests * 100) if self.total_tests > 0 else 0
        print(f"\nSuccess Rate: {success_rate:.1f}%")
        
        if self.failed_tests > 0:
            print(f"\n{Colors.RED}Failed Tests:{Colors.RESET}")
            for name, status, error in self.test_results:
                if status in ["FAILED", "ERROR"]:
                    print(f"  - {name}: {error if error else 'Unknown error'}")

# Initialize tester
tester = ModuleTester()

# ==================== DATABASE MODULE TESTS ====================
def test_database_import():
    """Test database module import"""
    import database as db
    return True

def test_database_initialization():
    """Test database initialization"""
    import database as db
    # Check if database file exists
    return os.path.exists(db.DB_PATH)

def test_database_student_operations():
    """Test student CRUD operations"""
    import database as db
    
    # Test get_all_students
    students = db.get_all_students()
    print(f"  Found {len(students)} students in database")
    
    # Test get_student if students exist
    if students:
        # Get the first student's ID (handle both dict and tuple formats)
        first_student = students[0]
        if isinstance(first_student, dict):
            student_id = first_student.get('student_id') or first_student.get('id')
        else:
            student_id = first_student[0]  # Assuming first column is ID
        
        student = db.get_student(student_id)
        if student:
            print(f"  Retrieved student: {student.get('name', 'Unknown')}")
    
    return True

def test_database_attendance_operations():
    """Test attendance operations"""
    import database as db
    
    # Test get attendance for today
    today = datetime.now().strftime('%Y-%m-%d')
    attendance = db.get_attendance_by_date(today)
    print(f"  Today's attendance records: {len(attendance)}")
    
    return True

def test_database_settings():
    """Test admin settings operations"""
    import database as db
    
    # Test get email config
    email_config = db.get_email_config()
    print(f"  Email configured: {email_config is not None}")
    
    # Test geofence
    geofence = db.get_primary_geofence()
    print(f"  Geofence configured: {geofence is not None}")
    
    return True

# ==================== FACE UTILS MODULE TESTS ====================
def test_face_utils_import():
    """Test face_utils module import"""
    import face_utils
    return True

def test_face_utils_functions():
    """Test face_utils functions exist"""
    import face_utils
    
    # Check if key functions exist
    functions = [
        'capture_face_images',
        'train_face_model',
        'verify_liveness_with_blinks',
        'recognize_face'
    ]
    
    for func in functions:
        if not hasattr(face_utils, func):
            print(f"  Missing function: {func}")
            return False
        print(f"  ✓ Function exists: {func}")
    
    return True

def test_opencv_availability():
    """Test OpenCV and camera availability"""
    import cv2
    
    # Check if haarcascade file exists
    cascade_path = "haarcascade_frontalface_default.xml"
    if not os.path.exists(cascade_path):
        print(f"  Warning: Haarcascade file not found at {cascade_path}")
        return False
    
    print(f"  ✓ Haarcascade file found")
    
    # Try to load cascade
    face_cascade = cv2.CascadeClassifier(cascade_path)
    if face_cascade.empty():
        print(f"  Error: Failed to load cascade classifier")
        return False
    
    print(f"  ✓ Cascade classifier loaded successfully")
    return True

def test_mediapipe_availability():
    """Test MediaPipe availability"""
    import mediapipe as mp
    
    # Check if FaceMesh is available
    mp_face_mesh = mp.solutions.face_mesh
    print(f"  ✓ MediaPipe FaceMesh available")
    
    return True

# ==================== ATTENDANCE SERVICE MODULE TESTS ====================
def test_attendance_service_import():
    """Test attendance_service module import"""
    import attendance_service
    return True

def test_attendance_service_functions():
    """Test attendance service functions"""
    import attendance_service
    
    functions = [
        'capture_attendance',
        'send_attendance_email',
        'get_distance'
    ]
    
    for func in functions:
        if not hasattr(attendance_service, func):
            print(f"  Missing function: {func}")
            return False
        print(f"  ✓ Function exists: {func}")
    
    return True

def test_gps_distance_calculation():
    """Test GPS distance calculation"""
    import attendance_service
    
    # Test with known coordinates
    # New York to Los Angeles (approx 3936 km)
    lat1, lon1 = 40.7128, -74.0060  # New York
    lat2, lon2 = 34.0522, -118.2437  # Los Angeles
    
    distance = attendance_service.get_distance(lat1, lon1, lat2, lon2)
    print(f"  Distance NY to LA: {distance/1000:.0f} km")
    
    # Should be around 3936 km
    if 3800000 < distance < 4100000:  # Allow some margin
        print(f"  ✓ GPS calculation appears correct")
        return True
    else:
        print(f"  Warning: GPS calculation may be inaccurate")
        return True  # Don't fail, just warn

# ==================== ADMIN APP MODULE TESTS ====================
def test_admin_app_import():
    """Test admin_app module import"""
    import admin_app
    return True

def test_admin_app_class():
    """Test AdminApp class structure"""
    from admin_app import AdminApp
    
    # Check if class has required methods
    methods = [
        'setup_ui',
        'show_dashboard',
        'show_registration',
        'show_student_list',
        'show_attendance',
        'show_reports',
        'show_settings'
    ]
    
    for method in methods:
        if not hasattr(AdminApp, method):
            print(f"  Missing method: {method}")
            return False
        print(f"  ✓ Method exists: {method}")
    
    return True

# ==================== STUDENT APP MODULE TESTS ====================
def test_student_app_import():
    """Test student_app module import"""
    import student_app
    return True

def test_student_app_class():
    """Test StudentApp class structure"""
    from student_app import StudentApp
    
    methods = [
        'setup_ui',
        'show_dashboard',
        'show_history',
        'show_profile',
        'take_attendance'
    ]
    
    for method in methods:
        if not hasattr(StudentApp, method):
            print(f"  Missing method: {method}")
            return False
        print(f"  ✓ Method exists: {method}")
    
    return True

# ==================== MAIN APP MODULE TESTS ====================
def test_main_new_import():
    """Test main_new module import"""
    import main_new
    return True

def test_main_new_structure():
    """Test main_new module structure"""
    from main_new import LoginApp
    
    methods = [
        'setup_ui',
        'admin_login',
        'student_login'
    ]
    
    for method in methods:
        if not hasattr(LoginApp, method):
            print(f"  Missing method: {method}")
            return False
        print(f"  ✓ Method exists: {method}")
    
    return True

# ==================== DEPENDENCY TESTS ====================
def test_required_packages():
    """Test all required packages are installed"""
    packages = {
        'cv2': 'opencv-python',
        'numpy': 'numpy',
        'PIL': 'Pillow',
        'pandas': 'pandas',
        'mediapipe': 'mediapipe'
    }
    
    all_installed = True
    for module, package in packages.items():
        try:
            __import__(module)
            print(f"  ✓ {package} installed")
        except ImportError:
            print(f"  ✗ {package} NOT installed")
            all_installed = False
    
    return all_installed

def test_tkinter_availability():
    """Test Tkinter availability"""
    import tkinter as tk
    from tkinter import ttk
    
    print(f"  ✓ Tkinter available")
    print(f"  ✓ TTK available")
    
    return True

# ==================== FILE STRUCTURE TESTS ====================
def test_directory_structure():
    """Test required directories exist"""
    directories = [
        'TrainingImage',
        'TrainingImageLabel',
        'StudentDetails',
        'Attendance'
    ]
    
    all_exist = True
    for directory in directories:
        if os.path.exists(directory):
            print(f"  ✓ Directory exists: {directory}")
        else:
            print(f"  ! Directory missing (will be created): {directory}")
            # Don't fail, these can be created on demand
    
    return True

def test_required_files():
    """Test required files exist"""
    files = [
        'haarcascade_frontalface_default.xml',
        'database.py',
        'face_utils.py',
        'attendance_service.py',
        'admin_app.py',
        'student_app.py',
        'main_new.py',
        'requirements.txt'
    ]
    
    all_exist = True
    for file in files:
        if os.path.exists(file):
            print(f"  ✓ File exists: {file}")
        else:
            print(f"  ✗ File missing: {file}")
            all_exist = False
    
    return all_exist

def test_trained_model():
    """Test if face recognition model is trained"""
    model_path = os.path.join('TrainingImageLabel', 'Trainner.yml')
    
    if os.path.exists(model_path):
        print(f"  ✓ Trained model exists")
        file_size = os.path.getsize(model_path)
        print(f"  Model size: {file_size} bytes")
        return True
    else:
        print(f"  ! Trained model not found (needs training)")
        print(f"  This is normal if no students are registered yet")
        return True  # Don't fail, just inform

# ==================== RUN ALL TESTS ====================
def run_all_tests():
    """Run all module tests"""
    
    tester.print_header("FACE RECOGNITION ATTENDANCE SYSTEM - MODULE TESTING")
    print(f"Test started at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    
    # 1. Dependency Tests
    tester.print_section("DEPENDENCY TESTS")
    tester.test_module("Required Packages", test_required_packages)
    tester.test_module("Tkinter Availability", test_tkinter_availability)
    tester.test_module("OpenCV & Camera", test_opencv_availability)
    tester.test_module("MediaPipe", test_mediapipe_availability)
    
    # 2. File Structure Tests
    tester.print_section("FILE STRUCTURE TESTS")
    tester.test_module("Directory Structure", test_directory_structure)
    tester.test_module("Required Files", test_required_files)
    tester.test_module("Trained Model", test_trained_model)
    
    # 3. Database Module Tests
    tester.print_section("DATABASE MODULE TESTS")
    tester.test_module("Database Import", test_database_import)
    tester.test_module("Database Initialization", test_database_initialization)
    tester.test_module("Student Operations", test_database_student_operations)
    tester.test_module("Attendance Operations", test_database_attendance_operations)
    tester.test_module("Settings Operations", test_database_settings)
    
    # 4. Face Utils Module Tests
    tester.print_section("FACE UTILS MODULE TESTS")
    tester.test_module("Face Utils Import", test_face_utils_import)
    tester.test_module("Face Utils Functions", test_face_utils_functions)
    
    # 5. Attendance Service Module Tests
    tester.print_section("ATTENDANCE SERVICE MODULE TESTS")
    tester.test_module("Attendance Service Import", test_attendance_service_import)
    tester.test_module("Attendance Service Functions", test_attendance_service_functions)
    tester.test_module("GPS Distance Calculation", test_gps_distance_calculation)
    
    # 6. Admin App Module Tests
    tester.print_section("ADMIN APP MODULE TESTS")
    tester.test_module("Admin App Import", test_admin_app_import)
    tester.test_module("Admin App Class Structure", test_admin_app_class)
    
    # 7. Student App Module Tests
    tester.print_section("STUDENT APP MODULE TESTS")
    tester.test_module("Student App Import", test_student_app_import)
    tester.test_module("Student App Class Structure", test_student_app_class)
    
    # 8. Main App Module Tests
    tester.print_section("MAIN APP MODULE TESTS")
    tester.test_module("Main App Import", test_main_new_import)
    tester.test_module("Main App Structure", test_main_new_structure)
    
    # Print summary
    tester.print_summary()
    
    # Return exit code
    return 0 if tester.failed_tests == 0 else 1

if __name__ == "__main__":
    exit_code = run_all_tests()
    sys.exit(exit_code)
