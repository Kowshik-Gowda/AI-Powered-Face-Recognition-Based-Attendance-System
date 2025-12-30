#!/usr/bin/env python3
"""
Demo to show that login buttons exist and are functional
"""

import tkinter as tk
from tkinter import messagebox

def show_admin_login():
    """Show admin login dialog with buttons."""
    login_window = tk.Toplevel()
    login_window.title("Admin Login")
    login_window.geometry("400x250")
    login_window.configure(bg='#0F172A')
    login_window.resizable(False, False)
    
    tk.Label(
        login_window,
        text="Admin Login",
        font=('Segoe UI', 18, 'bold'),
        bg='#0F172A',
        fg='#10B981'
    ).pack(pady=20)
    
    form = tk.Frame(login_window, bg='#0F172A')
    form.pack(fill='both', expand=True, padx=30)
    
    tk.Label(form, text="Username:", bg='#0F172A', fg='#F1F5F9', font=('Segoe UI', 11)).pack(anchor='w', pady=(0, 5))
    username_entry = tk.Entry(form, font=('Segoe UI', 11), bg='#334155', fg='#F1F5F9', width=30)
    username_entry.pack(pady=(0, 15))
    
    tk.Label(form, text="Password:", bg='#0F172A', fg='#F1F5F9', font=('Segoe UI', 11)).pack(anchor='w', pady=(0, 5))
    password_entry = tk.Entry(form, font=('Segoe UI', 11), bg='#334155', fg='#F1F5F9', width=30, show='*')
    password_entry.pack(pady=(0, 20))
    
    def verify_admin():
        username = username_entry.get().strip()
        password = password_entry.get().strip()
        
        if username == "admin" and password == "admin123":
            messagebox.showinfo("Success", "Login successful! Admin module would open here.")
            login_window.destroy()
        else:
            messagebox.showerror("Error", "Invalid credentials")
    
    button_frame = tk.Frame(form, bg='#0F172A')
    button_frame.pack(fill='x', pady=20)
    
    # Login button - THIS IS THE SUBMIT BUTTON
    login_btn = tk.Button(
        button_frame,
        text="Login",  # <-- THIS IS THE SUBMIT BUTTON
        command=verify_admin,
        font=('Segoe UI', 12, 'bold'),
        bg='#10B981',
        fg='white',
        relief='flat',
        padx=30,
        pady=10,
        cursor='hand2',
        activebackground='#059669'
    )
    login_btn.pack(side='left', padx=5, fill='both', expand=True)
    
    # Cancel button
    cancel_btn = tk.Button(
        button_frame,
        text="Cancel",
        command=login_window.destroy,
        font=('Segoe UI', 12, 'bold'),
        bg='#EF4444',
        fg='white',
        relief='flat',
        padx=30,
        pady=10,
        cursor='hand2',
        activebackground='#DC2626'
    )
    cancel_btn.pack(side='left', padx=5, fill='both', expand=True)
    
    # Bind Enter key to login
    login_window.bind('<Return>', lambda event: verify_admin())
    login_window.bind('<Escape>', lambda event: login_window.destroy())
    
    # Focus on username entry
    username_entry.focus()

def main():
    """Main demo function."""
    root = tk.Tk()
    root.title("Login Buttons Demo")
    root.geometry("600x400")
    root.configure(bg='#0F172A')
    
    tk.Label(
        root,
        text="FACE RECOGNITION ATTENDANCE SYSTEM",
        font=('Segoe UI', 20, 'bold'),
        bg='#0F172A',
        fg='#10B981'
    ).pack(pady=30)
    
    tk.Label(
        root,
        text="LOGIN BUTTONS DEMO",
        font=('Segoe UI', 16, 'bold'),
        bg='#0F172A',
        fg='#3B82F6'
    ).pack(pady=10)
    
    tk.Label(
        root,
        text="Both Admin and Student login dialogs have SUBMIT buttons",
        font=('Segoe UI', 12),
        bg='#0F172A',
        fg='#F1F5F9'
    ).pack(pady=10)
    
    tk.Label(
        root,
        text="Click below to see the Admin Login dialog with buttons:",
        font=('Segoe UI', 11),
        bg='#0F172A',
        fg='#F1F5F9'
    ).pack(pady=20)
    
    tk.Button(
        root,
        text="Show Admin Login (with Submit Button)",
        command=show_admin_login,
        font=('Segoe UI', 12, 'bold'),
        bg='#10B981',
        fg='white',
        relief='flat',
        padx=20,
        pady=10,
        cursor='hand2'
    ).pack(pady=20)
    
    tk.Label(
        root,
        text="Default credentials: admin / admin123",
        font=('Segoe UI', 10),
        bg='#0F172A',
        fg='#64748B'
    ).pack(pady=10)
    
    root.mainloop()

if __name__ == "__main__":
    main()
