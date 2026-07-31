import tkinter as tk
from tkinter import messagebox

from DAO.dashboard_dao import DashboardDAO



class AdminDashboardGUI:


    def __init__(self):

        self.root = tk.Tk()

        self.root.title(
            "Property Rental System - Admin Dashboard"
        )

        self.root.geometry(
            "1000x650"
        )

        self.root.configure(
            bg="white"
        )


        self.dashboard_dao = DashboardDAO()


        self.create_dashboard()



    # ==============================
    # CREATE DASHBOARD
    # ==============================

    def create_dashboard(self):


        # Header

        header = tk.Frame(

            self.root,

            bg="black",

            height=80

        )

        header.pack(
            fill="x"
        )


        title = tk.Label(

            header,

            text="PROPERTY RENTAL SYSTEM",

            fg="white",

            bg="black",

            font=("Arial",24,"bold")

        )

        title.pack(
            pady=20
        )



        subtitle = tk.Label(

            self.root,

            text="ADMIN DASHBOARD",

            bg="white",

            fg="black",

            font=("Arial",18,"bold")

        )

        subtitle.pack(
            pady=20
        )




        # Statistics Frame


        stats_frame = tk.Frame(

            self.root,

            bg="white"

        )

        stats_frame.pack(
            pady=10
        )




        self.create_card(

            stats_frame,

            "TOTAL PROPERTIES",

            self.dashboard_dao.total_properties(),

            0,

            0

        )



        self.create_card(

            stats_frame,

            "TOTAL OWNERS",

            self.dashboard_dao.total_owners(),

            0,

            1

        )



        self.create_card(

            stats_frame,

            "TOTAL TENANTS",

            self.dashboard_dao.total_tenants(),

            0,

            2

        )



        self.create_card(

            stats_frame,

            "OCCUPIED",

            self.dashboard_dao.occupied_properties(),

            1,

            0

        )



        self.create_card(

            stats_frame,

            "VACANT",

            self.dashboard_dao.vacant_properties(),

            1,

            1

        )



        self.create_card(

            stats_frame,

            "COMPLAINTS",

            self.dashboard_dao.total_complaints(),

            1,

            2

        )





        # Menu Section


        menu_title = tk.Label(

            self.root,

            text="MANAGEMENT MODULES",

            bg="white",

            fg="black",

            font=("Arial",16,"bold")

        )

        menu_title.pack(
            pady=15
        )



        menu_frame = tk.Frame(

            self.root,

            bg="white"

        )

        menu_frame.pack()



        buttons = [

            "Property Management",

            "Owner Management",

            "Tenant Management",

            "Rent Management",

            "Complaint Management",

            "Logout"

        ]



        for button in buttons:


            btn = tk.Button(

                menu_frame,

                text=button,

                width=30,

                height=2,

                bg="white",

                fg="black",

                font=("Arial",11,"bold"),

                relief="solid",

                borderwidth=1,

                command=lambda b=button:self.button_action(b)

            )


            btn.pack(

                pady=6

            )





    # ==============================
    # DASHBOARD CARD
    # ==============================

    def create_card(self, parent, title, value, row, column):


        card = tk.Frame(

            parent,

            bg="white",

            width=220,

            height=120,

            relief="solid",

            borderwidth=2

        )


        card.grid(

            row=row,

            column=column,

            padx=25,

            pady=20

        )


        card.pack_propagate(False)



        tk.Label(

            card,

            text=title,

            bg="white",

            fg="black",

            font=("Arial",11,"bold")

        ).pack(

            pady=15

        )



        tk.Label(

            card,

            text=str(value),

            bg="white",

            fg="black",

            font=("Arial",26,"bold")

        ).pack()




    # ==============================
    # BUTTON ACTION
    # ==============================

    def button_action(self, choice):


        if choice == "Logout":


            self.root.destroy()



        else:


            messagebox.showinfo(

                "Module",

                choice + " will be connected"

            )




    # ==============================
    # SHOW WINDOW
    # ==============================

    def show(self):


        self.root.mainloop()