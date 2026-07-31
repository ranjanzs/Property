import tkinter as tk

from GUI.property_gui import PropertyGUI
from GUI.owner_gui import OwnerGUI
from GUI.tenant_gui import TenantGUI
from GUI.rent_gui import RentGUI
from GUI.complaint_gui import ComplaintGUI


class AdminDashboard:

    def __init__(self, root):

        self.root = root

        self.frame = tk.Frame(
            self.root
        )

        self.frame.pack(
            expand=True,
            fill="both"
        )

        self.create_widgets()


    def create_widgets(self):

        title = tk.Label(
            self.frame,
            text="ADMIN DASHBOARD",
            font=("Arial", 24, "bold")
        )

        title.pack(
            pady=40
        )


        menu_frame = tk.Frame(
            self.frame
        )

        menu_frame.pack(
            expand=True
        )


        buttons = [

            (
                "Property Management",
                self.open_property
            ),

            (
                "Owner Management",
                self.open_owner
            ),

            (
                "Tenant Management",
                self.open_tenant
            ),

            (
                "Rent Management",
                self.open_rent
            ),

            (
                "Complaint Management",
                self.open_complaint
            ),

            (
                "Logout",
                self.logout
            )
        ]


        for text, command in buttons:

            tk.Button(
                menu_frame,
                text=text,
                width=30,
                height=2,
                command=command
            ).pack(
                pady=10
            )


    def change_screen(self, screen):

        self.frame.destroy()

        screen(
            self.root
        )


    def open_property(self):

        self.change_screen(
            PropertyGUI
        )


    def open_owner(self):

        self.change_screen(
            OwnerGUI
        )


    def open_tenant(self):

        self.change_screen(
            TenantGUI
        )


    def open_rent(self):

        self.change_screen(
            RentGUI
        )


    def open_complaint(self):

        self.change_screen(
            ComplaintGUI
        )


    def logout(self):

        from GUI.login_gui import LoginGUI

        self.frame.destroy()

        LoginGUI(
            self.root
        )