import tkinter as tk
from tkinter import ttk,messagebox

from CONTROLLER.owner_controller import OwnerController



class OwnerGUI:


    def __init__(self):


        self.window=tk.Toplevel()


        self.window.title(
            "Owner Management"
        )


        self.window.geometry(
            "900x600"
        )


        self.window.configure(
            bg="white"
        )


        self.controller=OwnerController()


        self.create_ui()




    # =========================
    # UI
    # =========================

    def create_ui(self):


        tk.Label(

            self.window,

            text="OWNER MANAGEMENT",

            bg="black",

            fg="white",

            font=("Arial",22,"bold")

        ).pack(

            fill="x"

        )



        frame=tk.Frame(

            self.window,

            bg="white"

        )


        frame.pack(pady=20)




        self.entries={}



        fields=[

            "Owner Name",

            "Phone",

            "Email",

            "Address",

            "Aadhar No"

        ]




        for i,f in enumerate(fields):


            tk.Label(

                frame,

                text=f,

                width=15,

                anchor="w",

                bg="white"

            ).grid(

                row=i,

                column=0,

                pady=5

            )




            entry=tk.Entry(

                frame,

                width=35

            )


            entry.grid(

                row=i,

                column=1

            )


            self.entries[f]=entry





        tk.Button(

            self.window,

            text="ADD OWNER",

            width=20,

            command=self.add_owner

        ).pack(pady=10)





        self.table=ttk.Treeview(

            self.window,

            columns=(

                "ID",

                "Name",

                "Phone",

                "Email",

                "Address",

                "Aadhar"

            ),

            show="headings"

        )




        for col in self.table["columns"]:


            self.table.heading(

                col,

                text=col

            )




        self.table.pack(

            fill="both",

            expand=True,

            padx=20,

            pady=20

        )



        self.load_data()




    # =========================
    # ADD OWNER
    # =========================

    def add_owner(self):


        try:


            self.controller.add_owner(

                self.entries["Owner Name"].get(),

                self.entries["Phone"].get(),

                self.entries["Email"].get(),

                self.entries["Address"].get(),

                self.entries["Aadhar No"].get()

            )



            messagebox.showinfo(

                "Success",

                "Owner Added Successfully"

            )


            self.load_data()



        except Exception as e:


            messagebox.showerror(

                "Error",

                str(e)

            )





    # =========================
    # LOAD DATA
    # =========================

    def load_data(self):


        for row in self.table.get_children():

            self.table.delete(row)




        data=self.controller.get_all_owner()



        for item in data:


            self.table.insert(

                "",

                "end",

                values=item

            )