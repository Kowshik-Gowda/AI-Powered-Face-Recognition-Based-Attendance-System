"""
Modern Main Entry Point for Face Recognition Attendance System.
Uses CustomTkinter for modern, beautiful UI.
"""

import customtkinter as ctk
from tkinter import messagebox
import database as db
from admin_app_modern import ModernAdminApp
from student_app_modern import ModernStudentApp
from attendance_service import capture_attendance

# Set appearance mode and color theme
ctk.set_appearance_mode("dark")  # Modes: "dark", "light", "system"
ctk.set_default_color_theme("green")  # Themes: "blue", "green", "dark-blue"

class ModernLoginApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Face Recognition Attendance System")
        self.root.geometry("1000x650")
        
        # Configure grid weight for responsiveness
        self.root.grid_rowconfigure(0, weight=1)
        self.root.grid_columnconfigure(0, weight=1)
        
        self.setup_ui()
    
    def setup_ui(self):
        """Setup modern login UI."""
        # Main container with padding
        main_frame = ctk.CTkFrame(self.root, corner_radius=0, fg_color="transparent")
        main_frame.grid(row=0, column=0, sticky="nsew")
        main_frame.grid_columnconfigure(0, weight=1)
        main_frame.grid_rowconfigure((0, 4), weight=1) # Add spacers at top and bottom
        
        # Content wrapper to center everything
        content_wrapper = ctk.CTkFrame(main_frame, fg_color="transparent")
        content_wrapper.grid(row=1, column=0, sticky="ns")
        content_wrapper.grid_columnconfigure(0, weight=1)
        
        # Header Section
        header_frame = ctk.CTkFrame(content_wrapper, corner_radius=15, fg_color=("gray85", "gray20"))
        header_frame.grid(row=0, column=0, padx=30, pady=(0, 20), sticky="ew")
        
        # Title with icon
        title_label = ctk.CTkLabel(
            header_frame,
            text="🔐 Face Recognition Attendance System",
            font=ctk.CTkFont(size=32, weight="bold"),
            text_color=("#10B981", "#10B981")
        )
        title_label.pack(pady=25)
        
        # Subtitle
        subtitle_label = ctk.CTkLabel(
            header_frame,
            text="Secure • Fast • Intelligent",
            font=ctk.CTkFont(size=14),
            text_color=("gray50", "gray70")
        )
        subtitle_label.pack(pady=(0, 20))
        
        # Login Options Section
        options_frame = ctk.CTkFrame(content_wrapper, corner_radius=15)
        options_frame.grid(row=1, column=0, padx=30, pady=10, sticky="ew")
        options_frame.grid_columnconfigure((0, 1), weight=1)
        
        # Section Title
        section_title = ctk.CTkLabel(
            options_frame,
            text="Select Your Action",
            font=ctk.CTkFont(size=20, weight="bold")
        )
        section_title.grid(row=0, column=0, columnspan=2, pady=(20, 15))
        
        # Admin Login Button
        admin_btn = ctk.CTkButton(
            options_frame,
            text="👨‍💼 Admin Login",
            command=self.admin_login,
            font=ctk.CTkFont(size=16, weight="bold"),
            height=60,
            corner_radius=10,
            fg_color=("#10B981", "#059669"),
            hover_color=("#059669", "#047857")
        )
        admin_btn.grid(row=1, column=0, padx=15, pady=15, sticky="ew")
        
        # Student Login Button
        student_btn = ctk.CTkButton(
            options_frame,
            text="👤 Student Login",
            command=self.student_login,
            font=ctk.CTkFont(size=16, weight="bold"),
            height=60,
            corner_radius=10,
            fg_color=("#3B82F6", "#2563EB"),
            hover_color=("#2563EB", "#1D4ED8")
        )
        student_btn.grid(row=1, column=1, padx=15, pady=15, sticky="ew")
        
        # Take Attendance Button (Full Width)
        attendance_btn = ctk.CTkButton(
            options_frame,
            text="🎥 Take Attendance",
            command=self.quick_attendance,
            font=ctk.CTkFont(size=18, weight="bold"),
            height=70,
            corner_radius=10,
            fg_color=("#8B5CF6", "#7C3AED"),
            hover_color=("#7C3AED", "#6D28D9")
        )
        attendance_btn.grid(row=2, column=0, columnspan=2, padx=15, pady=(5, 20), sticky="ew")
        
        # Theme Toggle Section
        theme_frame = ctk.CTkFrame(content_wrapper, corner_radius=15)
        theme_frame.grid(row=2, column=0, padx=30, pady=10, sticky="ew")
        
        theme_label = ctk.CTkLabel(
            theme_frame,
            text="Appearance",
            font=ctk.CTkFont(size=14, weight="bold")
        )
        theme_label.pack(side="left", padx=20, pady=15)
        
        # Theme switch
        self.theme_switch = ctk.CTkSwitch(
            theme_frame,
            text="Dark Mode",
            command=self.toggle_theme,
            font=ctk.CTkFont(size=12)
        )
        self.theme_switch.pack(side="left", padx=10, pady=15)
        self.theme_switch.select()  # Start with dark mode
    
    def toggle_theme(self):
        """Toggle between dark and light mode."""
        if self.theme_switch.get():
            ctk.set_appearance_mode("dark")
            self.theme_switch.configure(text="Dark Mode")
        else:
            ctk.set_appearance_mode("light")
            self.theme_switch.configure(text="Light Mode")
    
    def show_login(self):
        """Show the login window again (after logout)."""
        self.root.deiconify()
        self.root.lift()
        self.root.focus_force()
    
    def quick_attendance(self):
        """Quick attendance without login - uses face recognition to identify student."""
        try:
            # Create modern info dialog
            dialog = ctk.CTkToplevel(self.root)
            dialog.title("Quick Attendance")
            dialog.geometry("500x480")  # Increased height from 400 to 480
            dialog.transient(self.root)
            
            # Center the dialog
            dialog.update_idletasks()
            x = (dialog.winfo_screenwidth() // 2) - (500 // 2)
            y = (dialog.winfo_screenheight() // 2) - (480 // 2)
            dialog.geometry(f"500x480+{x}+{y}")
            
            # Small delay to ensure window is fully initialized before grab_set
            dialog.after(50, lambda: dialog.grab_set() if dialog.winfo_exists() else None)
            
            # Content
            content_frame = ctk.CTkFrame(dialog)
            content_frame.pack(fill="both", expand=True, padx=20, pady=20)
            
            title = ctk.CTkLabel(
                content_frame,
                text="📸 Face Recognition Attendance",
                font=ctk.CTkFont(size=20, weight="bold")
            )
            title.pack(pady=(10, 20))
            
            instructions = [
                "• Position your face in front of camera",
                "• Ensure good lighting",
                "• Blink 3 times when prompted",
                "• Move your head slightly",
                "• Stay within classroom area"
            ]
            
            for instruction in instructions:
                label = ctk.CTkLabel(
                    content_frame,
                    text=instruction,
                    font=ctk.CTkFont(size=13),
                    anchor="w"
                )
                label.pack(pady=5, padx=20, anchor="w")
            
            info_label = ctk.CTkLabel(
                content_frame,
                text="Your attendance will be marked automatically!",
                font=ctk.CTkFont(size=12, weight="bold"),
                text_color=("#10B981", "#10B981")
            )
            info_label.pack(pady=20)
            
            def start_capture():
                dialog.destroy()
                # self.root.withdraw()  <-- Removed to keep background visible
                capture_attendance()
                # self.root.deiconify() <-- Removed as it's already visible
                self.root.lift()
            
            # Buttons - Use side=bottom to pin to bottom
            btn_frame = ctk.CTkFrame(content_frame, fg_color="transparent")
            btn_frame.pack(side="bottom", pady=20, fill="x")
            
            # Center buttons in the frame
            inner_btn_frame = ctk.CTkFrame(btn_frame, fg_color="transparent")
            inner_btn_frame.pack()
            
            start_btn = ctk.CTkButton(
                inner_btn_frame,
                text="Start Capture",
                command=start_capture,
                font=ctk.CTkFont(size=14, weight="bold"),
                width=150,
                height=40,
                fg_color=("#8B5CF6", "#7C3AED"),
                hover_color=("#7C3AED", "#6D28D9")
            )
            start_btn.pack(side="left", padx=10)
            
            cancel_btn = ctk.CTkButton(
                inner_btn_frame,
                text="Cancel",
                command=dialog.destroy,
                font=ctk.CTkFont(size=14, weight="bold"),
                width=150,
                height=40,
                fg_color="gray",
                hover_color="darkgray"
            )
            cancel_btn.pack(side="left", padx=10)
        
        # Bind Enter key
        # login_window.bind('<Return>', lambda e: verify_student()) # This line seems out of place here, removing it as it belongs to login methods
        
        except Exception as e:
            # self.root.deiconify() # Removed
            messagebox.showerror("Error", f"❌ Attendance capture failed:\n{str(e)}")

    def admin_login(self):
        """Show modern admin login dialog."""
        login_window = ctk.CTkToplevel(self.root)
        login_window.title("Admin Login")
        login_window.geometry("400x350")
        login_window.transient(self.root)
        
        # Center the dialog
        login_window.update_idletasks()
        x = (login_window.winfo_screenwidth() // 2) - (400 // 2)
        y = (login_window.winfo_screenheight() // 2) - (350 // 2)
        login_window.geometry(f"400x350+{x}+{y}")
        
        # Small delay to ensure window is fully initialized before grab_set
        login_window.after(50, lambda: login_window.grab_set() if login_window.winfo_exists() else None)
        
        # Content
        main_frame = ctk.CTkFrame(login_window)
        main_frame.pack(fill="both", expand=True, padx=20, pady=20)
        
        ctk.CTkLabel(
            main_frame,
            text="👨‍💼 Admin Login",
            font=ctk.CTkFont(size=24, weight="bold"),
            text_color=("#10B981", "#10B981")
        ).pack(pady=(10, 30))
        
        # Username
        ctk.CTkLabel(main_frame, text="Username", anchor="w").pack(fill="x", padx=20, pady=(0, 5))
        username_entry = ctk.CTkEntry(main_frame, height=40, placeholder_text="Enter username")
        username_entry.pack(fill="x", padx=20, pady=(0, 15))
        
        # Password
        ctk.CTkLabel(main_frame, text="Password", anchor="w").pack(fill="x", padx=20, pady=(0, 5))
        password_entry = ctk.CTkEntry(main_frame, height=40, placeholder_text="Enter password", show="*")
        password_entry.pack(fill="x", padx=20, pady=(0, 20))
        
        def verify_admin():
            username = username_entry.get()
            password = password_entry.get()
            
            # Get admin credentials from DB
            admin_user = db.get_admin_setting('admin_username', 'admin')
            admin_pass = db.get_admin_setting('admin_password', 'admin123')
            
            if username == admin_user and password == admin_pass:
                self.show_success_popup("Login Successful!")
                login_window.destroy()
                
                # Delay transition so background stays visible during popup
                def open_dashboard():
                    self.root.withdraw()
                    admin_root = ctk.CTkToplevel(self.root)
                    app = ModernAdminApp(admin_root, self.show_login)
                    
                    def on_admin_close():
                        admin_root.destroy()
                        self.show_login()
                    
                    admin_root.protocol("WM_DELETE_WINDOW", on_admin_close)
                
                self.root.after(1500, open_dashboard)
                
            else:
                self.show_error_popup("❌ Invalid credentials\nPlease check your username and password")
        
        # Buttons - Fixed width and better spacing
        btn_frame = ctk.CTkFrame(main_frame, fg_color="transparent")
        btn_frame.pack(fill="x", padx=20, pady=10)
        
        # Center the buttons
        inner_btn_frame = ctk.CTkFrame(btn_frame, fg_color="transparent")
        inner_btn_frame.pack()
        
        login_btn = ctk.CTkButton(
            inner_btn_frame,
            text="Login",
            command=verify_admin,
            font=ctk.CTkFont(size=14, weight="bold"),
            height=40,
            width=120,  # Fixed width
            fg_color=("#10B981", "#059669"),
            hover_color=("#059669", "#047857")
        )
        login_btn.pack(side="left", padx=10)
        
        cancel_btn = ctk.CTkButton(
            inner_btn_frame,
            text="Cancel",
            command=login_window.destroy,
            font=ctk.CTkFont(size=14, weight="bold"),
            height=40,
            width=120,  # Fixed width
            fg_color="gray",
            hover_color="darkgray"
        )
        cancel_btn.pack(side="left", padx=10)
        
        # Bind Enter key
        login_window.bind('<Return>', lambda e: verify_admin())
        login_window.bind('<Escape>', lambda e: login_window.destroy())
    
    def show_success_popup(self, message):
        """Show a modern auto-closing success popup."""
        popup = ctk.CTkToplevel(self.root)
        popup.title("")
        popup.geometry("300x100")
        popup.overrideredirect(True)  # Remove window decorations
        
        # Center the popup
        popup.update_idletasks()
        x = (popup.winfo_screenwidth() // 2) - (300 // 2)
        y = (popup.winfo_screenheight() // 2) - (100 // 2)
        popup.geometry(f"300x100+{x}+{y}")
        
        # Content
        frame = ctk.CTkFrame(popup, fg_color=("#10B981", "#059669"), corner_radius=10)
        frame.pack(fill="both", expand=True)
        
        ctk.CTkLabel(
            frame,
            text="✅ Success",
            font=ctk.CTkFont(size=16, weight="bold"),
            text_color="white"
        ).pack(pady=(20, 5))
        
        ctk.CTkLabel(
            frame,
            text=message,
            font=ctk.CTkFont(size=13),
            text_color="white"
        ).pack(pady=(0, 20))
        
        # Auto close after 1.5 seconds
        popup.after(1500, popup.destroy)
        popup.lift()
        return popup

    def show_error_popup(self, message):
        """Show a modern auto-closing error popup."""
        popup = ctk.CTkToplevel(self.root)
        popup.title("")
        popup.geometry("350x120")
        popup.overrideredirect(True)  # Remove window decorations
        
        # Center the popup
        popup.update_idletasks()
        x = (popup.winfo_screenwidth() // 2) - (350 // 2)
        y = (popup.winfo_screenheight() // 2) - (120 // 2)
        popup.geometry(f"350x120+{x}+{y}")
        
        # Content
        frame = ctk.CTkFrame(popup, fg_color=("#EF4444", "#DC2626"), corner_radius=10)
        frame.pack(fill="both", expand=True)
        
        ctk.CTkLabel(
            frame,
            text="❌ Error",
            font=ctk.CTkFont(size=16, weight="bold"),
            text_color="white"
        ).pack(pady=(20, 5))
        
        ctk.CTkLabel(
            frame,
            text=message,
            font=ctk.CTkFont(size=13),
            text_color="white",
            wraplength=300
        ).pack(pady=(0, 20))
        
        # Auto close after 2 seconds
        popup.after(2000, popup.destroy)
        popup.lift()
        return popup
    
    def student_login(self):
        """Show modern student login dialog."""
        login_window = ctk.CTkToplevel(self.root)
        login_window.title("Student Login")
        login_window.geometry("400x350")
        login_window.transient(self.root)
        
        # Center the dialog
        login_window.update_idletasks()
        x = (login_window.winfo_screenwidth() // 2) - (400 // 2)
        y = (login_window.winfo_screenheight() // 2) - (350 // 2)
        login_window.geometry(f"400x350+{x}+{y}")
        
        # Small delay to ensure window is fully initialized before grab_set
        login_window.after(50, lambda: login_window.grab_set() if login_window.winfo_exists() else None)
        
        # Content
        main_frame = ctk.CTkFrame(login_window)
        main_frame.pack(fill="both", expand=True, padx=20, pady=20)
        
        ctk.CTkLabel(
            main_frame,
            text="👤 Student Login",
            font=ctk.CTkFont(size=24, weight="bold"),
            text_color=("#3B82F6", "#2563EB")
        ).pack(pady=(10, 30))
        
        # Student ID
        ctk.CTkLabel(main_frame, text="Student ID", anchor="w").pack(fill="x", padx=20, pady=(0, 5))
        id_entry = ctk.CTkEntry(main_frame, height=40, placeholder_text="Enter Student ID")
        id_entry.pack(fill="x", padx=20, pady=(0, 15))
        
        # Email
        ctk.CTkLabel(main_frame, text="Email", anchor="w").pack(fill="x", padx=20, pady=(0, 5))
        email_entry = ctk.CTkEntry(main_frame, height=40, placeholder_text="Enter registered email")
        email_entry.pack(fill="x", padx=20, pady=(0, 20))
        
        def verify_student():
            student_id = id_entry.get().strip()
            email = email_entry.get().strip()
            
            student = db.get_student(student_id)
            
            if not student:
                self.show_error_popup("❌ Student ID not found")
                return
            
            if student['email'] != email:
                self.show_error_popup("❌ Email does not match\nPlease check your email address")
                return
            
            self.show_success_popup(f"Welcome {student['name']}!")
            login_window.destroy()
            
            # Delay transition so background stays visible during popup
            def open_dashboard():
                self.root.withdraw()
                student_root = ctk.CTkToplevel(self.root)
                app = ModernStudentApp(student_root, student_id, self.show_login)
                
                def on_student_close():
                    student_root.destroy()
                    self.show_login()
                
                student_root.protocol("WM_DELETE_WINDOW", on_student_close)
            
            self.root.after(1500, open_dashboard)
        
        # Buttons - Fixed width and better spacing
        btn_frame = ctk.CTkFrame(main_frame, fg_color="transparent")
        btn_frame.pack(fill="x", padx=20, pady=10)
        
        # Center the buttons
        inner_btn_frame = ctk.CTkFrame(btn_frame, fg_color="transparent")
        inner_btn_frame.pack()
        
        login_btn = ctk.CTkButton(
            inner_btn_frame,
            text="Login",
            command=verify_student,
            font=ctk.CTkFont(size=14, weight="bold"),
            height=40,
            width=120,  # Fixed width
            fg_color=("#3B82F6", "#2563EB"),
            hover_color=("#2563EB", "#1D4ED8")
        )
        login_btn.pack(side="left", padx=10)
        
        cancel_btn = ctk.CTkButton(
            inner_btn_frame,
            text="Cancel",
            command=login_window.destroy,
            font=ctk.CTkFont(size=14, weight="bold"),
            height=40,
            width=120,  # Fixed width
            fg_color="gray",
            hover_color="darkgray"
        )
        cancel_btn.pack(side="left", padx=10)
        
        # Bind Enter key
        login_window.bind('<Return>', lambda e: verify_student())
        login_window.bind('<Escape>', lambda e: login_window.destroy())

def main():
    """Main entry point."""
    root = ctk.CTk()
    app = ModernLoginApp(root)
    root.mainloop()

if __name__ == "__main__":
    main()
