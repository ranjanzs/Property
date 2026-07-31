import tkinter as tk

from MAIN.login_gui import LoginGUI
from GUI.admin_dashboard_gui import AdminDashboardGUI



class PropertyRentalSystem:

    def __init__(self):

        self.root = tk.Tk()

        self.root.title("Property Rental Management System")
        self.root.geometry("1100x700")
        self.root.configure(bg="white")

    # ==========================
    # START SYSTEM
    # ==========================

    def start(self):

        LoginGUI(
            self.root,
            self.open_dashboard
        )

        self.root.mainloop()

    # ==========================
    # OPEN ADMIN DASHBOARD
    # ==========================

    def open_dashboard(self):

        # Remove Login Screen
        for widget in self.root.winfo_children():
            widget.destroy()

        # Open Dashboard
        self.dashboard = AdminDashboardGUI()

        # IMPORTANT
        # Agar AdminDashboardGUI khud Tk() banata hai
        # to uski window show karo
        self.dashboard.show()


# ==========================
# MAIN
# ==========================

if __name__ == "__main__":

    system = PropertyRentalSystem()

    system.start()