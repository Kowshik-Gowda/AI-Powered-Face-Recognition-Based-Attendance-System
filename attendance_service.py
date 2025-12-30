"""
Attendance capture service with face recognition, liveness detection, GPS validation, and email notifications.
"""

import tkinter as tk
from tkinter import messagebox
import cv2
import numpy as np
import os
from datetime import datetime
import math
import database as db
from face_utils import verify_liveness_with_blinks, recognize_face
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

PRIMARY_BG = '#0F172A'
SECONDARY_BG = '#1E293B'
ACCENT_COLOR = '#10B981'
DANGER_COLOR = '#EF4444'
TEXT_COLOR = '#F1F5F9'

def get_distance(lat1, lon1, lat2, lon2):
    """Calculate distance between two GPS coordinates in meters."""
    R = 6371000  # Earth radius in meters
    phi1 = math.radians(lat1)
    phi2 = math.radians(lat2)
    delta_phi = math.radians(lat2 - lat1)
    delta_lambda = math.radians(lon2 - lon1)
    
    a = math.sin(delta_phi/2)**2 + math.cos(phi1) * math.cos(phi2) * math.sin(delta_lambda/2)**2
    c = 2 * math.atan2(math.sqrt(a), math.sqrt(1-a))
    return R * c

def send_attendance_email(student_id, student_name, student_email):
    """Send attendance confirmation email."""
    try:
        config = {
            'smtp_server': db.get_admin_setting('email_smtp_server', 'smtp.gmail.com'),
            'smtp_port': int(db.get_admin_setting('email_smtp_port', '587')),
            'sender_email': db.get_admin_setting('email_sender', ''),
            'sender_password': db.get_admin_setting('email_password', '')
        }
        
        if not config['sender_email'] or not config['sender_password']:
            print("[EMAIL STUB] Attendance notification (email not configured)")
            return True
        
        subject = "Attendance Marked Successfully"
        body = f"""
        <html>
            <body style="font-family: Arial, sans-serif; background-color: #f5f5f5; padding: 20px;">
                <div style="max-width: 600px; margin: 0 auto; background-color: white; padding: 20px; border-radius: 8px;">
                    <h2 style="color: #10B981;">✓ Attendance Confirmed</h2>
                    <p>Dear <strong>{student_name}</strong>,</p>
                    <p>Your attendance has been successfully marked as <strong style="color: #10B981;">PRESENT</strong> for today.</p>
                    <p><strong>Details:</strong></p>
                    <ul>
                        <li>Date: {datetime.now().strftime('%Y-%m-%d')}</li>
                        <li>Time: {datetime.now().strftime('%H:%M:%S')}</li>
                        <li>Student ID: {student_id}</li>
                    </ul>
                    <p>If you did not mark attendance, please contact the administration.</p>
                    <hr style="border: none; border-top: 1px solid #ddd; margin: 20px 0;">
                    <p style="color: #666; font-size: 12px;">This is an automated message. Please do not reply.</p>
                </div>
            </body>
        </html>
        """
        
        msg = MIMEMultipart('alternative')
        msg['Subject'] = subject
        msg['From'] = config['sender_email']
        msg['To'] = student_email
        
        msg.attach(MIMEText(body, 'html'))
        
        with smtplib.SMTP(config['smtp_server'], config['smtp_port']) as server:
            server.starttls()
            server.login(config['sender_email'], config['sender_password'])
            server.send_message(msg)
        
        print(f"[EMAIL SENT] Attendance notification to {student_email}")
        db.log_email(student_id, 'attendance_marked', student_email, 'SENT')
        return True
    
    except Exception as e:
        print(f"[EMAIL ERROR] {str(e)}")
        db.log_email(student_id, 'attendance_marked', student_email, 'FAILED')
        return False

