"""
Face recognition and liveness detection utilities.
"""

import cv2
import numpy as np
import os
import math
import time
import mediapipe as mp
from PIL import Image
import database as db

# MediaPipe setup
mp_face_mesh = mp.solutions.face_mesh

# Eye landmarks
LEFT_EYE = [33, 160, 158, 133, 153, 144]
RIGHT_EYE = [263, 387, 385, 362, 380, 373]

def _euclidean(p1, p2):
    """Calculate Euclidean distance between two points."""
    return math.hypot(p1[0] - p2[0], p1[1] - p2[1])

def _eye_aspect_ratio(landmarks, eye_indices, w, h):
    """Compute eye aspect ratio from 6 landmarks."""
    p1 = (landmarks[eye_indices[0]].x * w, landmarks[eye_indices[0]].y * h)
    p2 = (landmarks[eye_indices[1]].x * w, landmarks[eye_indices[1]].y * h)
    p3 = (landmarks[eye_indices[2]].x * w, landmarks[eye_indices[2]].y * h)
    p4 = (landmarks[eye_indices[3]].x * w, landmarks[eye_indices[3]].y * h)
    p5 = (landmarks[eye_indices[4]].x * w, landmarks[eye_indices[4]].y * h)
    p6 = (landmarks[eye_indices[5]].x * w, landmarks[eye_indices[5]].y * h)
    ear = (_euclidean(p2, p6) + _euclidean(p3, p5)) / (2.0 * _euclidean(p1, p4) + 1e-6)
    return ear

def verify_liveness_with_blinks(cam, seconds=15, required_blinks=3, ear_thresh=0.21, consec_frames=3, motion_thresh=0.02, required_motion_frames=10):
    """
    Simplified anti-spoofing using only blink detection and 3D motion detection.
    Returns True if liveness verified, False if user pressed Q or timeout.
    """
    start = time.time()
    blink_count = 0
    eyes_closed_frames = 0
    eyes_open_frames = 0
    prev_nose_tip = None
    motion_frame_count = 0
    instruction = f"Blink {required_blinks} times & move your head | Press Q to exit"

    with mp_face_mesh.FaceMesh(
        static_image_mode=False,
        max_num_faces=1,
        refine_landmarks=False,
        min_detection_confidence=0.5,
        min_tracking_confidence=0.5
    ) as face_mesh:
        while time.time() - start < seconds:
            ret, frame = cam.read()
            if not ret:
                break
            
            # Check for Q key press
            key = cv2.waitKey(1) & 0xFF
            if key == ord('q'):
                cv2.putText(frame, 'CANCELLED - Pressed Q', (10, 120), 
                           cv2.FONT_HERSHEY_SIMPLEX, 1.0, (0, 0, 255), 3)
                cv2.imshow('Taking Attendance', frame)
                cv2.waitKey(1000)
                return False
            
            h, w = frame.shape[:2]
            rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            res = face_mesh.process(rgb)
            
            if res.multi_face_landmarks:
                lms = res.multi_face_landmarks[0].landmark
                
                # 3D motion detection
                nose_tip = (lms[1].x, lms[1].y, lms[1].z)
                if prev_nose_tip is not None:
                    movement = math.sqrt(
                        (nose_tip[0] - prev_nose_tip[0])**2 + 
                        (nose_tip[1] - prev_nose_tip[1])**2 +
                        (nose_tip[2] - prev_nose_tip[2])**2
                    )
                    if movement > motion_thresh:
                        motion_frame_count += 1
                prev_nose_tip = nose_tip
                
                # Blink detection
                left_ear = _eye_aspect_ratio(lms, LEFT_EYE, w, h)
                right_ear = _eye_aspect_ratio(lms, RIGHT_EYE, w, h)
                ear = (left_ear + right_ear) / 2.0

                if ear < ear_thresh:
                    eyes_closed_frames += 1
                    eyes_open_frames = 0
                else:
                    eyes_open_frames += 1
                    if eyes_closed_frames >= consec_frames and eyes_open_frames == 1:
                        blink_count += 1
                        eyes_closed_frames = 0

                # Display feedback
                motion_ok = motion_frame_count >= required_motion_frames
                blink_ok = blink_count >= required_blinks
                
                status = f"Blinks: {blink_count}/{required_blinks} | Motion: {motion_frame_count}/{required_motion_frames}"
                
                # Color coding
                blink_color = (0, 255, 0) if blink_ok else (0, 165, 255)
                motion_color = (0, 255, 0) if motion_ok else (0, 165, 255)
                
                cv2.putText(frame, status, (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 255), 2)
                cv2.putText(frame, f"Blinks: {'✓' if blink_ok else '○'}", (10, 60), cv2.FONT_HERSHEY_SIMPLEX, 0.6, blink_color, 2)
                cv2.putText(frame, f"Motion: {'✓' if motion_ok else '○'}", (10, 90), cv2.FONT_HERSHEY_SIMPLEX, 0.6, motion_color, 2)
                
                # Check if both conditions met
                if blink_ok and motion_ok:
                    cv2.putText(frame, '✓ LIVENESS VERIFIED!', (10, 130), 
                               cv2.FONT_HERSHEY_SIMPLEX, 1.0, (0, 255, 0), 3)
                    cv2.imshow('Taking Attendance', frame)
                    cv2.waitKey(1500)  # Show success message
                    return True
            else:
                cv2.putText(frame, 'No face detected', (10, 60), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 0, 255), 2)
            
            cv2.putText(frame, instruction, (10, h - 20), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 2)
            cv2.imshow('Taking Attendance', frame)
    
    # Timeout reached
    cv2.putText(frame, 'TIMEOUT - Try again', (10, 120), 
               cv2.FONT_HERSHEY_SIMPLEX, 1.0, (0, 0, 255), 3)
    cv2.imshow('Taking Attendance', frame)
    cv2.waitKey(1000)
    return False

