#!/usr/bin/env python3
"""
Quick script to check email settings in database
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

try:
    import database as db
    print("✅ Database imported successfully")
    
    # Check email settings
    settings = {
        'smtp_server': db.get_admin_setting('email_smtp_server', 'smtp.gmail.com'),
        'smtp_port': db.get_admin_setting('email_smtp_port', '587'),
        'sender_email': db.get_admin_setting('email_sender', ''),
        'sender_password': db.get_admin_setting('email_password', '')
    }
    
    print("\n📧 Current Email Settings:")
    print("=" * 40)
    for key, value in settings.items():
        if 'password' in key:
            display_value = 'SET' if value else 'NOT SET'
        else:
            display_value = value or 'NOT SET'
        print(f"{key:20}: {display_value}")
    
    print("=" * 40)
    
    if settings['sender_email'] and settings['sender_password']:
        print("✅ Email is CONFIGURED and ready to send!")
    else:
        print("❌ Email is NOT CONFIGURED")
        print("\nTo configure:")
        print("1. Run: python main_new.py")
        print("2. Login as admin (admin/admin123)")
        print("3. Go to Settings → Email Configuration")
        print("4. Fill all email fields")
        print("5. Click '💾 Submit Email Settings'")
    
except Exception as e:
    print(f"❌ Error: {str(e)}")
    print("Make sure database.py exists and is accessible")

input("\nPress Enter to exit...")
