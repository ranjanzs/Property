import tkinter as tk
from tkinter import messagebox



class LoginGUI:


    def __init__(self, root, dashboard_callback):


        self.root = root

        self.dashboard_callback = dashboard_callback


        self.create_login()




    # ==================================
    # CREATE LOGIN SCREEN
    # ==================================

    def create_login(self):


        for widget in self.root.winfo_children():

            widget.destroy()



        self.root.title(
            "Property Rental Management System - Login"
        )


        self.root.geometry(
            "1100x700"
        )


        self.root.configure(
            bg="white"
        )




        # ==========================
        # HEADER
        # ==========================


        header = tk.Label(

            self.root,

            text="PROPERTY RENTAL MANAGEMENT SYSTEM",

            bg="black",

            fg="white",

            font=("Arial",24,"bold")

        )


        header.pack(

            fill="x"

        )





        # ==========================
        # LOGIN BOX
        # ==========================


        login_frame = tk.Frame(

            self.root,

            bg="white",

            bd=2,

            relief="solid"

        )


        login_frame.place(

            relx=0.5,

            rely=0.5,

            anchor="center"

        )





        tk.Label(

            login_frame,

            text="ADMIN LOGIN",

            bg="white",

            fg="black",

            font=("Arial",20,"bold")

        ).grid(

            row=0,

            column=0,

            columnspan=2,

            pady=20

        )





        # Username


        tk.Label(

            login_frame,

            text="Username",

            bg="white",

            font=("Arial",12)

        ).grid(

            row=1,

            column=0,

            padx=20,

            pady=10

        )



        self.username_entry=tk.Entry(

            login_frame,

            width=30,

            font=("Arial",12)

        )


        self.username_entry.grid(

            row=1,

            column=1,

            padx=20

        )





        # Password


        tk.Label(

            login_frame,

            text="Password",

            bg="white",

            font=("Arial",12)

        ).grid(

            row=2,

            column=0,

            padx=20,

            pady=10

        )





        self.password_entry=tk.Entry(

            login_frame,

            width=30,

            show="*",

            font=("Arial",12)

        )


        self.password_entry.grid(

            row=2,

            column=1,

            padx=20

        )





        # Login Button


        tk.Button(

            login_frame,

            text="LOGIN",

            width=20,

            height=2,

            bg="black",

            fg="white",

            command=self.login

        ).grid(

            row=3,

            column=0,

            columnspan=2,

            pady=25

        )





    # ==================================
    # LOGIN VALIDATION
    # ==================================

    def login(self):


        username = self.username_entry.get()

        password = self.password_entry.get()



        if username == "Ranjan09" and password == "ranjan@2004":


            messagebox.showinfo(

                "Login",

                "Login Successful"

            )


            self.dashboard_callback()



        else:


            messagebox.showerror(

                "Login Failed",

                "Invalid Username or Password"

            )