#!/usr/bin/env python3
"""
Start script for Face Recognition Attendance System
"""

import os
import sys
import subprocess

def check_python_version():
    """Check Python version compatibility."""
    version = sys.version_info
    if version.major < 3 or (version.major == 3 and version.minor < 7):
        print("ERROR: Python 3.7 or higher is required")
        print(f"Current version: {version.major}.{version.minor}.{version.micro}")
        return False
    return True

def install_dependencies():
    """Install required dependencies if not present."""
    print("Checking dependencies...")
    
    try:
        import cv2
        import numpy
        import PIL
        import pandas
        import mediapipe
        print("All dependencies are installed")
        return True
    except ImportError as e:
        print(f"Missing dependency: {e}")
        print("Installing dependencies...")
        
        try:
            subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
            print("Dependencies installed successfully")
            return True
        except subprocess.CalledProcessError:
            print("Failed to install dependencies")
            print("Please run manually: pip install -r requirements.txt")
            return False

def start_system():
    """Start the attendance system."""
    print("\n" + "="*50)
    print("FACE RECOGNITION ATTENDANCE SYSTEM")
    print("="*50)
    print("\nStarting system...")
    print("\nDefault Login Credentials:")
    print("  Admin: admin / admin123")
    print("\nPress Ctrl+C to stop the system")
    print("\n" + "-"*50)
    
    try:
        from main_new import main
        main()
    except KeyboardInterrupt:
        print("\n\nSystem stopped by user")
    except Exception as e:
        print(f"\nError starting system: {e}")
        print("Please check the error above and try again")

def main():
    """Main deployment function."""
    print("FACE RECOGNITION ATTENDANCE SYSTEM - DEPLOYMENT")
    print("=" * 50)
    
    # Check Python version
    if not check_python_version():
        return
    
    # Install dependencies
    if not install_dependencies():
        return
    
    # Start system
    start_system()

if __name__ == "__main__":
    main()
