import tkinter as tk
from tkinter import ttk,messagebox

from CONTROLLER.rent_controller import RentController




class RentGUI:


    def __init__(self):


        self.window=tk.Toplevel()


        self.window.title(
            "Rent Management"
        )


        self.window.geometry(
            "950x650"
        )


        self.window.configure(
            bg="white"
        )



        self.controller=RentController()


        self.create_ui()




    # =========================
    # UI
    # =========================

    def create_ui(self):


        tk.Label(

            self.window,

            text="RENT MANAGEMENT",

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

            "Tenant ID",

            "Rent Month",

            "Rent Year",

            "Amount",

            "Due Date",

            "Payment Date",

            "Payment Status"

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

            text="ADD RENT",

            width=20,

            command=self.add_rent

        ).pack(

            pady=10

        )





        self.table=ttk.Treeview(

            self.window,

            columns=(

                "ID",

                "Tenant",

                "Month",

                "Year",

                "Amount",

                "Due",

                "Payment",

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
    # ADD RENT
    # =========================

    def add_rent(self):


        try:


            payment=self.entries["Payment Date"].get()



            if payment=="":

                payment=None




            self.controller.add_rent(


                int(

                    self.entries["Tenant ID"].get()

                ),


                self.entries["Rent Month"].get(),


                int(

                    self.entries["Rent Year"].get()

                ),


                float(

                    self.entries["Amount"].get()

                ),


                self.entries["Due Date"].get(),


                payment,


                self.entries["Payment Status"].get()

            )



            messagebox.showinfo(

                "Success",

                "Rent Added Successfully"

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



        data=self.controller.get_all_rents()



        for item in data:


            self.table.insert(

                "",

                "end",

                values=item

            )