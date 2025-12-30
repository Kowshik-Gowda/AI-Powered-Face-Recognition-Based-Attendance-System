import tkinter as tk
from main_new import LoginApp

# Create a test window
root = tk.Tk()
root.withdraw()  # Hide the main window initially

# Create login app
app = LoginApp(root)

# Show the main window
root.deiconify()
root.mainloop()
