"""
Database module for Face Recognition Attendance System.
Handles all SQLite operations for students, attendance, admin settings, and face encodings.
"""

import sqlite3
import os
from datetime import datetime
import json

DB_PATH = "attendance_system.db"

def init_database():
    """Initialize database with all required tables."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    # Students table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS students (
            id TEXT PRIMARY KEY,
            name TEXT NOT NULL,
            branch TEXT NOT NULL,
            semester INTEGER NOT NULL,
            email TEXT UNIQUE NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            face_encoding BLOB,
            is_active INTEGER DEFAULT 1
        )
    ''')
    
    # Attendance table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS attendance (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            student_id TEXT NOT NULL,
            date TEXT NOT NULL,
            time TEXT NOT NULL,
            status TEXT DEFAULT 'PRESENT',
            location_verified INTEGER DEFAULT 0,
            liveness_verified INTEGER DEFAULT 0,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (student_id) REFERENCES students(id),
            UNIQUE(student_id, date)
        )
    ''')
    
    # Admin settings table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS admin_settings (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            setting_key TEXT UNIQUE NOT NULL,
            setting_value TEXT NOT NULL,
            updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    # Geofence locations table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS geofence_locations (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            location_name TEXT NOT NULL,
            latitude REAL NOT NULL,
            longitude REAL NOT NULL,
            radius_meters REAL DEFAULT 100,
            is_active INTEGER DEFAULT 1,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    # Email notification log
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS email_logs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            student_id TEXT NOT NULL,
            email_type TEXT NOT NULL,
            recipient_email TEXT NOT NULL,
            sent_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            status TEXT DEFAULT 'SENT',
            FOREIGN KEY (student_id) REFERENCES students(id)
        )
    ''')
    
    conn.commit()
    conn.close()


# ==================== STUDENT OPERATIONS ====================

def add_student(student_id, name, branch, semester, email):
    """Add a new student to the database."""
    try:
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()
        
        # Clean up any inactive (soft-deleted) records with same ID or email
        # First, get the IDs of inactive students with matching ID or email
        cursor.execute('SELECT id FROM students WHERE (id = ? OR email = ?) AND is_active = 0', (student_id, email))
        inactive_ids = [row[0] for row in cursor.fetchall()]
        
        # Delete their attendance records
        for inactive_id in inactive_ids:
            cursor.execute('DELETE FROM attendance WHERE student_id = ?', (inactive_id,))
        
        # Delete the inactive student records
        cursor.execute('DELETE FROM students WHERE (id = ? OR email = ?) AND is_active = 0', (student_id, email))
        
        cursor.execute('''
            INSERT INTO students (id, name, branch, semester, email)
            VALUES (?, ?, ?, ?, ?)
        ''', (student_id, name, branch, semester, email))
        conn.commit()
        conn.close()
        return True, "Student added successfully"
    except sqlite3.IntegrityError as e:
        return False, f"Error: {str(e)}"
    except Exception as e:
        return False, f"Error: {str(e)}"


def get_student(student_id):
    """Get student details by ID."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute('''
        SELECT id, name, branch, semester, email, created_at, is_active
        FROM students WHERE id = ?
    ''', (student_id,))
    result = cursor.fetchone()
    conn.close()
    
    if result:
        return {
            'id': result[0],
            'name': result[1],
            'branch': result[2],
            'semester': result[3],
            'email': result[4],
            'created_at': result[5],
            'is_active': result[6]
        }
    return None


def get_all_students():
    """Get all active students."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute('''
        SELECT id, name, branch, semester, email, created_at
        FROM students WHERE is_active = 1
        ORDER BY name
    ''')
    results = cursor.fetchall()
    conn.close()
    
    students = []
    for row in results:
        students.append({
            'id': row[0],
            'name': row[1],
            'branch': row[2],
            'semester': row[3],
            'email': row[4],
            'created_at': row[5]
        })
    return students


def update_student_email(student_id, new_email):
    """Update student email."""
    try:
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()
        cursor.execute('''
            UPDATE students SET email = ? WHERE id = ?
        ''', (new_email, student_id))
        conn.commit()
        conn.close()
        return True, "Email updated successfully"
    except sqlite3.IntegrityError:
        return False, "Email already in use"
    except Exception as e:
        return False, f"Error: {str(e)}"


def delete_student(student_id):
    """Delete a student and their attendance records."""
    try:
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()
        
        # Delete attendance records first
        cursor.execute('DELETE FROM attendance WHERE student_id = ?', (student_id,))
        
        # Delete student record
        cursor.execute('DELETE FROM students WHERE id = ?', (student_id,))
        
        conn.commit()
        conn.close()
        return True, "Student deleted successfully"
    except Exception as e:
        return False, f"Error: {str(e)}"


def save_face_encoding(student_id, encoding):
    """Save face encoding for a student."""
    try:
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()
        cursor.execute('''
            UPDATE students SET face_encoding = ? WHERE id = ?
        ''', (encoding, student_id))
        conn.commit()
        conn.close()
        return True
    except Exception as e:
        print(f"Error saving face encoding: {e}")
        return False


def get_face_encoding(student_id):
    """Get face encoding for a student."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute('''
        SELECT face_encoding FROM students WHERE id = ?
    ''', (student_id,))
    result = cursor.fetchone()
    conn.close()
    return result[0] if result else None


# ==================== ATTENDANCE OPERATIONS ====================

def mark_attendance(student_id, date, time, location_verified=True, liveness_verified=True):
    """Mark attendance for a student."""
    try:
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()
        cursor.execute('''
            INSERT INTO attendance (student_id, date, time, status, location_verified, liveness_verified)
            VALUES (?, ?, ?, 'PRESENT', ?, ?)
        ''', (student_id, date, time, int(location_verified), int(liveness_verified)))
        conn.commit()
        conn.close()
        return True, "Attendance marked successfully"
    except sqlite3.IntegrityError:
        return False, "Attendance already marked for today"
    except Exception as e:
        return False, f"Error: {str(e)}"


def get_attendance_by_date(date):
    """Get all attendance records for a specific date."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute('''
        SELECT a.student_id, s.name, a.time, a.status, a.location_verified, a.liveness_verified
        FROM attendance a
        JOIN students s ON a.student_id = s.id
        WHERE a.date = ? AND s.is_active = 1
        ORDER BY a.time
    ''', (date,))
    results = cursor.fetchall()
    conn.close()
    
    records = []
    for row in results:
        records.append({
            'student_id': row[0],
            'name': row[1],
            'time': row[2],
            'status': row[3],
            'location_verified': bool(row[4]),
            'liveness_verified': bool(row[5])
        })
    return records


def get_student_attendance_history(student_id, start_date=None, end_date=None):
    """Get attendance history for a student."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    if start_date and end_date:
        cursor.execute('''
            SELECT date, time, status, location_verified, liveness_verified
            FROM attendance
            WHERE student_id = ? AND date BETWEEN ? AND ?
            ORDER BY date DESC
        ''', (student_id, start_date, end_date))
    else:
        cursor.execute('''
            SELECT date, time, status, location_verified, liveness_verified
            FROM attendance
            WHERE student_id = ?
            ORDER BY date DESC
        ''', (student_id,))
    
    results = cursor.fetchall()
    conn.close()
    
    records = []
    for row in results:
        records.append({
            'date': row[0],
            'time': row[1],
            'status': row[2],
            'location_verified': bool(row[3]),
            'liveness_verified': bool(row[4])
        })
    return records


def get_attendance_percentage(student_id):
    """Calculate attendance percentage for a student."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    # Total attendance days
    cursor.execute('''
        SELECT COUNT(DISTINCT date) FROM attendance WHERE student_id = ? AND status = 'PRESENT'
    ''', (student_id,))
    present_days = cursor.fetchone()[0]
    
    # Total working days (all unique dates in attendance table)
    cursor.execute('''
        SELECT COUNT(DISTINCT date) FROM attendance WHERE status = 'PRESENT'
    ''')
    total_days = cursor.fetchone()[0]
    
    conn.close()
    
    if total_days == 0:
        return 0.0
    return (present_days / total_days) * 100


def get_absent_students(date):
    """Get list of absent students for a date."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    # Get all active students
    cursor.execute('SELECT id, email FROM students WHERE is_active = 1')
    all_students = cursor.fetchall()
    
    # Get students who marked attendance on this date
    cursor.execute('SELECT student_id FROM attendance WHERE date = ?', (date,))
    present_students = set(row[0] for row in cursor.fetchall())
    
    conn.close()
    
    absent = []
    for student_id, email in all_students:
        if student_id not in present_students:
            absent.append({'student_id': student_id, 'email': email})
    
    return absent


# ==================== ADMIN SETTINGS ====================

def set_admin_setting(key, value):
    """Set an admin setting."""
    try:
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()
        cursor.execute('''
            INSERT OR REPLACE INTO admin_settings (setting_key, setting_value)
            VALUES (?, ?)
        ''', (key, value))
        conn.commit()
        conn.close()
        return True
    except Exception as e:
        print(f"Error setting admin setting: {e}")
        return False


def get_admin_setting(key, default=None):
    """Get an admin setting."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute('SELECT setting_value FROM admin_settings WHERE setting_key = ?', (key,))
    result = cursor.fetchone()
    conn.close()
    return result[0] if result else default


def get_email_config():
    """Get email configuration."""
    config = {
        'smtp_server': get_admin_setting('email_smtp_server', 'smtp.gmail.com'),
        'smtp_port': int(get_admin_setting('email_smtp_port', '587')),
        'sender_email': get_admin_setting('email_sender', ''),
        'sender_password': get_admin_setting('email_password', '')
    }
    return config


def set_email_config(smtp_server, smtp_port, sender_email, sender_password):
    """Set email configuration."""
    set_admin_setting('email_smtp_server', smtp_server)
    set_admin_setting('email_smtp_port', str(smtp_port))
    set_admin_setting('email_sender', sender_email)
    set_admin_setting('email_password', sender_password)
    return True


# ==================== GEOFENCE OPERATIONS ====================

def add_geofence_location(location_name, latitude, longitude, radius_meters=100):
    """Add a geofence location."""
    try:
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()
        cursor.execute('''
            INSERT INTO geofence_locations (location_name, latitude, longitude, radius_meters)
            VALUES (?, ?, ?, ?)
        ''', (location_name, latitude, longitude, radius_meters))
        conn.commit()
        conn.close()
        return True, "Location added successfully"
    except Exception as e:
        return False, f"Error: {str(e)}"


def get_geofence_locations():
    """Get all active geofence locations."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute('''
        SELECT id, location_name, latitude, longitude, radius_meters
        FROM geofence_locations WHERE is_active = 1
    ''')
    results = cursor.fetchall()
    conn.close()
    
    locations = []
    for row in results:
        locations.append({
            'id': row[0],
            'name': row[1],
            'latitude': row[2],
            'longitude': row[3],
            'radius': row[4]
        })
    return locations


def get_primary_geofence():
    """Get the primary (first) geofence location."""
    locations = get_geofence_locations()
    return locations[0] if locations else None


# ==================== EMAIL LOG OPERATIONS ====================

def log_email(student_id, email_type, recipient_email, status='SENT'):
    """Log an email notification."""
    try:
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()
        cursor.execute('''
            INSERT INTO email_logs (student_id, email_type, recipient_email, status)
            VALUES (?, ?, ?, ?)
        ''', (student_id, email_type, recipient_email, status))
        conn.commit()
        conn.close()
        return True
    except Exception as e:
        print(f"Error logging email: {e}")
        return False


# Initialize database on import
if not os.path.exists(DB_PATH):
    init_database()
else:
    # Ensure tables exist (in case of schema updates)
    init_database()
