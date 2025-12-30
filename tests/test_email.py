#!/usr/bin/env python3
"""
Email configuration diagnostic and testing tool
"""

import tkinter as tk
from tkinter import messagebox, ttk
import sys
import os

# Add current directory to path for imports
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

try:
    import database as db
    print("Database imported successfully")
except Exception as e:
    print(f"Error importing database: {e}")
    db = None

import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from datetime import datetime
import sqlite3

class EmailTester:
    def __init__(self, root):
        self.root = root
        self.root.title("Email Configuration Tester")
        self.root.geometry("700x600")
        self.root.configure(bg='#0F172A')
        
        # Title
        tk.Label(root, text="📧 Email Configuration Tester", 
                font=('Segoe UI', 18, 'bold'), bg='#0F172A', fg='#10B981').pack(pady=20)
        
        # Configuration display
        config_frame = tk.Frame(root, bg='#1E293B')
        config_frame.pack(fill='x', padx=20, pady=10)
        
        tk.Label(config_frame, text="Current Email Configuration", 
                font=('Segoe UI', 14, 'bold'), bg='#1E293B', fg='white').pack(pady=10)
        
        self.config_text = tk.Text(config_frame, height=8, bg='#334155', fg='white', 
                                  font=('Courier', 10), wrap=tk.WORD)
        self.config_text.pack(padx=10, pady=10, fill='x')
        
        # Test section
        test_frame = tk.Frame(root, bg='#1E293B')
        test_frame.pack(fill='x', padx=20, pady=10)
        
        tk.Label(test_frame, text="Send Test Email", 
                font=('Segoe UI', 14, 'bold'), bg='#1E293B', fg='white').pack(pady=10)
        
        # Test email input
        input_frame = tk.Frame(test_frame, bg='#1E293B')
        input_frame.pack(pady=10)
        
        tk.Label(input_frame, text="Test Email Address:", 
                bg='#1E293B', fg='white', font=('Segoe UI', 11)).pack(side='left', padx=5)
        
        self.test_email_entry = tk.Entry(input_frame, font=('Segoe UI', 11), 
                                        bg='#334155', fg='white', width=30)
        self.test_email_entry.pack(side='left', padx=5)
        self.test_email_entry.insert(0, "test@example.com")
        
        # Buttons
        button_frame = tk.Frame(test_frame, bg='#1E293B')
        button_frame.pack(pady=10)
        
        tk.Button(button_frame, text="🔄 Check Configuration", 
                 command=self.check_config, font=('Segoe UI', 12, 'bold'),
                 bg='#3B82F6', fg='white', relief='flat', padx=20, pady=10).pack(side='left', padx=5)
        
        tk.Button(button_frame, text="📧 Send Test Email", 
                 command=self.send_test_email, font=('Segoe UI', 12, 'bold'),
                 bg='#10B981', fg='white', relief='flat', padx=20, pady=10).pack(side='left', padx=5)
        
        # Log display
        log_frame = tk.Frame(root, bg='#1E293B')
        log_frame.pack(fill='both', expand=True, padx=20, pady=10)
        
        tk.Label(log_frame, text="Email Logs", 
                font=('Segoe UI', 14, 'bold'), bg='#1E293B', fg='white').pack(pady=10)
        
        # Log treeview
        self.log_tree = ttk.Treeview(log_frame, columns=('Time', 'Student', 'Type', 'Email', 'Status'), 
                                    height=8, show='headings')
        
        for col, width in [('Time', 150), ('Student', 80), ('Type', 120), ('Email', 200), ('Status', 80)]:
            self.log_tree.column(col, width=width)
            self.log_tree.heading(col, text=col)
        
        self.log_tree.pack(padx=10, pady=10, fill='both', expand=True)
        
        # Refresh button
        tk.Button(log_frame, text="🔄 Refresh Logs", 
                 command=self.refresh_logs, font=('Segoe UI', 10),
                 bg='#6B7280', fg='white', relief='flat', padx=15, pady=5).pack(pady=5)
        
        # Initial load
        self.check_config()
        self.refresh_logs()
    
    def check_config(self):
        """Check and display email configuration."""
        if db is None:
            self.config_text.delete(1.0, tk.END)
            self.config_text.insert(1.0, "❌ Database not available!\n\nPlease ensure database.py is in the same directory.")
            return
        
        try:
            config = {
                'smtp_server': db.get_admin_setting('email_smtp_server', 'smtp.gmail.com'),
                'smtp_port': db.get_admin_setting('email_smtp_port', '587'),
                'sender_email': db.get_admin_setting('email_sender', ''),
                'sender_password': db.get_admin_setting('email_password', '')
            }
            
            self.config_text.delete(1.0, tk.END)
            
            status = "✅ CONFIGURED" if config['sender_email'] and config['sender_password'] else "❌ NOT CONFIGURED"
            
            config_info = f"""SMTP Server: {config['smtp_server']}
SMTP Port: {config['smtp_port']}
Sender Email: {config['sender_email'] or 'NOT SET'}
Sender Password: {'SET' if config['sender_password'] else 'NOT SET'}
Status: {status}

"""
            
            if config['sender_email'] and config['sender_password']:
                config_info += "Email is ready to send!\n\n"
                config_info += "Common settings:\n"
                config_info += "• Gmail: smtp.gmail.com:587 (use App Password)\n"
                config_info += "• Outlook: smtp-mail.outlook.com:587\n"
            else:
                config_info += "Please configure email in Admin Settings:\n"
                config_info += "1. Login as admin\n"
                config_info += "2. Go to Settings → Email Configuration\n"
                config_info += "3. Fill SMTP settings and save\n"
            
            self.config_text.insert(1.0, config_info)
            
        except Exception as e:
            self.config_text.delete(1.0, tk.END)
            self.config_text.insert(1.0, f"❌ Error reading configuration: {str(e)}")
    
    def send_test_email(self):
        """Send a test email."""
        test_email = self.test_email_entry.get().strip()
        
        if not test_email or '@' not in test_email:
            messagebox.showerror("Error", "❌ Please enter a valid email address")
            return
        
        try:
            config = {
                'smtp_server': db.get_admin_setting('email_smtp_server', 'smtp.gmail.com'),
                'smtp_port': int(db.get_admin_setting('email_smtp_port', '587')),
                'sender_email': db.get_admin_setting('email_sender', ''),
                'sender_password': db.get_admin_setting('email_password', '')
            }
            
            if not config['sender_email'] or not config['sender_password']:
                messagebox.showerror("Error", "❌ Email not configured!\n\nPlease configure email settings in Admin Dashboard first.")
                return
            
            # Create test email
            subject = "📧 Test Email - Face Recognition System"
            body = f"""
            <html>
                <body style="font-family: Arial, sans-serif; background-color: #f5f5f5; padding: 20px;">
                    <div style="max-width: 600px; margin: 0 auto; background-color: white; padding: 20px; border-radius: 8px;">
                        <h2 style="color: #10B981;">✅ Email Configuration Test</h2>
                        <p>This is a test email from the <strong>Face Recognition Attendance System</strong>.</p>
                        <p><strong>Test Details:</strong></p>
                        <ul>
                            <li>Time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}</li>
                            <li>SMTP Server: {config['smtp_server']}</li>
                            <li>Port: {config['smtp_port']}</li>
                            <li>From: {config['sender_email']}</li>
                            <li>To: {test_email}</li>
                        </ul>
                        <p style="color: #10B981; font-weight: bold;">✅ Email sending is working correctly!</p>
                        <hr style="border: none; border-top: 1px solid #ddd; margin: 20px 0;">
                        <p style="color: #666; font-size: 12px;">This is an automated test message. Please do not reply.</p>
                    </div>
                </body>
            </html>
            """
            
            msg = MIMEMultipart('alternative')
            msg['Subject'] = subject
            msg['From'] = config['sender_email']
            msg['To'] = test_email
            msg.attach(MIMEText(body, 'html'))
            
            # Send email
            with smtplib.SMTP(config['smtp_server'], config['smtp_port']) as server:
                server.starttls()
                server.login(config['sender_email'], config['sender_password'])
                server.send_message(msg)
            
            # Log the test email
            db.log_email('TEST', 'test_email', test_email, 'SENT')
            
            messagebox.showinfo("Success", f"✅ Test email sent successfully!\n\nCheck your inbox at {test_email}")
            self.refresh_logs()
            
        except smtplib.SMTPAuthenticationError as e:
            messagebox.showerror("Authentication Error", 
                               f"❌ Authentication failed!\n\nCommon causes:\n"
                               f"• Wrong email/password\n"
                               f"• Using regular Gmail password (need App Password)\n"
                               f"• 2-Step Verification not enabled\n\n"
                               f"For Gmail: Generate an App Password\n"
                               f"Go to: https://myaccount.google.com/apppasswords")
        except smtplib.SMTPConnectError as e:
            messagebox.showerror("Connection Error", 
                               f"❌ Connection failed!\n\nCommon causes:\n"
                               f"• Wrong SMTP server or port\n"
                               f"• Network/firewall issues\n"
                               f"• Server not reachable\n\n"
                               f"Check your SMTP settings.")
        except Exception as e:
            messagebox.showerror("Error", f"❌ Failed to send email: {str(e)}")
    
    def refresh_logs(self):
        """Refresh email logs."""
        # Clear existing items
        for item in self.log_tree.get_children():
            self.log_tree.delete(item)
        
        if db is None:
            self.log_tree.insert('', 'end', values=(
                'N/A', 'N/A', 'N/A', 'Database not available', '❌ ERROR'
            ))
            return
        
        # Get logs from database
        try:
            conn = sqlite3.connect(db.DB_PATH)
            cursor = conn.cursor()
            cursor.execute('''
                SELECT timestamp, student_id, email_type, recipient_email, status
                FROM email_logs 
                ORDER BY timestamp DESC 
                LIMIT 20
            ''')
            results = cursor.fetchall()
            conn.close()
            
            if not results:
                self.log_tree.insert('', 'end', values=(
                    'No logs found', 'N/A', 'N/A', 'N/A', 'ℹ️ INFO'
                ))
                return
            
            for row in results:
                self.log_tree.insert('', 'end', values=(
                    row[0], row[1], row[2], row[3], 
                    '✅ SENT' if row[4] == 'SENT' else '❌ FAILED'
                ))
                
        except Exception as e:
            self.log_tree.insert('', 'end', values=(
                'N/A', 'N/A', 'N/A', f'Error: {str(e)}', '❌ ERROR'
            ))

def main():
    root = tk.Tk()
    app = EmailTester(root)
    root.mainloop()

if __name__ == "__main__":
    main()