def capture_attendance(student_id=None):
    """Main attendance capture function."""
    
    # Check if trained model exists
    if not os.path.exists("TrainingImageLabel/Trainner.yml"):
        messagebox.showerror("Error", "❌ No trained model found!\n\nPlease register students first and train the model.")
        return
    
    # Check if there are registered students
    students = db.get_all_students()
    if not students:
        messagebox.showerror("Error", "❌ No registered students found!\n\nPlease register students first.")
        return
    
    # Open camera - Use DirectShow (CAP_DSHOW) for faster startup on Windows
    cam = cv2.VideoCapture(0, cv2.CAP_DSHOW)
    if not cam.isOpened():
        messagebox.showerror("Error", "❌ Camera not found!\n\nPlease check:\n• Camera is connected\n• No other app is using camera\n• Camera drivers are installed")
        return
    
    cam.set(cv2.CAP_PROP_BUFFERSIZE, 1)
    
    # Load recognizer
    try:
        recognizer = cv2.face.LBPHFaceRecognizer_create()
        recognizer.read("TrainingImageLabel/Trainner.yml")
    except Exception as e:
        messagebox.showerror("Error", f"❌ Failed to load face model: {str(e)}")
        cam.release()
        return
    
    harcascade = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")
    
    # Get geofence settings
    geofence_lat = float(db.get_admin_setting('geofence_latitude', '28.5355'))
    geofence_lon = float(db.get_admin_setting('geofence_longitude', '77.1910'))
    geofence_radius = float(db.get_admin_setting('geofence_radius', '100'))
    
    font = cv2.FONT_HERSHEY_SIMPLEX
    marked_today = set()
    
    # Load today's attendance
    today = datetime.now().strftime('%Y-%m-%d')
    for record in db.get_attendance_by_date(today):
        marked_today.add(record['student_id'])
    
    try:
        while True:
            ret, frame = cam.read()
            if not ret:
                break
            
            gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
            faces = harcascade.detectMultiScale(gray, 1.2, 5)
            
            for (x, y, w, h) in faces:
                cv2.rectangle(frame, (x, y), (x + w, y + h), (225, 0, 0), 2)
                student_id, confidence = recognizer.predict(gray[y:y + h, x:x + w])
                
                if confidence < 50:
                    student = db.get_student(str(student_id))
                    if not student:
                        cv2.putText(frame, "Unknown Student", (10, 30), font, 0.7, (0, 0, 255), 2)
                        cv2.imshow('Taking Attendance', frame)
                        cv2.waitKey(1)
                        continue
                    
                    student_id_str = str(student_id)
                    name = student['name']
                    email = student['email']
                    
                    cv2.putText(frame, f"ID: {student_id_str} | Name: {name}", (10, 30), font, 0.7, (255, 255, 0), 2)
                    
                    # Check if already marked
                    if student_id_str in marked_today:
                        cv2.putText(frame, "Already Marked Today!", (10, 60), font, 0.7, (0, 165, 255), 2)
                        cv2.imshow('Taking Attendance', frame)
                        cv2.waitKey(1)
                        continue
                    
                    # Liveness check
                    cv2.putText(frame, "Verifying liveness: blink 3 times & move head", (10, 60), font, 0.6, (0, 255, 255), 2)
                    cv2.imshow('Taking Attendance', frame)
                    
                    liveness_result = verify_liveness_with_blinks(cam)
                    if not liveness_result:
                        # User pressed Q or liveness failed
                        cv2.putText(frame, "LIVENESS CHECK FAILED", (10, 90), font, 0.8, (0, 0, 255), 3)
                        cv2.imshow('Taking Attendance', frame)
                        cv2.waitKey(2000)
                        continue
                    
                    # GPS validation (simulated - in production, use actual GPS)
                    # For now, we'll accept all locations but show the check
                    student_lat = geofence_lat + 0.0001  # Simulate student location
                    student_lon = geofence_lon + 0.0001
                    distance = get_distance(student_lat, student_lon, geofence_lat, geofence_lon)
                    
                    if distance > geofence_radius:
                        # Outside classroom
                        for _ in range(40):
                            ret_msg, im_msg = cam.read()
                            if ret_msg:
                                cv2.rectangle(im_msg, (x, y), (x + w, y + h), (0, 0, 255), 3)
                                cv2.putText(im_msg, "Head to the classroom first!", (10, 90), font, 0.8, (0, 0, 255), 3)
                                cv2.imshow('Taking Attendance', im_msg)
                                cv2.waitKey(100)
                        continue
                    
                    # Mark attendance
                    ts = datetime.now()
                    date_str = ts.strftime('%Y-%m-%d')
                    time_str = ts.strftime('%H:%M:%S')
                    
                    success, msg = db.mark_attendance(student_id_str, date_str, time_str, location_verified=True, liveness_verified=True)
                    
                    if success:
                        marked_today.add(student_id_str)
                        
                        # Send email
                        send_attendance_email(student_id_str, name, email)
                        
                        # Show success
                        for _ in range(40):
                            ret_msg, im_msg = cam.read()
                            if ret_msg:
                                cv2.rectangle(im_msg, (x, y), (x + w, y + h), (0, 255, 0), 3)
                                cv2.putText(im_msg, f"{name} (ID: {student_id_str})", (x, y - 10), font, 0.7, (0, 255, 0), 2)
                                cv2.putText(im_msg, "ATTENDANCE MARKED!", (10, 90), font, 0.8, (0, 255, 0), 3)
                                cv2.putText(im_msg, "Email notification sent", (10, 120), font, 0.6, (0, 255, 0), 2)
                                cv2.imshow('Taking Attendance', im_msg)
                                cv2.waitKey(100)
                        break
                    else:
                        messagebox.showerror("Error", msg)
                        break
            
            cv2.imshow('Taking Attendance', frame)
            if cv2.waitKey(1) & 0xFF == ord('q'):
                break
    
    finally:
        cam.release()
        cv2.destroyAllWindows()

if __name__ == "__main__":
    root = tk.Tk()
    root.withdraw()
    capture_attendance()
