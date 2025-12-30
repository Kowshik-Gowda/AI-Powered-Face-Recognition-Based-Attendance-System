"""
Modern Student Module for Face Recognition Attendance System - Phase 1.
Uses CustomTkinter for beautiful, modern UI.
Includes: Dashboard, Navigation, and core structure.
"""

import customtkinter as ctk
from tkinter import ttk, messagebox
import database as db
from datetime import datetime

class ModernStudentApp:
    def __init__(self, root, student_id, logout_callback=None):
        self.root = root
        self.student_id = student_id
        self.logout_callback = logout_callback
        self.student = db.get_student(student_id)
        
        self.root.title(f"Student Portal - {self.student['name']}")
        self.root.geometry("1200x750")
        
        # Configure grid
        self.root.grid_rowconfigure(0, weight=1)
        self.root.grid_columnconfigure(0, weight=1)
        
        self.setup_ui()
    
    def setup_ui(self):
        """Setup modern student UI."""
        # Main container
        main_container = ctk.CTkFrame(self.root, corner_radius=0)
        main_container.grid(row=0, column=0, sticky="nsew")
        main_container.grid_rowconfigure(1, weight=1)
        main_container.grid_columnconfigure(1, weight=1)
        
        # Header
        header = ctk.CTkFrame(main_container, height=90, corner_radius=0, fg_color=("#3B82F6", "#2563EB"))
        header.grid(row=0, column=0, columnspan=2, sticky="ew")
        
        # Student name
        name_label = ctk.CTkLabel(
            header,
            text=f"👤 {self.student['name']}",
            font=ctk.CTkFont(size=26, weight="bold"),
            text_color="white"
        )
        name_label.pack(pady=(15, 5))
        
        # Student details
        details_label = ctk.CTkLabel(
            header,
            text=f"ID: {self.student['id']} | {self.student['branch']} - Semester {self.student['semester']}",
            font=ctk.CTkFont(size=13),
            text_color="white"
        )
        details_label.pack(pady=(0, 15))
        
        # Sidebar
        sidebar = ctk.CTkFrame(main_container, width=220, corner_radius=0)
        sidebar.grid(row=1, column=0, sticky="nsew", padx=0, pady=0)
        sidebar.grid_propagate(False)
        
        # Sidebar title
        sidebar_title = ctk.CTkLabel(
            sidebar,
            text="Menu",
            font=ctk.CTkFont(size=16, weight="bold")
        )
        sidebar_title.pack(pady=20, padx=20)
        
        # Navigation buttons
        nav_buttons = [
            ("📊 Dashboard", self.show_dashboard, "#3B82F6"),
            ("📋 Attendance History", self.show_history, "#10B981"),
            ("👤 Profile", self.show_profile, "#8B5CF6"),
            ("🎥 Take Attendance", self.take_attendance, "#F59E0B"),
            ("🚪 Logout", self.logout, "#EF4444")
        ]
        
        self.nav_buttons = []
        for text, command, color in nav_buttons:
            btn = ctk.CTkButton(
                sidebar,
                text=text,
                command=command,
                font=ctk.CTkFont(size=12, weight="bold"),
                height=42,
                corner_radius=8,
                fg_color="transparent",
                text_color=("gray10", "gray90"),
                hover_color=("gray70", "gray30"),
                anchor="w"
            )
            btn.pack(fill="x", padx=15, pady=5)
            self.nav_buttons.append((btn, color))
        
        # Content area
        self.content = ctk.CTkFrame(main_container, corner_radius=0)
        self.content.grid(row=1, column=1, sticky="nsew", padx=20, pady=20)
        self.content.grid_rowconfigure(0, weight=1)
        self.content.grid_columnconfigure(0, weight=1)
        
        # Show dashboard by default
        self.show_dashboard()
    
    def highlight_nav_button(self, index):
        """Highlight the active navigation button."""
        for i, (btn, color) in enumerate(self.nav_buttons):
            if i == index:
                btn.configure(fg_color=color, text_color="white")
            else:
                btn.configure(fg_color="transparent", text_color=("gray10", "gray90"))
    
    def clear_content(self):
        """Clear content area."""
        for widget in self.content.winfo_children():
            widget.destroy()

    def show_custom_dialog(self, title, message, type="info", callback=None):
        """Show a modern custom dialog (Info/Error/Confirmation)."""
        dialog = ctk.CTkToplevel(self.root)
        dialog.title(title)
        dialog.geometry("400x200")
        dialog.transient(self.root)
        dialog.grab_set()
        
        # Center
        dialog.update_idletasks()
        x = (dialog.winfo_screenwidth() // 2) - (400 // 2)
        y = (dialog.winfo_screenheight() // 2) - (200 // 2)
        dialog.geometry(f"400x200+{x}+{y}")
        
        # Colors based on type
        if type == "error":
            color = ("#EF4444", "#DC2626")
            icon = "❌"
        elif type == "success":
            color = ("#10B981", "#059669")
            icon = "✅"
        else: # info
            color = ("#3B82F6", "#2563EB")
            icon = "ℹ️"
            
        # Header
        header = ctk.CTkFrame(dialog, fg_color=color, height=50, corner_radius=0)
        header.pack(fill="x")
        
        ctk.CTkLabel(
            header,
            text=f"{icon} {title}",
            font=ctk.CTkFont(size=16, weight="bold"),
            text_color="white"
        ).pack(pady=10)
        
        # Message
        msg_frame = ctk.CTkFrame(dialog, fg_color="transparent")
        msg_frame.pack(fill="both", expand=True, padx=20, pady=20)
        
        ctk.CTkLabel(
            msg_frame,
            text=message,
            font=ctk.CTkFont(size=14),
            wraplength=350
        ).pack(expand=True)
        
        # Buttons
        btn_frame = ctk.CTkFrame(dialog, fg_color="transparent")
        btn_frame.pack(fill="x", padx=20, pady=20)
        
        ctk.CTkButton(
            btn_frame,
            text="OK",
            command=lambda: [dialog.destroy(), callback() if callback else None],
            fg_color=color,
            width=100
        ).pack(expand=True)
    
    def show_dashboard(self):
        """Show modern student dashboard."""
        self.clear_content()
        self.highlight_nav_button(0)
        
        # Create main scrollable frame
        scroll_frame = ctk.CTkScrollableFrame(self.content)
        scroll_frame.pack(fill="both", expand=True, padx=10, pady=10)
        
        # Title
        title = ctk.CTkLabel(
            scroll_frame,
            text="Dashboard",
            font=ctk.CTkFont(size=24, weight="bold")
        )
        title.pack(pady=(10, 20), anchor="w")
        
        # Get statistics
        try:
            history = db.get_student_attendance_history(self.student_id)
            present = len([h for h in history if h['status'] == 'PRESENT'])
            percentage = db.get_attendance_percentage(self.student_id)
            
            today = datetime.now().strftime('%Y-%m-%d')
            today_records = [h for h in history if h['date'] == today]
            today_status = "✓ Present" if today_records else "✗ Absent"
            today_color = "#10B981" if today_records else "#EF4444"
        except Exception as e:
            print(f"Error getting stats: {e}")
            history = []
            present = 0
            percentage = 0.0
            today_status = "✗ Absent"
            today_color = "#EF4444"
        
        # Stats cards container
        stats_container = ctk.CTkFrame(scroll_frame, fg_color="transparent")
        stats_container.pack(fill="x", pady=10)
        
        # Stats data
        stats = [
            ("Today's Status", today_status, today_color, "📅"),
            ("Total Present", str(present), "#3B82F6", "✓"),
            ("Attendance %", f"{percentage:.1f}%", "#8B5CF6", "📊")
        ]
        
        # Create stats cards side by side
        for i, (label, value, color, icon) in enumerate(stats):
            card = ctk.CTkFrame(stats_container, corner_radius=15, fg_color=("gray85", "gray20"))
            card.pack(side="left", fill="both", expand=True, padx=10, pady=10)
            
            # Icon
            icon_label = ctk.CTkLabel(
                card,
                text=icon,
                font=ctk.CTkFont(size=36),
                text_color=color
            )
            icon_label.pack(pady=(20, 5))
            
            # Value
            value_label = ctk.CTkLabel(
                card,
                text=value,
                font=ctk.CTkFont(size=32, weight="bold"),
                text_color=color
            )
            value_label.pack(pady=5)
            
            # Label
            label_widget = ctk.CTkLabel(
                card,
                text=label,
                font=ctk.CTkFont(size=13),
                text_color=("gray50", "gray70")
            )
            label_widget.pack(pady=(5, 20))
        
        # Recent Attendance Section
        recent_frame = ctk.CTkFrame(scroll_frame, corner_radius=15)
        recent_frame.pack(fill="x", pady=20)
        
        recent_title = ctk.CTkLabel(
            recent_frame,
            text="📋 Recent Attendance",
            font=ctk.CTkFont(size=18, weight="bold")
        )
        recent_title.pack(pady=15, padx=20, anchor="w")
        
        # Recent attendance list
        if history:
            for record in history[:5]:  # Show last 5
                try:
                    record_item = ctk.CTkFrame(recent_frame, fg_color=("gray90", "gray25"), corner_radius=8)
                    record_item.pack(fill="x", padx=20, pady=5)
                    
                    status_icon = "✓" if record['status'] == 'PRESENT' else "✗"
                    status_color = "#10B981" if record['status'] == 'PRESENT' else "#EF4444"
                    
                    record_text = f"{status_icon} {record['date']} - {record['time']}"
                    record_label = ctk.CTkLabel(
                        record_item,
                        text=record_text,
                        font=ctk.CTkFont(size=12),
                        text_color=status_color,
                        anchor="w"
                    )
                    record_label.pack(pady=10, padx=15, anchor="w")
                except Exception as e:
                    print(f"Error displaying record: {e}")
        else:
            no_records = ctk.CTkLabel(
                recent_frame,
                text="No attendance records yet.",
                font=ctk.CTkFont(size=12),
                text_color=("gray50", "gray60")
            )
            no_records.pack(pady=20)
        
        # Quick Actions
        actions_frame = ctk.CTkFrame(scroll_frame, corner_radius=15)
        actions_frame.pack(fill="x", pady=20)
        
        actions_title = ctk.CTkLabel(
            actions_frame,
            text="⚡ Quick Actions",
            font=ctk.CTkFont(size=18, weight="bold")
        )
        actions_title.pack(pady=15, padx=20, anchor="w")
        
        actions_container = ctk.CTkFrame(actions_frame, fg_color="transparent")
        actions_container.pack(fill="x", padx=20, pady=(0, 20))
        
        # Quick action buttons
        take_att_btn = ctk.CTkButton(
            actions_container,
            text="🎥 Take Attendance",
            command=self.take_attendance,
            font=ctk.CTkFont(size=13, weight="bold"),
            height=45,
            corner_radius=10,
            fg_color="#F59E0B",
            hover_color="#D97706"
        )
        take_att_btn.pack(side="left", fill="x", expand=True, padx=5)
        
        view_history_btn = ctk.CTkButton(
            actions_container,
            text="📋 View Full History",
            command=self.show_history,
            font=ctk.CTkFont(size=13, weight="bold"),
            height=45,
            corner_radius=10,
            fg_color="#10B981",
            hover_color="#059669"
        )
        view_history_btn.pack(side="left", fill="x", expand=True, padx=5)
    
    def show_history(self):
        """Show full attendance history."""
        self.clear_content()
        self.highlight_nav_button(1)
        
        # Create main frame
        main_frame = ctk.CTkFrame(self.content, fg_color="transparent")
        main_frame.pack(fill="both", expand=True, padx=10, pady=10)
        
        # Header
        header_frame = ctk.CTkFrame(main_frame, fg_color="transparent")
        header_frame.pack(fill="x", pady=(0, 10))
        
        title = ctk.CTkLabel(
            header_frame,
            text="Attendance History",
            font=ctk.CTkFont(size=24, weight="bold")
        )
        title.pack(side="left", anchor="w")
        
        # Table Frame
        table_frame = ctk.CTkFrame(main_frame, corner_radius=10)
        table_frame.pack(fill="both", expand=True)
        
        # Style Treeview
        style = ttk.Style()
        style.theme_use("clam")
        
        # Configure Treeview colors based on theme
        bg_color = "#2D2D2D" if ctk.get_appearance_mode() == "Dark" else "white"
        fg_color = "white" if ctk.get_appearance_mode() == "Dark" else "black"
        header_bg = "#1E1E1E" if ctk.get_appearance_mode() == "Dark" else "#E0E0E0"
        
        style.configure(
            "Treeview",
            background=bg_color,
            foreground=fg_color,
            rowheight=35,
            fieldbackground=bg_color,
            font=("Segoe UI", 11)
        )
        style.configure(
            "Treeview.Heading",
            background=header_bg,
            foreground=fg_color,
            font=("Segoe UI", 12, "bold"),
            relief="flat"
        )
        style.map("Treeview", background=[("selected", "#3B82F6")])
        
        # Create Treeview
        columns = ('Date', 'Time', 'Status')
        tree = ttk.Treeview(table_frame, columns=columns, show='headings', selectmode="browse")
        
        # Configure columns
        widths = {'Date': 200, 'Time': 200, 'Status': 200}
        for col in columns:
            tree.heading(col, text=col)
            tree.column(col, width=widths.get(col, 150), anchor="w")
        
        # Scrollbars
        vsb = ttk.Scrollbar(table_frame, orient="vertical", command=tree.yview)
        hsb = ttk.Scrollbar(table_frame, orient="horizontal", command=tree.xview)
        tree.configure(yscrollcommand=vsb.set, xscrollcommand=hsb.set)
        
        # Grid layout for table
        tree.grid(row=0, column=0, sticky="nsew", padx=2, pady=2)
        vsb.grid(row=0, column=1, sticky="ns")
        hsb.grid(row=1, column=0, sticky="ew")
        
        table_frame.grid_rowconfigure(0, weight=1)
        table_frame.grid_columnconfigure(0, weight=1)
        
        # Load Data
        history = db.get_student_attendance_history(self.student_id)
        for h in history:
            status = "✓ Present" if h['status'] == 'PRESENT' else "✗ Absent"
            tree.insert('', 'end', values=(h['date'], h['time'], status))

    def show_profile(self):
        """Show student profile."""
        self.clear_content()
        self.highlight_nav_button(2)
        
        # Create main scrollable frame
        scroll_frame = ctk.CTkScrollableFrame(self.content)
        scroll_frame.pack(fill="both", expand=True, padx=10, pady=10)
        
        # Title
        title = ctk.CTkLabel(
            scroll_frame,
            text="My Profile",
            font=ctk.CTkFont(size=24, weight="bold")
        )
        title.pack(pady=(10, 20), anchor="w")
        
        # Profile Card
        profile_card = ctk.CTkFrame(scroll_frame, corner_radius=15)
        profile_card.pack(fill="x", padx=10, pady=10)
        
        # Profile Header
        header = ctk.CTkFrame(profile_card, height=100, corner_radius=15, fg_color="#3B82F6")
        header.pack(fill="x")
        
        ctk.CTkLabel(
            header,
            text=f"👤 {self.student['name']}",
            font=ctk.CTkFont(size=24, weight="bold"),
            text_color="white"
        ).pack(pady=(25, 5))
        
        ctk.CTkLabel(
            header,
            text=f"Student ID: {self.student['id']}",
            font=ctk.CTkFont(size=14),
            text_color="white"
        ).pack(pady=(0, 20))
        
        # Details
        details_frame = ctk.CTkFrame(profile_card, fg_color="transparent")
        details_frame.pack(fill="x", padx=20, pady=20)
        
        info = [
            ("Branch", self.student['branch']),
            ("Semester", str(self.student['semester']))
        ]
        
        for label, value in info:
            row = ctk.CTkFrame(details_frame, fg_color="transparent")
            row.pack(fill="x", pady=10)
            
            ctk.CTkLabel(
                row,
                text=label,
                font=ctk.CTkFont(size=14, weight="bold"),
                width=100,
                anchor="w"
            ).pack(side="left")
            
            ctk.CTkLabel(
                row,
                text=value,
                font=ctk.CTkFont(size=14),
                text_color=("gray20", "gray80")
            ).pack(side="left", padx=20)
            
        # Email Update Section
        email_frame = ctk.CTkFrame(profile_card, fg_color=("gray90", "gray25"), corner_radius=10)
        email_frame.pack(fill="x", padx=20, pady=(0, 20))
        
        ctk.CTkLabel(
            email_frame,
            text="Contact Information",
            font=ctk.CTkFont(size=16, weight="bold")
        ).pack(pady=15, padx=20, anchor="w")
        
        row = ctk.CTkFrame(email_frame, fg_color="transparent")
        row.pack(fill="x", padx=20, pady=(0, 20))
        
        ctk.CTkLabel(
            row,
            text="Email",
            font=ctk.CTkFont(size=14, weight="bold"),
            width=100,
            anchor="w"
        ).pack(side="left")
        
        email_entry = ctk.CTkEntry(row, width=250)
        email_entry.insert(0, self.student['email'])
        email_entry.pack(side="left", padx=20)
        
        def update_email():
            new_email = email_entry.get().strip()
            if not new_email or '@' not in new_email or '.' not in new_email.split('@')[-1]:
                self.show_custom_dialog("Error", "❌ Please enter a valid email address", "error")
                return
            
            success, msg = db.update_student_email(self.student_id, new_email)
            if success:
                self.show_custom_dialog("Success", "✅ Email Updated Successfully!\n\nYour email address has been changed.", "success")
                self.student = db.get_student(self.student_id)
            else:
                self.show_custom_dialog("Error", f"❌ Update Failed: {msg}", "error")
        
        ctk.CTkButton(
            row,
            text="Update",
            command=update_email,
            width=100,
            corner_radius=10,
            fg_color="#10B981",
            hover_color="#059669"
        ).pack(side="left")
    
    def take_attendance(self):
        """Start attendance capture with modern dialog."""
        # Create modern info dialog
        dialog = ctk.CTkToplevel(self.root)
        dialog.title("Take Attendance")
        dialog.geometry("500x480")
        dialog.transient(self.root)
        dialog.grab_set()
        
        # Center the dialog
        dialog.update_idletasks()
        x = (dialog.winfo_screenwidth() // 2) - (500 // 2)
        y = (dialog.winfo_screenheight() // 2) - (480 // 2)
        dialog.geometry(f"500x480+{x}+{y}")
        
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
            # self.root.destroy() <-- Removed to keep dashboard visible
            
            # Start capture
            try:
                from attendance_service import capture_attendance
                capture_attendance()
            except Exception as e:
                self.show_custom_dialog("Error", f"❌ Failed to start attendance capture: {str(e)}", "error")
            
            # App stays open, no need to restart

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
    
    def logout(self):
        """Logout and return to login screen."""
        self.root.destroy()
        if self.logout_callback:
            self.logout_callback()

# For backward compatibility, create alias
StudentApp = ModernStudentApp
