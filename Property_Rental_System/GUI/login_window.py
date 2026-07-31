import tkinter as tk
from tkinter import messagebox

from SQL.connection import Connection
from GUI.admin_dashboard_gui import AdminDashboardGUI



class LoginWindow:


    def __init__(self):

        self.root = tk.Tk()

        self.root.title("Property Rental System - Login")

        self.root.geometry("400x300")


        self.create_widgets()



    def create_widgets(self):


        title = tk.Label(
            self.root,
            text="ADMIN LOGIN",
            font=("Arial",20,"bold")
        )

        title.pack(pady=20)



        tk.Label(
            self.root,
            text="Username"
        ).pack()


        self.username_entry = tk.Entry(
            self.root
        )

        self.username_entry.pack()



        tk.Label(
            self.root,
            text="Password"
        ).pack()


        self.password_entry = tk.Entry(
            self.root,
            show="*"
        )

        self.password_entry.pack()



        login_btn = tk.Button(
            self.root,
            text="Login",
            width=15,
            command=self.login
        )

        login_btn.pack(pady=20)




    def login(self):


        username = self.username_entry.get()

        password = self.password_entry.get()



        db = Connection()

        conn = db.get_connection()


        cursor = conn.cursor()



        query = """

        SELECT *
        FROM Admin
        WHERE Username=%s
        AND Password=%s

        """



        cursor.execute(
            query,
            (username,password)
        )



        result = cursor.fetchone()



        cursor.close()



        if result:


            messagebox.showinfo(
                "Success",
                "Login Successful"
            )


            self.root.destroy()


            dashboard = AdminDashboardGUI()

            dashboard.show()



        else:


            messagebox.showerror(
                "Error",
                "Invalid Username or Password"
            )




    def show(self):

        self.root.mainloop()