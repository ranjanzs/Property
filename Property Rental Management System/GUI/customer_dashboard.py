import tkinter as tk
from tkinter import messagebox

from DAO.complaint_dao import ComplaintDAO
from MODEL.complaint import Complaint



class CustomerDashboard:

    def __init__(self, root, tenant_id):

        self.root = root

        self.tenant_id = tenant_id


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
            text="CUSTOMER DASHBOARD",
            font=("Arial", 24, "bold")
        )

        title.pack(
            pady=40
        )


        tk.Label(
            self.frame,
            text="Welcome Tenant",
            font=("Arial", 14)
        ).pack(
            pady=10
        )


        tk.Button(
            self.frame,
            text="Submit Complaint",
            width=30,
            height=2,
            command=self.submit_complaint
        ).pack(
            pady=10
        )


        tk.Button(
            self.frame,
            text="Logout",
            width=30,
            height=2,
            command=self.logout
        ).pack(
            pady=10
        )



    def submit_complaint(self):

        window = tk.Toplevel(
            self.root
        )

        window.title(
            "Submit Complaint"
        )

        window.geometry(
            "450x400"
        )


        tk.Label(
            window,
            text="Complaint Title"
        ).pack(
            pady=5
        )


        title_entry = tk.Entry(
            window,
            width=40
        )

        title_entry.pack()


        tk.Label(
            window,
            text="Description"
        ).pack(
            pady=5
        )


        description_entry = tk.Text(
            window,
            width=40,
            height=8
        )

        description_entry.pack()


        def save():

            complaint = Complaint(

                tenant_id=self.tenant_id,

                complaint_title=title_entry.get(),

                complaint_description=
                description_entry.get(
                    "1.0",
                    tk.END
                ),

                complaint_date="2026-07-31",

                complaint_status="Pending"
            )


            dao = ComplaintDAO()


            result = dao.add_complaint(
                complaint
            )


            if result:

                messagebox.showinfo(
                    "Success",
                    "Complaint Submitted"
                )

                window.destroy()

            else:

                messagebox.showerror(
                    "Error",
                    "Complaint Not Submitted"
                )


        tk.Button(
            window,
            text="Submit",
            width=20,
            command=save
        ).pack(
            pady=20
        )


        def logout(self):
            from GUI.login_gui import LoginGUI

            self.frame.destroy()
            LoginGUI(self.root)