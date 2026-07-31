import tkinter as tk
from tkinter import messagebox

from DAO.admin_dao import AdminDAO
from DAO.tenant_dao import TenantDAO
from GUI.admin_dashboard import AdminDashboard
from GUI.customer_dashboard import CustomerDashboard


class LoginGUI:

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
            text="PROPERTY RENTAL MANAGEMENT SYSTEM",
            font=("Arial", 22, "bold")
        )

        title.pack(
            pady=40
        )


        login_box = tk.Frame(
            self.frame
        )

        login_box.pack(
            pady=20
        )


        self.login_type = tk.StringVar()

        self.login_type.set(
            "Admin"
        )


        tk.Radiobutton(
            login_box,
            text="Admin Login",
            variable=self.login_type,
            value="Admin"
        ).grid(
            row=0,
            column=0,
            padx=20
        )


        tk.Radiobutton(
            login_box,
            text="Customer Login",
            variable=self.login_type,
            value="Customer"
        ).grid(
            row=0,
            column=1,
            padx=20
        )


        tk.Label(
            login_box,
            text="Username"
        ).grid(
            row=1,
            column=0,
            pady=15
        )


        self.username_entry = tk.Entry(
            login_box,
            width=30
        )

        self.username_entry.grid(
            row=1,
            column=1
        )


        tk.Label(
            login_box,
            text="Password"
        ).grid(
            row=2,
            column=0,
            pady=15
        )


        self.password_entry = tk.Entry(
            login_box,
            width=30,
            show="*"
        )

        self.password_entry.grid(
            row=2,
            column=1
        )


        tk.Button(
            self.frame,
            text="Login",
            width=20,
            height=2,
            command=self.login
        ).pack(
            pady=30
        )


    def clear_screen(self):

        self.frame.destroy()


    def login(self):

        username = self.username_entry.get()

        password = self.password_entry.get()

        user_type = self.login_type.get()


        if username == "" or password == "":

            messagebox.showwarning(
                "Warning",
                "Enter Username and Password"
            )

            return


        # ==========================
        # ADMIN LOGIN
        # ==========================

        if user_type == "Admin":
            dao = AdminDAO()

            admin = dao.login(username,password)

            if admin:
                self.clear_screen()
                AdminDashboard(self.root)

            else:
                messagebox.showerror("Login Failed","Invalid Admin Login")

        # ==========================
        # CUSTOMER LOGIN
        # ==========================

        else:

            dao = TenantDAO()

            user = dao.login(
                username,
                password
            )


            if user:

                self.clear_screen()

                CustomerDashboard(self.root,user[0])

            else:

                messagebox.showerror("Login Failed","Invalid Customer Login")