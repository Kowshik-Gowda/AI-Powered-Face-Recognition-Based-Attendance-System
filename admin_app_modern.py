"""
Modern Admin Module for Face Recognition Attendance System - Phase 1.
Uses CustomTkinter for beautiful, modern UI.
Includes: Dashboard, Navigation, and core structure.
"""

import customtkinter as ctk
from tkinter import ttk, messagebox
import database as db
from face_utils import capture_face_images, train_face_model
from datetime import datetime, timedelta
import csv
import os

class ModernAdminApp:
    def __init__(self, root, logout_callback=None):
        self.root = root
        self.logout_callback = logout_callback
        self.root.title("Admin Dashboard")
        self.root.geometry("1400x850")
        
        # Configure grid
        self.root.grid_rowconfigure(0, weight=1)
        self.root.grid_columnconfigure(0, weight=1)
        
        self.setup_ui()
    
    def setup_ui(self):
        """Setup modern admin UI."""
        # Main container
        main_container = ctk.CTkFrame(self.root, corner_radius=0)
        main_container.grid(row=0, column=0, sticky="nsew")
        main_container.grid_rowconfigure(1, weight=1)
        main_container.grid_columnconfigure(1, weight=1)
        
        # Header
        header = ctk.CTkFrame(main_container, height=70, corner_radius=0, fg_color=("#10B981", "#059669"))
        header.grid(row=0, column=0, columnspan=2, sticky="ew")
        
        header_label = ctk.CTkLabel(
            header,
            text="👨‍💼 Admin Dashboard",
            font=ctk.CTkFont(size=28, weight="bold"),
            text_color="white"
        )
        header_label.pack(pady=20)
        
        # Sidebar
        sidebar = ctk.CTkFrame(main_container, width=250, corner_radius=0)
        sidebar.grid(row=1, column=0, sticky="nsew", padx=0, pady=0)
        sidebar.grid_propagate(False)
        
        # Sidebar title
        sidebar_title = ctk.CTkLabel(
            sidebar,
            text="Navigation",
            font=ctk.CTkFont(size=16, weight="bold")
        )
        sidebar_title.pack(pady=20, padx=20)
        
        # Navigation buttons
        nav_buttons = [
            ("📊 Dashboard", self.show_dashboard, "#10B981"),
            ("➕ Register Student", self.show_registration, "#3B82F6"),
            ("👥 Manage Students", self.show_student_list, "#8B5CF6"),
            ("📋 Attendance", self.show_attendance, "#F59E0B"),
            ("📈 Reports", self.show_reports, "#EC4899"),
            ("⚙️ Settings", self.show_settings, "#6B7280"),
            ("🚪 Logout", self.logout, "#EF4444")
        ]
        
        self.nav_buttons = []
        for text, command, color in nav_buttons:
            btn = ctk.CTkButton(
                sidebar,
                text=text,
                command=command,
                font=ctk.CTkFont(size=13, weight="bold"),
                height=45,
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
        dialog.geometry("400x300")
        dialog.transient(self.root)
        
        # Center
        dialog.update_idletasks()
        x = (dialog.winfo_screenwidth() // 2) - (400 // 2)
        y = (dialog.winfo_screenheight() // 2) - (300 // 2)
        dialog.geometry(f"400x300+{x}+{y}")
        
        # Ensure dialog is visible on top
        dialog.lift()
        dialog.focus_force()
        
        # Small delay to ensure window is fully initialized before grab_set
        dialog.after(50, lambda: dialog.grab_set() if dialog.winfo_exists() else None)
        
        # Colors based on type
        if type == "error":
            color = ("#EF4444", "#DC2626")
            icon = "❌"
        elif type == "success":
            color = ("#10B981", "#059669")
            icon = "✅"
        elif type == "confirm":
            color = ("#F59E0B", "#D97706")
            icon = "❓"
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
        
        if type == "confirm":
            ctk.CTkButton(
                btn_frame,
                text="Yes",
                command=lambda: [dialog.destroy(), callback() if callback else None],
                fg_color=color,
                width=100
            ).pack(side="left", padx=10, expand=True)
            
            ctk.CTkButton(
                btn_frame,
                text="No",
                command=dialog.destroy,
                fg_color="gray",
                width=100
            ).pack(side="left", padx=10, expand=True)
        else:
            ctk.CTkButton(
                btn_frame,
                text="OK",
                command=lambda: [dialog.destroy(), callback() if callback else None],
                fg_color=color,
                width=100
            ).pack(expand=True)
    
    def show_dashboard(self):
        """Show modern dashboard."""
        self.clear_content()
        self.highlight_nav_button(0)
        
        # Create main scrollable frame
        scroll_frame = ctk.CTkScrollableFrame(self.content)
        scroll_frame.pack(fill="both", expand=True, padx=10, pady=10)
        
        # Title
        title = ctk.CTkLabel(
            scroll_frame,
            text="Dashboard Overview",
            font=ctk.CTkFont(size=24, weight="bold")
        )
        title.pack(pady=(10, 20), anchor="w")
        
        # Get statistics
        try:
            all_students = db.get_all_students()
            today = datetime.now().strftime('%Y-%m-%d')
            today_att = db.get_attendance_by_date(today)
            present_count = len(today_att)
            absent_count = len(all_students) - present_count
        except Exception as e:
            print(f"Error getting stats: {e}")
            all_students = []
            today_att = []
            present_count = 0
            absent_count = 0
        
        # Stats cards container
        stats_container = ctk.CTkFrame(scroll_frame, fg_color="transparent")
        stats_container.pack(fill="x", pady=10)
        
        # Stats data
        stats = [
            ("Total Students", str(len(all_students)), "#3B82F6", "👥"),
            ("Present Today", str(present_count), "#10B981", "✓"),
            ("Absent Today", str(absent_count), "#EF4444", "✗")
        ]
        
        # Create stats cards side by side
        for i, (label, value, color, icon) in enumerate(stats):
            card = ctk.CTkFrame(stats_container, corner_radius=15, fg_color=("gray85", "gray20"))
            card.pack(side="left", fill="both", expand=True, padx=10, pady=10)
            
            # Icon
            icon_label = ctk.CTkLabel(
                card,
                text=icon,
                font=ctk.CTkFont(size=40),
                text_color=color
            )
            icon_label.pack(pady=(20, 5))
            
            # Value
            value_label = ctk.CTkLabel(
                card,
                text=value,
                font=ctk.CTkFont(size=36, weight="bold"),
                text_color=color
            )
            value_label.pack(pady=5)
            
            # Label
            label_widget = ctk.CTkLabel(
                card,
                text=label,
                font=ctk.CTkFont(size=14),
                text_color=("gray50", "gray70")
            )
            label_widget.pack(pady=(5, 20))
        
        # Recent Activity Section
        activity_frame = ctk.CTkFrame(scroll_frame, corner_radius=15)
        activity_frame.pack(fill="x", pady=20)
        
        activity_title = ctk.CTkLabel(
            activity_frame,
            text="📋 Recent Activity",
            font=ctk.CTkFont(size=18, weight="bold")
        )
        activity_title.pack(pady=15, padx=20, anchor="w")
        
        # Activity list
        if today_att:
            for att in today_att[:5]:  # Show last 5
                try:
                    student = db.get_student(att['student_id'])
                    if student:
                        activity_item = ctk.CTkFrame(activity_frame, fg_color=("gray90", "gray25"), corner_radius=8)
                        activity_item.pack(fill="x", padx=20, pady=5)
                        
                        info_text = f"✓ {student['name']} ({student['id']}) - {att['time']}"
                        info_label = ctk.CTkLabel(
                            activity_item,
                            text=info_text,
                            font=ctk.CTkFont(size=12),
                            anchor="w"
                        )
                        info_label.pack(pady=10, padx=15, anchor="w")
                except Exception as e:
                    print(f"Error displaying activity: {e}")
        else:
            no_activity = ctk.CTkLabel(
                activity_frame,
                text="No attendance records for today yet.",
                font=ctk.CTkFont(size=12),
                text_color=("gray50", "gray60")
            )
            no_activity.pack(pady=20)
        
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
        
        quick_actions = [
            ("➕ Register New Student", self.show_registration, "#10B981"),
            ("📊 View Reports", self.show_reports, "#3B82F6"),
            ("⚙️ System Settings", self.show_settings, "#8B5CF6")
        ]
        
        for text, command, color in quick_actions:
            btn = ctk.CTkButton(
                actions_container,
                text=text,
                command=command,
                font=ctk.CTkFont(size=13, weight="bold"),
                height=45,
                corner_radius=10,
                fg_color=color,
                hover_color=color
            )
            btn.pack(side="left", fill="x", expand=True, padx=5)
    
    def show_registration(self):
        """Show registration screen."""
        self.clear_content()
        self.highlight_nav_button(1)
        
        # Create main scrollable frame
        scroll_frame = ctk.CTkScrollableFrame(self.content)
        scroll_frame.pack(fill="both", expand=True, padx=10, pady=10)
        
        # Title
        title = ctk.CTkLabel(
            scroll_frame,
            text="Register New Student",
            font=ctk.CTkFont(size=24, weight="bold")
        )
        title.pack(pady=(10, 20), anchor="w")
        
        # Form Container
        form_frame = ctk.CTkFrame(scroll_frame, corner_radius=15)
        form_frame.pack(fill="x", padx=10, pady=10)
        
        # Form Fields
        entries = {}
        fields = [
            ("Student ID", "id", "Enter student ID (e.g., CS001)"),
            ("Full Name", "name", "Enter full name"),
            ("Branch", "branch", "Enter branch (e.g., CSE)"),
            ("Email", "email", "Enter email address")
        ]
        
        for i, (label_text, key, placeholder) in enumerate(fields):
            # Create two columns layout
            row_frame = ctk.CTkFrame(form_frame, fg_color="transparent")
            row_frame.pack(fill="x", padx=20, pady=(10 if i == 0 else 0, 10))
            
            label = ctk.CTkLabel(
                row_frame,
                text=label_text,
                font=ctk.CTkFont(size=14, weight="bold"),
                width=100,
                anchor="w"
            )
            label.pack(side="left", padx=(0, 20))
            
            entry = ctk.CTkEntry(
                row_frame,
                placeholder_text=placeholder,
                width=300,
                height=40,
                font=ctk.CTkFont(size=13)
            )
            entry.pack(side="left", fill="x", expand=True)
            entries[key] = entry
        
        # Semester Selection
        row_frame = ctk.CTkFrame(form_frame, fg_color="transparent")
        row_frame.pack(fill="x", padx=20, pady=(0, 20))
        
        label = ctk.CTkLabel(
            row_frame,
            text="Semester",
            font=ctk.CTkFont(size=14, weight="bold"),
            width=100,
            anchor="w"
        )
        label.pack(side="left", padx=(0, 20))
        
        sem_var = ctk.StringVar(value="1")
        sem_combo = ctk.CTkComboBox(
            row_frame,
            values=[str(i) for i in range(1, 9)],
            variable=sem_var,
            width=300,
            height=40,
            font=ctk.CTkFont(size=13)
        )
        sem_combo.pack(side="left", fill="x", expand=True)
        
        # Submit Button
        def register():
            if not all([entries[k].get().strip() for k in ['id', 'name', 'branch', 'email']]):
                self.show_custom_dialog("Error", "❌ Please fill all fields", "error")
                return
            
            # Validate email format
            email = entries['email'].get().strip()
            if '@' not in email or '.' not in email.split('@')[-1]:
                self.show_custom_dialog("Error", "❌ Please enter a valid email address", "error")
                return
            
            try:
                success, msg = db.add_student(
                    entries['id'].get().strip(),
                    entries['name'].get().strip(),
                    entries['branch'].get().strip(),
                    int(sem_var.get()),
                    email
                )
                
                if not success:
                    self.show_custom_dialog("Error", f"❌ Registration Failed: {msg}", "error")
                    return
                
                self.show_custom_dialog(
                    "Info", 
                    "✅ Student data saved!\n\nClick OK to capture face images.\nPress 'q' to finish capture.", 
                    "info"
                )
                
                # Capture and Train
                try:
                    capture_face_images(entries['id'].get(), entries['name'].get())
                    
                    # Show training progress
                    progress_dialog = ctk.CTkToplevel(self.root)
                    progress_dialog.title("Processing")
                    progress_dialog.geometry("300x150")
                    progress_dialog.transient(self.root)
                    progress_dialog.grab_set()
                    
                    # Center dialog
                    progress_dialog.update_idletasks()
                    x = (progress_dialog.winfo_screenwidth() // 2) - (300 // 2)
                    y = (progress_dialog.winfo_screenheight() // 2) - (150 // 2)
                    progress_dialog.geometry(f"300x150+{x}+{y}")
                    
                    ctk.CTkLabel(progress_dialog, text="🤖 Training Model...", font=ctk.CTkFont(size=16, weight="bold")).pack(pady=20)
                    progress_bar = ctk.CTkProgressBar(progress_dialog)
                    progress_bar.pack(pady=10, padx=20)
                    progress_bar.start()
                    
                    self.root.update()
                    train_face_model()
                    
                    progress_dialog.destroy()
                    self.show_custom_dialog("Success", "✅ Student Registered Successfully!\n\nThe student can now login and take attendance.", "success")
                    
                    # Clear form
                    for e in entries.values():
                        e.delete(0, 'end')
                    sem_combo.set("1")
                    
                except Exception as e:
                    self.show_custom_dialog("Error", f"❌ Capture/Training Error: {str(e)}", "error")
                    
            except Exception as e:
                self.show_custom_dialog("Error", f"❌ Database Error: {str(e)}", "error")
        
        btn_frame = ctk.CTkFrame(form_frame, fg_color="transparent")
        btn_frame.pack(fill="x", padx=20, pady=20)
        
        submit_btn = ctk.CTkButton(
            btn_frame,
            text="📸 Submit & Capture Face",
            command=register,
            font=ctk.CTkFont(size=15, weight="bold"),
            height=50,
            fg_color="#10B981",
            hover_color="#059669"
        )
        submit_btn.pack(fill="x")

    def show_student_list(self):
        """Show student list."""
        self.clear_content()
        self.highlight_nav_button(2)
        
        # Create main frame
        main_frame = ctk.CTkFrame(self.content, fg_color="transparent")
        main_frame.pack(fill="both", expand=True, padx=10, pady=10)
        
        # Header with Title and Actions
        header_frame = ctk.CTkFrame(main_frame, fg_color="transparent")
        header_frame.pack(fill="x", pady=(0, 10))
        
        title = ctk.CTkLabel(
            header_frame,
            text="Manage Students",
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
        columns = ('ID', 'Name', 'Branch', 'Semester', 'Email')
        tree = ttk.Treeview(table_frame, columns=columns, show='headings', selectmode="browse")
        
        # Configure columns
        widths = {'ID': 100, 'Name': 200, 'Branch': 100, 'Semester': 80, 'Email': 250}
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
        def load_data():
            for item in tree.get_children():
                tree.delete(item)
            for s in db.get_all_students():
                tree.insert('', 'end', values=(s['id'], s['name'], s['branch'], s['semester'], s['email']))
        
        load_data()
        
        # Actions Frame
        actions_frame = ctk.CTkFrame(main_frame, height=60, corner_radius=10)
        actions_frame.pack(fill="x", pady=10)
        
        def delete_selected():
            sel = tree.selection()
            if not sel:
                self.show_custom_dialog("Warning", "Please select a student to delete", "error")
                return
            
            student_id = tree.item(sel[0])['values'][0]
            student_name = tree.item(sel[0])['values'][1]
            
            def confirm_delete():
                if db.delete_student(student_id):
                    self.show_custom_dialog("Success", "✅ Student deleted successfully", "success")
                    load_data()
                else:
                    self.show_custom_dialog("Error", "❌ Failed to delete student", "error")
            
            self.show_custom_dialog(
                "Confirm Delete",
                f"Are you sure you want to delete student?\n\nID: {student_id}\nName: {student_name}",
                "confirm",
                callback=confirm_delete
            )
        
        delete_btn = ctk.CTkButton(
            actions_frame,
            text="🗑️ Delete Selected Student",
            command=delete_selected,
            font=ctk.CTkFont(size=14, weight="bold"),
            fg_color="#EF4444",
            hover_color="#DC2626",
            height=40
        )
        delete_btn.pack(side="right", padx=20, pady=10)
        
        refresh_btn = ctk.CTkButton(
            actions_frame,
            text="🔄 Refresh List",
            command=load_data,
            font=ctk.CTkFont(size=14, weight="bold"),
            fg_color="#3B82F6",
            hover_color="#2563EB",
            height=40
        )
        refresh_btn.pack(side="right", padx=0, pady=10)
    
    def show_attendance(self):
        """Show attendance records."""
        self.clear_content()
        self.highlight_nav_button(3)
        
        # Create main frame
        main_frame = ctk.CTkFrame(self.content, fg_color="transparent")
        main_frame.pack(fill="both", expand=True, padx=10, pady=10)
        
        # Header
        header_frame = ctk.CTkFrame(main_frame, fg_color="transparent")
        header_frame.pack(fill="x", pady=(0, 10))
        
        title = ctk.CTkLabel(
            header_frame,
            text="Attendance Records",
            font=ctk.CTkFont(size=24, weight="bold")
        )
        title.pack(side="left", anchor="w")
        
        # Date Filter
        filter_frame = ctk.CTkFrame(main_frame, height=60, corner_radius=10)
        filter_frame.pack(fill="x", pady=(0, 10))
        
        ctk.CTkLabel(filter_frame, text="Select Date:", font=ctk.CTkFont(size=14)).pack(side="left", padx=20, pady=15)
        
        date_entry = ctk.CTkEntry(filter_frame, width=150)
        date_entry.insert(0, datetime.now().strftime('%Y-%m-%d'))
        date_entry.pack(side="left", padx=10, pady=15)
        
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
        columns = ('ID', 'Name', 'Time', 'Status')
        tree = ttk.Treeview(table_frame, columns=columns, show='headings', selectmode="browse")
        
        # Configure columns
        widths = {'ID': 100, 'Name': 200, 'Time': 150, 'Status': 150}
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
        
        def load_data():
            for item in tree.get_children():
                tree.delete(item)
            
            date = date_entry.get()
            records = db.get_attendance_by_date(date)
            
            for r in records:
                tree.insert('', 'end', values=(r['student_id'], r['name'], r['time'], r['status']))
            
            if not records:
                self.show_custom_dialog("Info", f"No records found for {date}", "info")
        
        load_btn = ctk.CTkButton(
            filter_frame,
            text="🔍 Load Records",
            command=load_data,
            font=ctk.CTkFont(size=14, weight="bold"),
            fg_color="#3B82F6",
            hover_color="#2563EB",
            width=150
        )
        load_btn.pack(side="left", padx=20, pady=15)
        
        # Load initial data
        load_data()

    def show_reports(self):
        """Show reports screen."""
        self.clear_content()
        self.highlight_nav_button(4)
        
        # Create main scrollable frame
        scroll_frame = ctk.CTkScrollableFrame(self.content)
        scroll_frame.pack(fill="both", expand=True, padx=10, pady=10)
        
        # Title
        title = ctk.CTkLabel(
            scroll_frame,
            text="Generate Reports",
            font=ctk.CTkFont(size=24, weight="bold")
        )
        title.pack(pady=(10, 30), anchor="w")
        
        # Reports Container
        reports_frame = ctk.CTkFrame(scroll_frame, corner_radius=15)
        reports_frame.pack(fill="x", padx=10, pady=10)
        
        # Daily Report
        daily_frame = ctk.CTkFrame(reports_frame, fg_color="transparent")
        daily_frame.pack(fill="x", padx=20, pady=20)
        
        ctk.CTkLabel(
            daily_frame,
            text="📅 Daily Attendance Report",
            font=ctk.CTkFont(size=18, weight="bold")
        ).pack(anchor="w", pady=(0, 5))
        
        ctk.CTkLabel(
            daily_frame,
            text="Export today's attendance records to CSV format.",
            font=ctk.CTkFont(size=12),
            text_color=("gray50", "gray70")
        ).pack(anchor="w", pady=(0, 15))
        
        def generate_daily():
            try:
                date = datetime.now().strftime('%Y-%m-%d')
                os.makedirs("reports", exist_ok=True)
                filename = f"reports/Daily_{date}.csv"
                
                with open(filename, 'w', newline='') as f:
                    w = csv.writer(f)
                    w.writerow(['ID', 'Name', 'Time', 'Status'])
                    records = db.get_attendance_by_date(date)
                    
                    if not records:
                        self.show_custom_dialog("Info", f"ℹ️ No attendance records found for {date}\n\nAn empty report has been created.", "info")
                    
                    for r in records:
                        w.writerow([r['student_id'], r['name'], r['time'], r['status']])
                
                # Show success dialog first
                self.show_custom_dialog("Success", f"✅ Report Downloaded Successfully!\n\nFile: {filename}\nRecords: {len(records) if records else 0}", "success")
                
                # Delay folder opening to ensure dialog is visible
                self.root.after(1500, lambda: os.startfile(os.path.abspath("reports")))
                
            except Exception as e:
                self.show_custom_dialog("Error", f"❌ Failed to generate daily report!\n\nError: {str(e)}", "error")
        
        ctk.CTkButton(
            daily_frame,
            text="📥 Download Daily Report",
            command=generate_daily,
            font=ctk.CTkFont(size=14, weight="bold"),
            height=45,
            fg_color="#10B981",
            hover_color="#059669"
        ).pack(anchor="w")
        
        # Separator
        ttk.Separator(reports_frame, orient="horizontal").pack(fill="x", padx=20, pady=20)
        
        # Weekly Report
        weekly_frame = ctk.CTkFrame(reports_frame, fg_color="transparent")
        weekly_frame.pack(fill="x", padx=20, pady=20)
        
        ctk.CTkLabel(
            weekly_frame,
            text="📊 Weekly Performance Report",
            font=ctk.CTkFont(size=18, weight="bold")
        ).pack(anchor="w", pady=(0, 5))
        
        ctk.CTkLabel(
            weekly_frame,
            text="Export attendance summary for the last 7 days.",
            font=ctk.CTkFont(size=12),
            text_color=("gray50", "gray70")
        ).pack(anchor="w", pady=(0, 15))
        
        def generate_weekly():
            try:
                today = datetime.now()
                start = (today - timedelta(days=7)).strftime('%Y-%m-%d')
                end = today.strftime('%Y-%m-%d')
                os.makedirs("reports", exist_ok=True)
                filename = f"reports/Weekly_{end}.csv"
                
                students = db.get_all_students()
                if not students:
                    self.show_custom_dialog("Warning", "⚠️ No students found in database!\n\nPlease register students first.", "error")
                    return
                
                with open(filename, 'w', newline='') as f:
                    w = csv.writer(f)
                    w.writerow(['ID', 'Name', 'Days Present', 'Percentage'])
                    for s in students:
                        h = db.get_student_attendance_history(s['id'], start, end)
                        p = len([x for x in h if x['status'] == 'PRESENT'])
                        pct = (p / 7) * 100 if p > 0 else 0
                        w.writerow([s['id'], s['name'], p, f"{pct:.1f}%"])
                
                # Show success dialog first
                self.show_custom_dialog("Success", f"✅ Report Downloaded Successfully!\n\nFile: {filename}\nPeriod: {start} to {end}\nStudents: {len(students)}", "success")
                
                # Delay folder opening to ensure dialog is visible
                self.root.after(1500, lambda: os.startfile(os.path.abspath("reports")))
                
            except Exception as e:
                self.show_custom_dialog("Error", f"❌ Failed to generate weekly report!\n\nError: {str(e)}", "error")
        
        ctk.CTkButton(
            weekly_frame,
            text="📥 Download Weekly Report",
            command=generate_weekly,
            font=ctk.CTkFont(size=14, weight="bold"),
            height=45,
            fg_color="#3B82F6",
            hover_color="#2563EB"
        ).pack(anchor="w")

    def show_settings(self):
        """Show settings screen."""
        self.clear_content()
        self.highlight_nav_button(5)
        
        # Create main frame
        main_frame = ctk.CTkFrame(self.content, fg_color="transparent")
        main_frame.pack(fill="both", expand=True, padx=10, pady=10)
        
        # Title
        title = ctk.CTkLabel(
            main_frame,
            text="System Settings",
            font=ctk.CTkFont(size=24, weight="bold")
        )
        title.pack(pady=(0, 20), anchor="w")
        
        # Tabview
        tabview = ctk.CTkTabview(main_frame)
        tabview.pack(fill="both", expand=True)
        
        tabview.add("📧 Email")
        tabview.add("📍 Geofence")
        tabview.add("👤 Admin")
        
        # --- Email Settings ---
        email_frame = tabview.tab("📧 Email")
        
        ctk.CTkLabel(
            email_frame,
            text="Configure Email Notifications",
            font=ctk.CTkFont(size=18, weight="bold")
        ).pack(pady=10, anchor="w")
        
        email_fields = [
            ("SMTP Server", "email_smtp_server", "smtp.gmail.com"),
            ("SMTP Port", "email_smtp_port", "587"),
            ("Sender Email", "email_sender", ""),
            ("Sender Password", "email_password", "")
        ]
        
        email_entries = {}
        for label_text, key, default in email_fields:
            frame = ctk.CTkFrame(email_frame, fg_color="transparent")
            frame.pack(fill="x", pady=5)
            
            ctk.CTkLabel(frame, text=label_text, width=150, anchor="w").pack(side="left")
            
            entry = ctk.CTkEntry(frame, width=300, show="*" if "password" in key else "")
            entry.insert(0, db.get_admin_setting(key, default))
            entry.pack(side="left", fill="x", expand=True)
            email_entries[key] = entry
        
        def test_email():
            try:
                import smtplib
                config = {
                    'smtp_server': email_entries['email_smtp_server'].get().strip(),
                    'smtp_port': int(email_entries['email_smtp_port'].get().strip()),
                    'sender_email': email_entries['email_sender'].get().strip(),
                    'sender_password': email_entries['email_password'].get()
                }
                
                with smtplib.SMTP(config['smtp_server'], config['smtp_port']) as server:
                    server.starttls()
                    server.login(config['sender_email'], config['sender_password'])
                
                self.show_custom_dialog("Success", "✅ Email Configuration Valid!", "success")
            except Exception as e:
                self.show_custom_dialog("Error", f"❌ Email Test Failed: {str(e)}", "error")
        
        def save_email():
            try:
                for key, entry in email_entries.items():
                    db.set_admin_setting(key, entry.get())
                self.show_custom_dialog("Success", "✅ Email Settings Saved!", "success")
            except Exception as e:
                self.show_custom_dialog("Error", f"❌ Failed to save: {str(e)}", "error")
        
        email_btns = ctk.CTkFrame(email_frame, fg_color="transparent")
        email_btns.pack(fill="x", pady=20)
        
        ctk.CTkButton(email_btns, text="Test Connection", command=test_email, fg_color="#3B82F6").pack(side="left", padx=5)
        ctk.CTkButton(email_btns, text="Save Settings", command=save_email, fg_color="#10B981").pack(side="left", padx=5)
        
        # --- Geofence Settings ---
        geo_frame = tabview.tab("📍 Geofence")
        
        ctk.CTkLabel(
            geo_frame,
            text="Configure Classroom Location",
            font=ctk.CTkFont(size=18, weight="bold")
        ).pack(pady=10, anchor="w")
        
        geo_fields = [
            ("Latitude", "geofence_latitude", "28.5355"),
            ("Longitude", "geofence_longitude", "77.1910"),
            ("Radius (meters)", "geofence_radius", "100")
        ]
        
        geo_entries = {}
        for label_text, key, default in geo_fields:
            frame = ctk.CTkFrame(geo_frame, fg_color="transparent")
            frame.pack(fill="x", pady=5)
            
            ctk.CTkLabel(frame, text=label_text, width=150, anchor="w").pack(side="left")
            
            entry = ctk.CTkEntry(frame, width=300)
            entry.insert(0, db.get_admin_setting(key, default))
            entry.pack(side="left", fill="x", expand=True)
            geo_entries[key] = entry
            
        def save_geo():
            try:
                for key, entry in geo_entries.items():
                    db.set_admin_setting(key, entry.get())
                self.show_custom_dialog("Success", "✅ Location Settings Saved!", "success")
            except Exception as e:
                self.show_custom_dialog("Error", f"❌ Failed to save: {str(e)}", "error")
        
        ctk.CTkButton(geo_frame, text="Save Location", command=save_geo, fg_color="#10B981").pack(pady=20, anchor="w")
        
        # --- Admin Settings ---
        admin_frame = tabview.tab("👤 Admin")
        
        ctk.CTkLabel(
            admin_frame,
            text="Change Admin Credentials",
            font=ctk.CTkFont(size=18, weight="bold")
        ).pack(pady=10, anchor="w")
        
        admin_fields = [
            ("Username", "admin_username", "admin"),
            ("Password", "admin_password", "admin123")
        ]
        
        admin_entries = {}
        for label_text, key, default in admin_fields:
            frame = ctk.CTkFrame(admin_frame, fg_color="transparent")
            frame.pack(fill="x", pady=5)
            
            ctk.CTkLabel(frame, text=label_text, width=150, anchor="w").pack(side="left")
            
            entry = ctk.CTkEntry(frame, width=300, show="*" if "password" in key else "")
            entry.insert(0, db.get_admin_setting(key, default))
            entry.pack(side="left", fill="x", expand=True)
            admin_entries[key] = entry
            
        def save_admin():
            try:
                for key, entry in admin_entries.items():
                    db.set_admin_setting(key, entry.get())
                self.show_custom_dialog("Success", "✅ Admin Credentials Saved!", "success")
            except Exception as e:
                self.show_custom_dialog("Error", f"❌ Failed to save: {str(e)}", "error")
        
        ctk.CTkButton(admin_frame, text="Update Credentials", command=save_admin, fg_color="#EF4444", hover_color="#DC2626").pack(pady=20, anchor="w")
    
    def logout(self):
        """Logout and return to login screen."""
        self.root.destroy()
        if self.logout_callback:
            self.logout_callback()

# For backward compatibility, create alias
AdminApp = ModernAdminApp
