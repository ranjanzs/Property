import tkinter as tk
from tkinter import ttk,messagebox

from CONTROLLER.tenant_controller import TenantController




class TenantGUI:


    def __init__(self):


        self.window=tk.Toplevel()


        self.window.title(
            "Tenant Management"
        )


        self.window.geometry(
            "950x650"
        )


        self.window.configure(
            bg="white"
        )



        self.controller=TenantController()



        self.create_ui()




    # =========================
    # UI
    # =========================

    def create_ui(self):


        tk.Label(

            self.window,

            text="TENANT MANAGEMENT",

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


        frame.pack(pady=15)



        self.entries={}



        fields=[

            "Property ID",

            "Tenant Name",

            "Phone",

            "Email",

            "Aadhar No",

            "Occupation",

            "Move In Date",

            "Move Out Date"

        ]



        for i,f in enumerate(fields):


            tk.Label(

                frame,

                text=f,

                bg="white",

                width=18,

                anchor="w"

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

            text="ADD TENANT",

            width=20,

            command=self.add_tenant

        ).pack(

            pady=10

        )





        self.table=ttk.Treeview(

            self.window,

            columns=(

                "ID",

                "Property",

                "Name",

                "Phone",

                "Email",

                "Occupation",

                "Move In",

                "Status"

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

            padx=20

        )



        self.load_data()




    # =========================
    # ADD TENANT
    # =========================

    def add_tenant(self):


        try:


            move_out=self.entries["Move Out Date"].get()



            if move_out=="":

                move_out=None




            self.controller.add_tenant(


                int(

                    self.entries["Property ID"].get()

                ),


                self.entries["Tenant Name"].get(),


                self.entries["Phone"].get(),


                self.entries["Email"].get(),


                self.entries["Aadhar No"].get(),


                self.entries["Occupation"].get(),


                self.entries["Move In Date"].get(),


                move_out

            )



            messagebox.showinfo(

                "Success",

                "Tenant Added Successfully"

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



        data=self.controller.get_all_tenants()



        for item in data:


            self.table.insert(

                "",

                "end",

                values=item

            )