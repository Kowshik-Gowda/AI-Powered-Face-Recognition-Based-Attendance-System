# Tkinter Focus Error Fix

## Problem
The application was crashing with the following error:
```
tkinter.TclError: bad window path name ".!ctktoplevel.!ctkframe.!ctkentry2.!entry"
```

This error occurred in the `focus_set` method when creating dialog windows (CTkToplevel).

## Root Cause
The error happens when Tkinter tries to set focus on a widget (like an entry field) before the dialog window is fully initialized. This is a timing issue where:

1. A `CTkToplevel` dialog is created
2. `grab_set()` is called immediately
3. `update_idletasks()` is called to center the window
4. Tkinter tries to auto-focus on entry widgets
5. But the widget path is not yet valid, causing the error

## Solution
The fix involves **delaying the `grab_set()` call** until after the window is fully initialized:

### Before (Problematic):
```python
dialog = ctk.CTkToplevel(self.root)
dialog.title("Title")
dialog.geometry("400x300")
dialog.transient(self.root)
dialog.grab_set()  # ❌ Called too early!

# Center the dialog
dialog.update_idletasks()
x = (dialog.winfo_screenwidth() // 2) - (400 // 2)
y = (dialog.winfo_screenheight() // 2) - (300 // 2)
dialog.geometry(f"400x300+{x}+{y}")
```

### After (Fixed):
```python
dialog = ctk.CTkToplevel(self.root)
dialog.title("Title")
dialog.geometry("400x300")
dialog.transient(self.root)

# Center the dialog
dialog.update_idletasks()
x = (dialog.winfo_screenwidth() // 2) - (400 // 2)
y = (dialog.winfo_screenheight() // 2) - (300 // 2)
dialog.geometry(f"400x300+{x}+{y}")

# ✅ Delay grab_set() by 50ms to ensure window is fully initialized
dialog.after(50, lambda: dialog.grab_set() if dialog.winfo_exists() else None)
```

## Files Modified
1. **admin_app_modern.py** - Fixed `show_custom_dialog()` method
2. **main_modern.py** - Fixed three dialog methods:
   - `admin_login()`
   - `student_login()`
   - `quick_attendance()`

## Key Changes
- Moved `grab_set()` call to **after** `update_idletasks()` and window positioning
- Added a **50ms delay** using `dialog.after()` before calling `grab_set()`
- Added safety check `if dialog.winfo_exists()` to prevent errors if dialog is closed early

## Testing
The application now runs without the Tkinter focus error. All dialogs should open smoothly without crashes.
