#!/usr/bin/env python3
"""
Demo to show the Email Configuration interface
"""

import tkinter as tk
from tkinter import ttk, messagebox
import database as db

PRIMARY_BG = '#0F172A'
SECONDARY_BG = '#1E293B'
ACCENT_COLOR = '#10B981'
DANGER_COLOR = '#EF4444'
TEXT_COLOR = '#F1F5F9'
INPUT_BG = '#334155'

def show_email_config_demo():
    """Show email configuration demo."""
    root = tk.Tk()
    root.title("Email Configuration Demo")
    root.geometry("700x500")
    root.configure(bg=PRIMARY_BG)
    
    tk.Label(root, text="📧 Email Configuration Demo", font=('Segoe UI', 18, 'bold'), bg=PRIMARY_BG, fg=ACCENT_COLOR).pack(pady=20)
    
    # Create notebook for tabbed settings
    notebook = ttk.Notebook(root)
    notebook.pack(fill='both', expand=True, padx=20, pady=20)
    
    # Email Configuration Tab
    email_frame = tk.Frame(notebook, bg=PRIMARY_BG)
    notebook.add(email_frame, text="📧 Email Configuration")
    
    tk.Label(email_frame, text="Email Settings", font=('Segoe UI', 16, 'bold'), bg=PRIMARY_BG, fg=ACCENT_COLOR).pack(pady=20)
    
    email_info = tk.Frame(email_frame, bg=SECONDARY_BG)
    email_info.pack(fill='x', padx=20, pady=10)
    
    tk.Label(email_info, text="Configure email settings for attendance notifications", bg=SECONDARY_BG, fg=TEXT_COLOR, font=('Segoe UI', 10)).pack(pady=10)
    tk.Label(email_info, text="For Gmail: Use App Password (not regular password)", bg=SECONDARY_BG, fg='#FCD34D', font=('Segoe UI', 10, 'italic')).pack()
    
    email_fields = [
        ("SMTP Server:", "email_smtp_server", "smtp.gmail.com"),
        ("SMTP Port:", "email_smtp_port", "587"),
        ("Sender Email:", "email_sender", ""),
        ("Sender Password:", "email_password", "")
    ]
    
    email_entries = {}
    for label, key, default in email_fields:
        tk.Label(email_frame, text=label, bg=PRIMARY_BG, fg=TEXT_COLOR, font=('Segoe UI', 11)).pack(anchor='w', padx=20, pady=(20, 5))
        entry = tk.Entry(email_frame, font=('Segoe UI', 11), bg=INPUT_BG, fg=TEXT_COLOR, width=50, show='*' if 'password' in key.lower() else '')
        entry.insert(0, default)
        entry.pack(padx=20, pady=(0, 15))
        email_entries[key] = entry
    
    # Test Email Button
    def test_email():
        try:
            import smtplib
            from email.mime.text import MIMEText
            
            config = {
                'smtp_server': email_entries['email_smtp_server'].get(),
                'smtp_port': int(email_entries['email_smtp_port'].get()),
                'sender_email': email_entries['email_sender'].get(),
                'sender_password': email_entries['email_password'].get()
            }
            
            if not all(config.values()):
                messagebox.showerror("Error", "Please fill all email fields")
                return
            
            # Test connection
            with smtplib.SMTP(config['smtp_server'], config['smtp_port']) as server:
                server.starttls()
                server.login(config['sender_email'], config['sender_password'])
            
            messagebox.showinfo("Success", "Email configuration is valid!")
            
        except Exception as e:
            messagebox.showerror("Error", f"Email test failed: {str(e)}")
    
    tk.Button(email_frame, text="📧 Test Email", command=test_email, font=('Segoe UI', 11, 'bold'), bg='#3B82F6', fg='white', relief='flat', padx=20, pady=8).pack(pady=10)
    
    # Save button
    def save_settings():
        messagebox.showinfo("Success", "Email settings saved successfully!")
    
    save_frame = tk.Frame(email_frame, bg=PRIMARY_BG)
    save_frame.pack(fill='x', padx=20, pady=20)
    
    tk.Button(save_frame, text="💾 Save Email Settings", command=save_settings, 
              font=('Segoe UI', 14, 'bold'), bg=ACCENT_COLOR, fg='white', 
              relief='flat', padx=30, pady=12, cursor='hand2').pack()
    
    # Instructions
    instructions = tk.Frame(root, bg=SECONDARY_BG)
    instructions.pack(fill='x', padx=20, pady=10)
    
    tk.Label(instructions, text="Instructions:", font=('Segoe UI', 12, 'bold'), bg=SECONDARY_BG, fg=ACCENT_COLOR).pack(anchor='w', padx=10, pady=5)
    
    instructions_text = [
        "1. Fill in your SMTP server details",
        "2. For Gmail, use smtp.gmail.com and port 587",
        "3. Use an App Password for Gmail (not your regular password)",
        "4. Click 'Test Email' to verify configuration",
        "5. Click 'Save Email Settings' to save"
    ]
    
    for instruction in instructions_text:
        tk.Label(instructions, text=f"   {instruction}", bg=SECONDARY_BG, fg=TEXT_COLOR, font=('Segoe UI', 10)).pack(anchor='w', padx=10, pady=2)
    
    root.mainloop()

if __name__ == "__main__":
    show_email_config_demo()
