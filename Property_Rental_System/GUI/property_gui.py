import tkinter as tk
from tkinter import ttk, messagebox

from CONTROLLER.property_controller import PropertyController



class PropertyGUI:


    def __init__(self):


        self.window = tk.Toplevel()

        self.window.title(
            "Property Management"
        )

        self.window.geometry(
            "900x600"
        )

        self.window.configure(
            bg="white"
        )


        self.controller = PropertyController()


        self.create_ui()



    # =========================
    # UI
    # =========================

    def create_ui(self):


        tk.Label(

            self.window,

            text="PROPERTY MANAGEMENT",

            bg="black",

            fg="white",

            font=("Arial",22,"bold")

        ).pack(

            fill="x"

        )



        frame = tk.Frame(

            self.window,

            bg="white"

        )

        frame.pack(pady=20)



        self.entries={}



        fields=[

            "Owner ID",
            "Property Name",
            "Property Type",
            "Address",
            "City",
            "State",
            "Pincode",
            "Monthly Rent",
            "Status"

        ]



        for i,f in enumerate(fields):


            tk.Label(

                frame,

                text=f,

                bg="white",

                width=15,

                anchor="w"

            ).grid(

                row=i,

                column=0,

                pady=5

            )



            entry=tk.Entry(

                frame,

                width=30

            )


            entry.grid(

                row=i,

                column=1

            )


            self.entries[f]=entry





        tk.Button(

            self.window,

            text="ADD PROPERTY",

            width=20,

            command=self.add_property

        ).pack(pady=5)





        self.table=ttk.Treeview(

            self.window,

            columns=(

                "ID",
                "Owner",
                "Name",
                "Type",
                "City",
                "Rent",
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

            padx=20,

            pady=20

        )



        self.load_data()




    # =========================
    # ADD
    # =========================

    def add_property(self):


        try:


            self.controller.add_property(


                int(self.entries["Owner ID"].get()),

                self.entries["Property Name"].get(),

                self.entries["Property Type"].get(),

                self.entries["Address"].get(),

                self.entries["City"].get(),

                self.entries["State"].get(),

                self.entries["Pincode"].get(),

                float(self.entries["Monthly Rent"].get()),

                self.entries["Status"].get()

            )



            messagebox.showinfo(

                "Success",

                "Property Added"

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



        data=self.controller.get_all_properties()



        for item in data:


            self.table.insert(

                "",

                "end",

                values=item

            )