def capture_face_images(student_id, name, num_images=100):
    """Capture face images for a student."""
    os.makedirs("TrainingImage", exist_ok=True)
    
    cam = cv2.VideoCapture(0)
    harcascade = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")
    
    count = 0
    while count < num_images:
        ret, frame = cam.read()
        if not ret:
            break
        
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        faces = harcascade.detectMultiScale(gray, 1.3, 5)
        
        for (x, y, w, h) in faces:
            cv2.rectangle(frame, (x, y), (x + w, y + h), (255, 0, 0), 2)
            count += 1
            filename = f"TrainingImage/{name}.{student_id}.{count}.jpg"
            cv2.imwrite(filename, gray[y:y + h, x:x + w])
            
            cv2.putText(frame, f"Images: {count}/{num_images}", (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
        
        cv2.imshow('Capturing Face Images', frame)
        if cv2.waitKey(100) & 0xFF == ord('q'):
            break
    
    cam.release()
    cv2.destroyAllWindows()

def train_face_model():
    """Train LBPH face recognition model."""
    os.makedirs("TrainingImageLabel", exist_ok=True)
    
    recognizer = cv2.face.LBPHFaceRecognizer_create()
    harcascade = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")
    
    faces, ids = _get_images_and_labels("TrainingImage")
    if len(faces) == 0:
        raise Exception("No training images found")
    
    recognizer.train(faces, np.array(ids))
    recognizer.save("TrainingImageLabel/Trainner.yml")

def _get_images_and_labels(path):
    """Load training images and extract labels."""
    faces = []
    ids = []
    
    if not os.path.exists(path):
        return faces, ids
    
    for filename in os.listdir(path):
        filepath = os.path.join(path, filename)
        try:
            img = Image.open(filepath).convert('L')
            img_np = np.array(img, 'uint8')
            
            # Extract student ID from filename
            parts = filename.split('.')
            if len(parts) >= 2:
                student_id = parts[1]
                faces.append(img_np)
                ids.append(int(student_id))
        except:
            continue
    
    return faces, ids

def recognize_face(frame, recognizer, harcascade):
    """Recognize faces in a frame."""
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    faces = harcascade.detectMultiScale(gray, 1.2, 5)
    
    results = []
    for (x, y, w, h) in faces:
        student_id, confidence = recognizer.predict(gray[y:y + h, x:x + w])
        results.append({
            'id': student_id,
            'confidence': confidence,
            'bbox': (x, y, w, h)
        })
    
    return results
